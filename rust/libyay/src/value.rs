//! YAY value representation.

use num_bigint::BigInt;
use std::cmp::Ordering;
use std::collections::HashMap;
use std::fmt;
use std::hash::{Hash, Hasher};

use crate::reference::{InvalidReference, Reference};

/// A YAY value.
#[derive(Clone)]
pub enum Value {
    /// Null value.
    Null,
    /// Boolean value.
    Bool(bool),
    /// Arbitrary-precision integer.
    Integer(BigInt),
    /// 64-bit floating-point number.
    Float(f64),
    /// UTF-8 string.
    String(String),
    /// Array of values.
    Array(Vec<Value>),
    /// Object (key-value map).
    Object(HashMap<String, Value>),
    /// Byte array.
    Bytes(Vec<u8>),
    /// Tagged value: a tag (any string) and one payload (any value).
    Tagged(String, Box<Value>),
    /// Reference: a URI or IRI, held as written; designates, never
    /// dereferenced. Never equal to a string. Made with
    /// [`Value::reference`] or [`Reference::new`], which refuse text that is
    /// not a reference's.
    Reference(Reference),
    /// Interned symbol, equal to another symbol with the same name and never
    /// equal to a string.
    Symbol(String),
    /// Undefined value, distinct from null.
    Undefined,
}

impl PartialEq for Value {
    fn eq(&self, other: &Self) -> bool {
        match (self, other) {
            (Value::Null, Value::Null) | (Value::Undefined, Value::Undefined) => true,
            (Value::Bool(a), Value::Bool(b)) => a == b,
            (Value::Integer(a), Value::Integer(b)) => a == b,
            (Value::Float(a), Value::Float(b)) => {
                (a.is_nan() && b.is_nan()) || a.to_bits() == b.to_bits()
            }
            (Value::String(a), Value::String(b)) => a == b,
            (Value::Array(a), Value::Array(b)) => a == b,
            (Value::Object(a), Value::Object(b)) => a == b,
            (Value::Bytes(a), Value::Bytes(b)) => a == b,
            (Value::Tagged(at, av), Value::Tagged(bt, bv)) => at == bt && av == bv,
            (Value::Reference(a), Value::Reference(b)) => a == b,
            (Value::Symbol(a), Value::Symbol(b)) => a == b,
            _ => false,
        }
    }
}

impl Eq for Value {}

impl Hash for Value {
    fn hash<H: Hasher>(&self, state: &mut H) {
        self.kind_rank().hash(state);
        match self {
            Value::Null | Value::Undefined => {}
            Value::Bool(value) => value.hash(state),
            Value::Integer(value) => value.hash(state),
            Value::Float(value) => {
                let bits = if value.is_nan() {
                    f64::NAN.to_bits()
                } else {
                    value.to_bits()
                };
                bits.hash(state);
            }
            Value::String(value) | Value::Symbol(value) => value.hash(state),
            Value::Array(value) => value.hash(state),
            Value::Object(value) => {
                let mut entries: Vec<_> = value.iter().collect();
                entries.sort_by(|a, b| a.0.cmp(b.0));
                entries.hash(state);
            }
            Value::Bytes(value) => value.hash(state),
            Value::Tagged(tag, payload) => {
                tag.hash(state);
                payload.hash(state);
            }
            Value::Reference(value) => value.hash(state),
        }
    }
}

impl Value {
    /// Compares two values for YAY key or sorting purposes.
    ///
    /// Returns `None` if either value is outside YAY's comparable subset.
    /// Negative zero, including negative zero nested inside a container or
    /// tagged value, is expressible but deliberately not comparable.
    pub fn compare(&self, other: &Self) -> Option<Ordering> {
        if !self.is_comparable() || !other.is_comparable() {
            return None;
        }
        Some(self.compare_comparable(other))
    }

