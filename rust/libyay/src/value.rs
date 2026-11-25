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

impl PartialOrd for Value {
    fn partial_cmp(&self, other: &Self) -> Option<Ordering> {
        Some(self.cmp(other))
    }
}

impl Ord for Value {
    fn cmp(&self, other: &Self) -> Ordering {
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
            (Value::Array(a), Value::Array(b)) => a.cmp(b),
            (Value::Object(a), Value::Object(b)) => {
                let mut a: Vec<_> = a.iter().collect();
                let mut b: Vec<_> = b.iter().collect();
                a.sort_by(|x, y| x.0.cmp(y.0));
                b.sort_by(|x, y| x.0.cmp(y.0));
                a.cmp(&b)
            }
            (Value::Bytes(a), Value::Bytes(b)) => a.cmp(b),
            (Value::Tagged(at, av), Value::Tagged(bt, bv)) => (at, av).cmp(&(bt, bv)),
            (Value::Reference(a), Value::Reference(b)) => a.cmp(b),
            _ => unreachable!("equal value kind ranks have matching variants"),
        }
    }
}

impl Value {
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
        assert!(Value::Undefined > Value::Symbol("z".into()));
        assert_ne!(hash(&Value::Undefined), hash(&Value::Null));
    }

    #[test]
    fn float_equality_matches_the_yay_model() {
        assert_eq!(Value::Float(f64::NAN), Value::Float(f64::NAN));
        assert_ne!(Value::Float(-0.0), Value::Float(0.0));
        assert_ne!(hash(&Value::Float(-0.0)), hash(&Value::Float(0.0)));
    }
}