    /// Compares two values that are known to be in YAY's comparable subset.
    ///
    /// The caller establishes this invariant through [`Value::is_comparable`].
    fn compare_comparable(&self, other: &Self) -> Ordering {
        let kinds = self.kind_rank().cmp(&other.kind_rank());
        if kinds != Ordering::Equal {
            return kinds;
        }
        match (self, other) {
            (Value::Null, Value::Null) | (Value::Undefined, Value::Undefined) => Ordering::Equal,
            (Value::Bool(a), Value::Bool(b)) => a.cmp(b),
            (Value::Integer(a), Value::Integer(b)) => a.cmp(b),
            (Value::Float(a), Value::Float(b)) => {
                if a.is_nan() && b.is_nan() {
                    Ordering::Equal
                } else {
                    a.total_cmp(b)
                }
            }
            (Value::String(a), Value::String(b)) | (Value::Symbol(a), Value::Symbol(b)) => a.cmp(b),
            (Value::Array(a), Value::Array(b)) => compare_value_slices(a, b),
            (Value::Object(a), Value::Object(b)) => {
                let mut a: Vec<_> = a.iter().collect();
                let mut b: Vec<_> = b.iter().collect();
                a.sort_by(|x, y| x.0.cmp(y.0));
                b.sort_by(|x, y| x.0.cmp(y.0));
                for ((a_key, a_value), (b_key, b_value)) in a.iter().zip(&b) {
                    let ordering = a_key.cmp(b_key);
                    if ordering != Ordering::Equal {
                        return ordering;
                    }
                    let ordering = a_value.compare_comparable(b_value);
                    if ordering != Ordering::Equal {
                        return ordering;
                    }
                }
                a.len().cmp(&b.len())
            }
            (Value::Bytes(a), Value::Bytes(b)) => a.cmp(b),
            (Value::Tagged(at, av), Value::Tagged(bt, bv)) => {
                at.cmp(bt).then_with(|| av.compare_comparable(bv))
            }
            (Value::Reference(a), Value::Reference(b)) => a.cmp(b),
            _ => unreachable!("equal value kind ranks have matching variants"),
        }
    }

    fn kind_rank(&self) -> u8 {
        match self {
            Value::Null => 0,
            Value::Bool(_) => 1,
            Value::Integer(_) => 2,
            Value::Float(_) => 3,
            Value::String(_) => 4,
            Value::Array(_) => 5,
            Value::Object(_) => 6,
            Value::Bytes(_) => 7,
            Value::Tagged(_, _) => 8,
            Value::Reference(_) => 9,
            Value::Symbol(_) => 10,
            Value::Undefined => 11,
        }
    }

    /// Returns whether this value is in YAY's comparable subset.
    ///
    /// Negative zero is expressible and remains distinct from positive zero,
    /// but it is not a key and cannot participate in YAY sorting. Containers
    /// are comparable only when all their values are comparable. Accordingly,
    /// [`Value::compare`] returns `None` if either operand contains negative
    /// zero. `Value` deliberately does not implement `Ord` or `PartialOrd`, so
    /// callers cannot bypass this refusal with an unconditional ordering.
    pub fn is_comparable(&self) -> bool {
        match self {
            Value::Float(value) => value.to_bits() != (-0.0_f64).to_bits(),
            Value::Array(values) => values.iter().all(Value::is_comparable),
            Value::Object(object) => object.values().all(Value::is_comparable),
            Value::Tagged(_, payload) => payload.is_comparable(),
            _ => true,
        }
    }

    /// Returns `true` if this value is null.
    pub fn is_null(&self) -> bool {
        matches!(self, Value::Null)
    }

    /// Returns `true` if this value is undefined.
    pub fn is_undefined(&self) -> bool {
        matches!(self, Value::Undefined)
    }

    /// Returns the boolean value if this is a `Bool`.
    pub fn as_bool(&self) -> Option<bool> {
        match self {
            Value::Bool(b) => Some(*b),
            _ => None,
        }
    }

    /// Returns a reference to the integer if this is an `Integer`.
    pub fn as_integer(&self) -> Option<&BigInt> {
        match self {
            Value::Integer(n) => Some(n),
            _ => None,
        }
    }

    /// Returns the float value if this is a `Float`.
    pub fn as_float(&self) -> Option<f64> {
        match self {
            Value::Float(f) => Some(*f),
            _ => None,
        }
    }

    /// Returns a reference to the string if this is a `String`.
    pub fn as_str(&self) -> Option<&str> {
        match self {
            Value::String(s) => Some(s),
            _ => None,
        }
    }

    /// Returns a reference to the array if this is an `Array`.
    pub fn as_array(&self) -> Option<&Vec<Value>> {
        match self {
            Value::Array(arr) => Some(arr),
            _ => None,
        }
    }

    /// Returns a reference to the object if this is an `Object`.
    pub fn as_object(&self) -> Option<&HashMap<String, Value>> {
        match self {
            Value::Object(obj) => Some(obj),
            _ => None,
        }
    }

    /// Returns a reference to the bytes if this is a `Bytes`.
    pub fn as_bytes(&self) -> Option<&Vec<u8>> {
        match self {
            Value::Bytes(b) => Some(b),
            _ => None,
        }
    }

    /// Returns the tag and payload if this is a `Tagged`.
    pub fn as_tagged(&self) -> Option<(&str, &Value)> {
        match self {
            Value::Tagged(tag, payload) => Some((tag, payload)),
            _ => None,
        }
    }

    /// Makes a reference, refusing text that is not a reference's by the
    /// reader's own rule: a lowercase scheme, a colon, URI or IRI characters
    /// and well-formed percent-encodings, with nothing after.
    pub fn reference(uri: impl Into<String>) -> std::result::Result<Value, InvalidReference> {
        Reference::new(uri).map(Value::Reference)
    }

    /// Returns the URI if this is a `Reference`.
    pub fn as_reference(&self) -> Option<&str> {
        match self {
            Value::Reference(uri) => Some(uri),
            _ => None,
        }
    }

    /// Returns the name if this is a `Symbol`.
    pub fn as_symbol(&self) -> Option<&str> {
        match self {
            Value::Symbol(name) => Some(name),
            _ => None,
        }
    }

    /// Returns a description of why this value cannot be represented in JSON,
    /// or `None` if it can be represented.
    ///
    /// JSON cannot represent:
    /// - Byte arrays (no binary data type)
    /// - Big integers (numbers larger than JavaScript's safe integer range)
    pub fn json_incompatibility(&self) -> Option<&'static str> {
        match self {
            Value::Bytes(_) => Some("byte arrays"),
            // YAY integers are always BigInts, which JSON cannot represent
            Value::Integer(_) => Some("integers (YAY integers are BigInts)"),
            Value::Array(arr) => {
                for v in arr {
                    if let Some(reason) = v.json_incompatibility() {
                        return Some(reason);
                    }
                }
                None
            }
            Value::Object(obj) => {
                for v in obj.values() {
                    if let Some(reason) = v.json_incompatibility() {
                        return Some(reason);
                    }
                }
                None
            }
            Value::Tagged(_, payload) => payload.json_incompatibility(),
            _ => None,
        }
    }
}

fn compare_value_slices(left: &[Value], right: &[Value]) -> Ordering {
    for (left, right) in left.iter().zip(right) {
        let ordering = left.compare_comparable(right);
        if ordering != Ordering::Equal {
            return ordering;
        }
    }
    left.len().cmp(&right.len())
}

impl fmt::Debug for Value {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        match self {
            Value::Null => write!(f, "null"),
            Value::Bool(b) => write!(f, "{}", b),
            Value::Integer(n) => write!(f, "{}n", n),
            Value::Float(n) => {
                if n.is_nan() {
                    write!(f, "NaN")
                } else if n.is_infinite() {
                    if *n > 0.0 {
                        write!(f, "Infinity")
                    } else {
                        write!(f, "-Infinity")
                    }
                } else {
                    write!(f, "{}", n)
                }
            }
            Value::String(s) => write!(f, "{:?}", s),
            Value::Array(arr) => f.debug_list().entries(arr).finish(),
            Value::Object(obj) => f.debug_map().entries(obj).finish(),
            Value::Bytes(b) => {
                write!(f, "<")?;
                for byte in b {
                    write!(f, "{:02x}", byte)?;
                }
                write!(f, ">")
            }
            Value::Tagged(tag, payload) => write!(f, "{:?} ({:?})", payload, tag),
            Value::Reference(uri) => write!(f, "<{}>", uri),
            Value::Symbol(name) => write!(f, "({})", name),
            Value::Undefined => write!(f, "undefined"),
        }
    }
}

impl From<bool> for Value {
    fn from(b: bool) -> Self {
        Value::Bool(b)
    }
}

impl From<BigInt> for Value {
    fn from(n: BigInt) -> Self {
        Value::Integer(n)
    }
}

impl From<i64> for Value {
    fn from(n: i64) -> Self {
        Value::Integer(BigInt::from(n))
    }
}

impl From<f64> for Value {
    fn from(f: f64) -> Self {
        Value::Float(f)
    }
}

impl From<String> for Value {
    fn from(s: String) -> Self {
        Value::String(s)
    }
}

impl From<&str> for Value {
    fn from(s: &str) -> Self {
        Value::String(s.to_string())
    }
}

impl From<Vec<Value>> for Value {
    fn from(arr: Vec<Value>) -> Self {
        Value::Array(arr)
    }
}

impl From<HashMap<String, Value>> for Value {
    fn from(obj: HashMap<String, Value>) -> Self {
        Value::Object(obj)
    }
}

impl From<Vec<u8>> for Value {
    fn from(b: Vec<u8>) -> Self {
        Value::Bytes(b)
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use std::collections::hash_map::DefaultHasher;

    fn hash(value: &Value) -> u64 {
        let mut hasher = DefaultHasher::new();
        value.hash(&mut hasher);
        hasher.finish()
    }

    #[test]
    fn undefined_is_its_own_kind_and_orders_last() {
        assert_eq!(Value::Undefined, Value::Undefined);
        assert_ne!(Value::Undefined, Value::Null);
        assert_eq!(
            Value::Undefined.compare(&Value::Symbol("z".into())),
            Some(Ordering::Greater)
        );
        assert_ne!(hash(&Value::Undefined), hash(&Value::Null));
    }

    #[test]
    fn float_equality_matches_the_yay_model() {
        assert_eq!(Value::Float(f64::NAN), Value::Float(f64::NAN));
        assert_ne!(Value::Float(-0.0), Value::Float(0.0));
        assert_ne!(hash(&Value::Float(-0.0)), hash(&Value::Float(0.0)));
    }

    #[test]
    fn negative_zero_is_not_comparable() {
        let negative_zero = Value::Float(-0.0);
        let positive_zero = Value::Float(0.0);

        assert!(!negative_zero.is_comparable());
        assert_eq!(negative_zero.compare(&positive_zero), None);
        assert_eq!(positive_zero.compare(&negative_zero), None);

        let nested = Value::Array(vec![Value::Integer(1.into()), negative_zero]);
        assert!(!nested.is_comparable());
        assert_eq!(nested.compare(&nested), None);
    }

    #[test]
    fn noncanonical_nans_obey_equality_hash_and_ordering_laws() {
        let canonical = Value::Float(f64::NAN);
        let negative = Value::Float(f64::from_bits(0xfff8_0000_0000_0001));
        let signaling = Value::Float(f64::from_bits(0x7ff0_0000_0000_0001));

        for value in [&negative, &signaling] {
            assert_eq!(canonical, *value);
            assert_eq!(canonical.compare(value), Some(Ordering::Equal));
            assert_eq!(hash(&canonical), hash(value));
        }
    }
}
