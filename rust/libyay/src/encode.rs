//! Encode YAY values to various output formats.
//!
//! This module provides functions to convert YAY values into source code
//! literals for various programming languages, as well as YSON format.

use crate::Value;
use num_traits::ToPrimitive;
use std::collections::HashMap;

/// Output format for encoding.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Format {
    /// YAY format (canonical)
    Yay,
    /// JavaScript/TypeScript
    JavaScript,
    /// Go
    Go,
    /// Python
    Python,
    /// Rust
    Rust,
    /// C
    C,
    /// Java
    Java,
    /// Scheme
    Scheme,
    /// JSON (standard)
    Json,
    /// YSON (JSON with YAY extensions, a subset of Endo SmallCaps)
    Yson,
    /// YAML
    Yaml,
    /// TOML
    Toml,
    /// CBOR (binary)
    Cbor,
    /// CBOR diagnostic notation (RFC 8949 §8)
    CborDiag,
}

/// Encode a YAY value to a string in the specified format.
///
/// Note: YAML, TOML, and CBOR formats are handled externally by the CLI tool
/// (binyay) using dedicated libraries. Calling this function with those formats
/// will panic.
pub fn encode(value: &Value, format: Format) -> String {
    match format {
        Format::Yay => encode_yay(value, 0),
        Format::JavaScript => encode_js(value, 0),
        Format::Go => encode_go(value, 0),
        Format::Python => encode_python(value, 0),
        Format::Rust => encode_rust(value, 0),
        Format::C => encode_c(value),
        Format::Java => encode_java(value, 0),
        Format::Scheme => encode_scheme(value),
        Format::Json => encode_json(value, 0),
        Format::Yson => encode_yson(value, 0),
        Format::Yaml | Format::Toml | Format::Cbor | Format::CborDiag => {
            panic!(
                "Format {:?} must be handled by the CLI tool, not libyay::encode",
                format
            )
        }
    }
}

// =============================================================================
// YAY Encoder
// =============================================================================

fn encode_yay(value: &Value, indent: usize) -> String {
    match value {
        Value::Undefined => "undefined".to_string(),
        Value::Null => "null".to_string(),
        Value::Bool(true) => "true".to_string(),
        Value::Bool(false) => "false".to_string(),
        Value::Integer(n) => n.to_string(),
        Value::Float(f) => {
            if f.is_nan() {
                "nan".to_string()
            } else if f.is_infinite() {
                if *f > 0.0 {
                    "infinity".to_string()
                } else {
                    "-infinity".to_string()
                }
            } else if *f == 0.0 && f.is_sign_negative() {
                "-0.0".to_string()
            } else {
                let s = format!("{}", f);
                if s.contains('.') || s.contains('e') {
                    s
                } else {
                    format!("{}.0", s)
                }
            }
        }
        Value::String(s) => encode_yay_string(s),
        Value::Reference(uri) => format!("<{}>", uri),
        Value::Symbol(name) => encode_yay_tag(name),
        Value::Tagged(_, _) => {
            let (tags, payload) = collect_tags(value);
            if is_block_value(payload) {
                let prefix: Vec<String> = tags.iter().map(|t| encode_yay_tag(t)).collect();
                format!(
                    "{}\n{}{}",
                    prefix.join(" "),
                    "  ".repeat(indent),
                    encode_yay(payload, indent)
                )
            } else {
                let suffix: String = tags
                    .iter()
                    .rev()
                    .map(|t| format!(" {}", encode_yay_tag(t)))
                    .collect();
                format!("{}{}", encode_yay(payload, indent), suffix)
            }
        }
        Value::Bytes(b) => encode_yay_bytes(b),
        Value::Array(arr) => {
            if arr.is_empty() {
                "[]".to_string()
            } else if can_inline_array(arr) {
                let items: Vec<String> = arr.iter().map(|v| encode_yay(v, 0)).collect();
                format!("[{}]", items.join(", "))
            } else {
                encode_yay_multiline_array(arr, indent)
            }
        }
        Value::Object(obj) => {
            if obj.is_empty() {
                "{}".to_string()
            } else if can_inline_object(obj) {
                let mut keys: Vec<&String> = obj.keys().collect();
                keys.sort();
                let items: Vec<String> = keys
                    .iter()
                    .map(|k| format!("{}: {}", encode_yay_key(k), encode_yay(&obj[*k], 0)))
                    .collect();
                format!("{{{}}}", items.join(", "))
            } else {
                encode_yay_multiline_object(obj, indent)
            }
        }
    }
}

// A block value at `indent` is encoded with its first line unindented, for
// the caller to place (at the start of a line, after "- ", or after its own
// indentation), and every later line indented in full.

/// A block object: each key at `indent`, a block value beneath its key one
/// level deeper.
fn encode_yay_multiline_object(obj: &HashMap<String, Value>, indent: usize) -> String {
    let pad = "  ".repeat(indent);
    let inner_pad = "  ".repeat(indent + 1);
    let mut keys: Vec<&String> = obj.keys().collect();
    keys.sort();
    let items: Vec<String> = keys
        .iter()
        .map(|k| {
            let v = &obj[*k];
            if is_block_value(v) && !matches!(v, Value::Tagged(_, _)) {
                format!(
                    "{}:\n{}{}",
                    encode_yay_key(k),
                    inner_pad,
                    encode_yay(v, indent + 1)
                )
            } else {
                format!("{}: {}", encode_yay_key(k), encode_yay(v, indent + 1))
            }
        })
        .collect();
    items.join(&format!("\n{}", pad))
}

/// A block array: each "- " at `indent`, an item's block value beside its
/// dash, one level deeper.
fn encode_yay_multiline_array(arr: &[Value], indent: usize) -> String {
    let pad = "  ".repeat(indent);
    let items: Vec<String> = arr
        .iter()
        .map(|v| format!("- {}", encode_yay(v, indent + 1)))
        .collect();
    items.join(&format!("\n{}", pad))
}

fn encode_yay_string(s: &str) -> String {
    // Use double quotes and escape special characters
    let mut result = String::from("\"");
    for c in s.chars() {
        match c {
            '"' => result.push_str("\\\""),
            '\\' => result.push_str("\\\\"),
            '\n' => result.push_str("\\n"),
            '\r' => result.push_str("\\r"),
            '\t' => result.push_str("\\t"),
            '\x08' => result.push_str("\\b"),
            '\x0c' => result.push_str("\\f"),
            c if c.is_control() => {
                result.push_str(&format!("\\u{{{:X}}}", c as u32));
            }
            c => result.push(c),
        }
    }
    result.push('"');
    result
}

fn encode_yay_bytes(bytes: &[u8]) -> String {
    if bytes.is_empty() {
        "<>".to_string()
    } else {
        let hex: String = bytes.iter().map(|b| format!("{:02x}", b)).collect();
        format!("<{}>", hex)
    }
}

fn encode_yay_key(key: &str) -> String {
    // Check if key needs quoting; a key that begins with "-" would read as a
    // list item
    if key
        .chars()
        .all(|c| c.is_alphanumeric() || c == '_' || c == '-')
        && !key.is_empty()
        && !key.starts_with('-')
    {
        key.to_string()
    } else {
        encode_yay_string(key)
    }
}

/// A tagged value's tags, outermost first, and its innermost payload.
fn collect_tags(value: &Value) -> (Vec<&str>, &Value) {
    let mut tags = Vec::new();
    let mut v = value;
    while let Value::Tagged(tag, payload) = v {
        tags.push(tag.as_str());
        v = payload;
    }
    (tags, v)
}

/// A tag in parentheses: its characters as they are, but `)` and `\`
/// escaped, and control characters as the double-quoted writer escapes them.
pub(crate) fn encode_yay_tag(tag: &str) -> String {
    let quoted = encode_yay_string(tag);
    let inner = &quoted[1..quoted.len() - 1];
    format!("({})", inner.replace("\\\"", "\"").replace(')', "\\)"))
}

fn can_inline_array(arr: &[Value]) -> bool {
    arr.len() <= 5 && arr.iter().all(is_simple_value)
}

fn can_inline_object(obj: &HashMap<String, Value>) -> bool {
    obj.len() <= 3 && obj.values().all(is_simple_value)
}

fn is_simple_value(v: &Value) -> bool {
    if let Value::Tagged(_, payload) = v {
        return is_simple_value(payload);
    }
    matches!(
        v,
        Value::Null
            | Value::Undefined
            | Value::Bool(_)
            | Value::Integer(_)
            | Value::Float(_)
            | Value::String(_)
            | Value::Bytes(_)
            | Value::Reference(_)
            | Value::Symbol(_)
    )
}

fn is_block_value(v: &Value) -> bool {
    match v {
        Value::Tagged(_, payload) => is_block_value(payload),
        Value::Array(arr) => !can_inline_array(arr),
        Value::Object(obj) => !can_inline_object(obj),
        _ => false,
    }
}

// =============================================================================
// JavaScript Encoder
// =============================================================================

fn encode_js(value: &Value, indent: usize) -> String {
    encode_js_inner(value, indent, true)
}

fn encode_js_inner(value: &Value, indent: usize, is_top_level: bool) -> String {
    let pad = "  ".repeat(indent);
    let pad1 = "  ".repeat(indent + 1);

    match value {
        Value::Undefined => "undefined".to_string(),
        Value::Null => "null".to_string(),
        Value::Bool(true) => "true".to_string(),
        Value::Bool(false) => "false".to_string(),
        Value::Integer(n) => format!("{}n", n),
        Value::Float(f) => {
            if f.is_nan() {
                "NaN".to_string()
            } else if f.is_infinite() {
                if *f > 0.0 {
                    "Infinity".to_string()
                } else {
                    "-Infinity".to_string()
                }
            } else if *f == 0.0 && f.is_sign_negative() {
                "-0".to_string()
            } else {
                format!("{}", f)
            }
        }
        Value::String(s) => encode_js_string(s),
        Value::Reference(uri) => format!("reference({})", encode_js_string(uri)),
        Value::Symbol(name) => format!("symbol({})", encode_js_string(name)),
        Value::Tagged(tag, payload) => format!(
            "tagged({}, {})",
            encode_js_string(tag),
            encode_js_inner(payload, indent, false)
        ),
        Value::Bytes(b) => {
            if b.is_empty() {
                "new Uint8Array(0)".to_string()
            } else {
                let items: Vec<String> = b.iter().map(|byte| format!("0x{:02x}", byte)).collect();
                format!("Uint8Array.from([{}])", items.join(", "))
            }
        }
        Value::Array(arr) => {
            if arr.is_empty() {
                "[]".to_string()
            } else {
                let items: Vec<String> = arr
                    .iter()
                    .map(|v| encode_js_inner(v, indent + 1, false))
                    .collect();
                let joined = items.join(", ");
                // Use multiline if: any item has newlines, or total line too long
                if contains_symbol(value)
                    || (joined.len() < 60 && !items.iter().any(|i| i.contains('\n')))
                {
                    format!("[{}]", joined)
                } else {
                    // Multiline with trailing comma
                    format!(
                        "[\n{},\n{}]",
                        items
                            .iter()
                            .map(|i| format!("{}{}", pad1, i))
                            .collect::<Vec<_>>()
                            .join(",\n"),
                        pad
                    )
                }
            }
        }
        Value::Object(obj) => {
            let has_symbol = obj.values().any(contains_symbol);
            let parenthesize = is_top_level || has_symbol;
            if obj.is_empty() {
                if parenthesize {
                    "({})".to_string()
                } else {
                    "{}".to_string()
                }
            } else {
                let mut keys: Vec<&String> = obj.keys().collect();
                keys.sort();
                let items: Vec<String> = keys
                    .iter()
                    .map(|k| {
                        // A "__proto__" key would set the prototype; a
                        // computed key makes an own property
                        let key = if k.as_str() == "__proto__" {
                            format!("[{}]", encode_js_string(k))
                        } else {
                            encode_js_string(k)
                        };
                        format!("{}: {}", key, encode_js_inner(&obj[*k], indent + 1, false))
                    })
                    .collect();
                let joined = items.join(", ");
                if has_symbol {
                    return format!("({{ {},\n}})", joined);
                }
                // Use multiline if: any item has newlines, or total line too long
                if contains_symbol(value)
                    || (joined.len() < 60 && !items.iter().any(|i| i.contains('\n')))
                {
                    if parenthesize {
                        format!("({{ {} }})", joined)
                    } else {
                        format!("{{ {} }}", joined)
                    }
                } else {
                    // Multiline with trailing comma
                    if parenthesize {
                        format!(
                            "({{\n{},\n{}}})",
                            items
                                .iter()
                                .map(|i| format!("{}{}", pad1, i))
                                .collect::<Vec<_>>()
                                .join(",\n"),
                            pad
                        )
                    } else {
                        format!(
                            "{{\n{},\n{}}}",
                            items
                                .iter()
                                .map(|i| format!("{}{}", pad1, i))
                                .collect::<Vec<_>>()
                                .join(",\n"),
                            pad
                        )
                    }
                }
            }
        }
    }
}

fn contains_symbol(value: &Value) -> bool {
    match value {
        Value::Symbol(_) => true,
        Value::Tagged(_, payload) => contains_symbol(payload),
        Value::Array(values) => values.iter().any(contains_symbol),
        Value::Object(values) => values.values().any(contains_symbol),
        _ => false,
    }
}

// =============================================================================
// Go Encoder
// =============================================================================

fn encode_go(value: &Value, indent: usize) -> String {
    let pad = "\t".repeat(indent);
    let pad1 = "\t".repeat(indent + 1);

    match value {
        Value::Undefined => "yay.Undefined{}".to_string(),
        Value::Null => "nil".to_string(),
        Value::Bool(true) => "true".to_string(),
        Value::Bool(false) => "false".to_string(),
        Value::Integer(n) => match n.to_i64() {
            Some(n) => format!("big.NewInt({})", n),
            None => format!("BigInt({})", encode_json_string(&n.to_string())),
        },
        Value::Float(f) => {
            if f.is_nan() {
                "math.NaN()".to_string()
            } else if f.is_infinite() {
                if *f > 0.0 {
                    "math.Inf(1)".to_string()
                } else {
                    "math.Inf(-1)".to_string()
                }
            } else if *f == 0.0 && f.is_sign_negative() {
                "math.Copysign(0, -1)".to_string()
            } else {
                let s = format!("{}", f);
                if s.contains('.') || s.contains('e') {
                    s
                } else {
                    format!("{}.0", s)
                }
            }
        }
        Value::String(s) => encode_json_string(s),
        Value::Reference(uri) => format!("yay.MustReference({})", encode_json_string(uri)),
        Value::Symbol(name) => format!("yay.Symbol{{Name: {}}}", encode_json_string(name)),
        Value::Tagged(tag, payload) => format!(
            "yay.Tagged{{Tag: {}, Payload: {}}}",
            encode_json_string(tag),
            encode_go(payload, indent)
        ),
        Value::Bytes(b) => {
            if b.is_empty() {
                "[]byte{}".to_string()
            } else {
                let items: Vec<String> = b.iter().map(|byte| format!("0x{:02x}", byte)).collect();
                format!("[]byte{{{}}}", items.join(", "))
            }
        }
        Value::Array(arr) => {
            if arr.is_empty() {
                "[]any{}".to_string()
            } else {
                let items: Vec<String> = arr.iter().map(|v| encode_go(v, indent + 1)).collect();
                let joined = items.join(", ");
                // Use multiline if too long or any item has newlines
                if contains_symbol(value)
                    || (joined.len() < 60 && !items.iter().any(|i| i.contains('\n')))
                {
                    format!("[]any{{{}}}", joined)
                } else {
                    format!(
                        "[]any{{\n{},\n{}}}",
                        items
                            .iter()
                            .map(|i| format!("{}{}", pad1, i))
                            .collect::<Vec<_>>()
                            .join(",\n"),
                        pad
                    )
                }
            }
        }
        Value::Object(obj) => {
            if obj.is_empty() {
                "map[string]any{}".to_string()
            } else {
                let mut keys: Vec<&String> = obj.keys().collect();
                keys.sort();
                let items: Vec<String> = keys
                    .iter()
                    .map(|k| {
                        format!(
                            "{}: {}",
                            encode_json_string(k),
                            encode_go(&obj[*k], indent + 1)
                        )
                    })
                    .collect();
                let joined = items.join(", ");
                // Use multiline if too long or any item has newlines
                if contains_symbol(value)
                    || (joined.len() < 60 && !items.iter().any(|i| i.contains('\n')))
                {
                    format!("map[string]any{{{}}}", joined)
                } else {
                    format!(
                        "map[string]any{{\n{},\n{}}}",
                        items
                            .iter()
                            .map(|i| format!("{}{}", pad1, i))
                            .collect::<Vec<_>>()
                            .join(",\n"),
                        pad
                    )
                }
            }
        }
    }
}

// =============================================================================
// Python Encoder
// =============================================================================

fn encode_python(value: &Value, indent: usize) -> String {
    let pad = "    ".repeat(indent);
    let pad1 = "    ".repeat(indent + 1);

    match value {
        Value::Undefined => "UNDEFINED".to_string(),
        Value::Null => "None".to_string(),
        Value::Bool(true) => "True".to_string(),
        Value::Bool(false) => "False".to_string(),
        Value::Integer(n) => n.to_string(),
        Value::Float(f) => {
            if f.is_nan() {
                "float(\"nan\")".to_string()
            } else if f.is_infinite() {
                if *f > 0.0 {
                    "float(\"inf\")".to_string()
                } else {
                    "float(\"-inf\")".to_string()
                }
            } else if *f == 0.0 && f.is_sign_negative() {
                "-0.0".to_string()
            } else {
                let s = format!("{}", f);
                if s.contains('.') || s.contains('e') {
                    s
                } else {
                    format!("{}.0", s)
                }
            }
        }
        Value::String(s) => encode_json_string(s),
        Value::Reference(uri) => format!("Reference({})", encode_json_string(uri)),
        Value::Symbol(name) => format!("Symbol({})", encode_json_string(name)),
        Value::Tagged(tag, payload) => format!(
            "Tagged({}, {})",
            encode_json_string(tag),
            encode_python(payload, indent)
        ),
        Value::Bytes(b) => {
            if b.is_empty() {
                "b''".to_string()
            } else {
                let hex: String = b.iter().map(|byte| format!("{:02x}", byte)).collect();
                format!("bytes.fromhex(\"{}\")", hex)
            }
        }
        Value::Array(arr) => {
            if arr.is_empty() {
                "[]".to_string()
            } else {
                let items: Vec<String> = arr.iter().map(|v| encode_python(v, 0)).collect();
                let single_line = format!("[{}]", items.join(", "));
                if !items.iter().any(|i| i.contains('\n')) {
                    single_line
                } else {
                    let items: Vec<String> =
                        arr.iter().map(|v| encode_python(v, indent + 1)).collect();
                    format!(
                        "[\n{}\n{}]",
                        items
                            .iter()
                            .map(|i| format!("{}{},", pad1, i))
                            .collect::<Vec<_>>()
                            .join("\n"),
                        pad
                    )
                }
            }
        }
        Value::Object(obj) => {
            if obj.is_empty() {
                "{}".to_string()
            } else {
                let mut keys: Vec<&String> = obj.keys().collect();
                keys.sort();
                let items: Vec<String> = keys
                    .iter()
                    .map(|k| format!("{}: {}", encode_json_string(k), encode_python(&obj[*k], 0)))
                    .collect();
                let single_line = format!("{{{}}}", items.join(", "));
                if !items.iter().any(|i| i.contains('\n')) {
                    single_line
                } else {
                    let items: Vec<String> = keys
                        .iter()
                        .map(|k| {
                            format!(
                                "{}: {}",
                                encode_json_string(k),
                                encode_python(&obj[*k], indent + 1)
                            )
                        })
                        .collect();
                    format!(
                        "{{\n{}\n{}}}",
                        items
                            .iter()
                            .map(|i| format!("{}{},", pad1, i))
                            .collect::<Vec<_>>()
                            .join("\n"),
                        pad
                    )
                }
            }
        }
    }
}

// =============================================================================
// Rust Encoder
// =============================================================================

fn encode_rust(value: &Value, indent: usize) -> String {
    let pad = "    ".repeat(indent);
    let pad1 = "    ".repeat(indent + 1);

    match value {
        Value::Undefined => "Value::Undefined".to_string(),
        Value::Null => "Value::Null".to_string(),
        Value::Bool(b) => format!("Value::Bool({})", b),
        Value::Integer(n) => format!("Value::Integer({}.into())", n),
        Value::Float(f) => {
            if f.is_nan() {
                "Value::Float(f64::NAN)".to_string()
            } else if f.is_infinite() {
                if *f > 0.0 {
                    "Value::Float(f64::INFINITY)".to_string()
                } else {
                    "Value::Float(f64::NEG_INFINITY)".to_string()
                }
            } else if *f == 0.0 && f.is_sign_negative() {
                "Value::Float(-0.0)".to_string()
            } else {
                let s = format!("{}", f);
                if s.contains('.') || s.contains('e') {
                    format!("Value::Float({})", s)
                } else {
                    format!("Value::Float({}.0)", s)
                }
            }
        }
        Value::String(s) => format!("Value::String({}.into())", encode_json_string(s)),
        Value::Reference(uri) => format!("Value::reference({}).unwrap()", encode_json_string(uri)),
        Value::Symbol(name) => format!("Value::Symbol({}.into())", encode_json_string(name)),
        Value::Tagged(tag, payload) => format!(
            "Value::Tagged({}.into(), Box::new({}))",
            encode_json_string(tag),
            encode_rust(payload, indent)
        ),
        Value::Bytes(b) => {
            if b.is_empty() {
                "Value::Bytes(vec![])".to_string()
            } else {
                let items: Vec<String> = b.iter().map(|byte| format!("0x{:02x}", byte)).collect();
                format!("Value::Bytes(vec![{}])", items.join(", "))
            }
        }
        Value::Array(arr) => {
            if arr.is_empty() {
                "Value::Array(vec![])".to_string()
            } else {
                let items: Vec<String> = arr.iter().map(|v| encode_rust(v, indent + 1)).collect();
                let single_line = format!("Value::Array(vec![{}])", items.join(", "));
                if contains_symbol(value) || (single_line.len() < 50 && !single_line.contains('\n'))
                {
                    single_line
                } else {
                    format!(
                        "Value::Array(vec![\n{}\n{}])",
                        items
                            .iter()
                            .map(|i| format!("{}{},", pad1, i))
                            .collect::<Vec<_>>()
                            .join("\n"),
                        pad
                    )
                }
            }
        }
        Value::Object(obj) => {
            if obj.is_empty() {
                "Value::Object(HashMap::new())".to_string()
            } else {
                let mut keys: Vec<&String> = obj.keys().collect();
                keys.sort();
                let items: Vec<String> = keys
                    .iter()
                    .map(|k| {
                        format!(
                            "({}.into(), {})",
                            encode_json_string(k),
                            encode_rust(&obj[*k], indent + 1)
                        )
                    })
                    .collect();
                if contains_symbol(value)
                    || (indent > 0 && obj.values().any(|value| value == &Value::Undefined))
                {
                    return format!("Value::Object(HashMap::from([{}]))", items.join(", "));
                }
                format!(
                    "Value::Object(HashMap::from([\n{}\n{}]))",
                    items
                        .iter()
                        .map(|i| format!("{}{},", pad1, i))
                        .collect::<Vec<_>>()
                        .join("\n"),
                    pad
                )
            }
        }
    }
}

// =============================================================================
// C Encoder
// =============================================================================

const C_INDENT: &str = "    ";
const C_MAX_LINE: usize = 72;

fn encode_c(value: &Value) -> String {
    encode_c_value(value, 0)
}

fn encode_c_value(value: &Value, indent: usize) -> String {
    match value {
        Value::Undefined => "yay_undefined()".to_string(),
        Value::Null => "yay_null()".to_string(),
        Value::Bool(true) => "yay_bool(true)".to_string(),
        Value::Bool(false) => "yay_bool(false)".to_string(),
        Value::Integer(n) => match n.to_i64() {
            Some(n) => format!("yay_int({})", n),
            None => format!(
                "yay_int_from_str({}, {})",
                encode_c_string(&n.magnitude().to_string()),
                n.sign() == num_bigint::Sign::Minus
            ),
        },
        Value::Float(f) => {
            if f.is_nan() {
                "yay_float(NAN)".to_string()
            } else if f.is_infinite() {
                if *f > 0.0 {
                    "yay_float(INFINITY)".to_string()
                } else {
                    "yay_float(-INFINITY)".to_string()
                }
            } else if *f == 0.0 && f.is_sign_negative() {
                "yay_float(-0.0)".to_string()
            } else {
                let s = format!("{}", f);
                if s.contains('.') || s.contains('e') {
                    format!("yay_float({})", s)
                } else {
                    format!("yay_float({}.0)", s)
                }
            }
        }
        Value::String(s) => format!("yay_string({})", encode_c_string(s)),
        Value::Reference(uri) => format!("yay_reference({})", encode_c_string(uri)),
        Value::Symbol(name) => format!("yay_symbol({})", encode_c_string(name)),
        Value::Tagged(tag, payload) => format!(
            "yay_tagged({}, {})",
            encode_c_string(tag),
            encode_c_value(payload, indent)
        ),
        Value::Bytes(b) => {
            if b.is_empty() {
                "yay_bytes_from_hex(\"\")".to_string()
            } else {
                let hex: String = b.iter().map(|byte| format!("{:02x}", byte)).collect();
                format!("yay_bytes_from_hex(\"{}\")", hex)
            }
        }
        Value::Array(arr) => {
            if arr.is_empty() {
                "yay_array()".to_string()
            } else {
                let items: Vec<String> =
                    arr.iter().map(|v| encode_c_value(v, indent + 1)).collect();
                format_c_macro("YAY_ARRAY", &items, indent, arr.iter().any(contains_symbol))
            }
        }
        Value::Object(obj) => {
            if obj.is_empty() {
                "yay_object()".to_string()
            } else {
                let mut keys: Vec<&String> = obj.keys().collect();
                keys.sort();
                let items: Vec<String> = keys
                    .iter()
                    .flat_map(|k| vec![encode_c_string(k), encode_c_value(&obj[*k], indent + 1)])
                    .collect();
                format_c_macro(
                    "YAY_OBJECT",
                    &items,
                    indent,
                    obj.values().any(contains_symbol),
                )
            }
        }
    }
}

/// Format a macro call, inlining if short enough, otherwise one arg per line.
/// For YAY_OBJECT, keeps key-value pairs together on the same line when they fit.
fn format_c_macro(name: &str, args: &[String], indent: usize, force_inline: bool) -> String {
    // Try single-line first
    let single = format!("{}({})", name, args.join(", "));
    let prefix_len = indent * C_INDENT.len();
    if force_inline || prefix_len + single.len() <= C_MAX_LINE {
        return single;
    }

    let pad = C_INDENT.repeat(indent + 1);
    let mut result = format!("{}(\n", name);

    if name == "YAY_OBJECT" {
        // Group args in pairs: key, value
        for (i, chunk) in args.chunks(2).enumerate() {
            let pair = chunk.join(", ");
            let is_last = i == args.len() / 2 - 1;
            let suffix = if is_last { "" } else { "," };
            result.push_str(&pad);
            result.push_str(&pair);
            result.push_str(suffix);
            result.push('\n');
        }
    } else {
        for (i, arg) in args.iter().enumerate() {
            let is_last = i == args.len() - 1;
            let suffix = if is_last { "" } else { "," };
            result.push_str(&pad);
            result.push_str(arg);
            result.push_str(suffix);
            result.push('\n');
        }
    }

    result.push_str(&C_INDENT.repeat(indent));
    result.push(')');
    result
}

fn encode_c_string(s: &str) -> String {
    let mut result = String::from("\"");
    for c in s.chars() {
        match c {
            '"' => result.push_str("\\\""),
            '\\' => result.push_str("\\\\"),
            '\n' => result.push_str("\\n"),
            '\r' => result.push_str("\\r"),
            '\t' => result.push_str("\\t"),
            '\x08' => result.push_str("\\b"),
            '\x0c' => result.push_str("\\f"),
            c if c.is_control() => {
                result.push_str(&format!("\\x{:02x}", c as u32));
            }
            c => result.push(c),
        }
    }
    result.push('"');
    result
}

// =============================================================================
// Java Encoder
// =============================================================================

fn encode_java(value: &Value, indent: usize) -> String {
    let pad = "    ".repeat(indent);
    let pad1 = "    ".repeat(indent + 1);

    match value {
        Value::Undefined => "Undefined.INSTANCE".to_string(),
        Value::Null => "null".to_string(),
        Value::Bool(true) => "true".to_string(),
        Value::Bool(false) => "false".to_string(),
        Value::Integer(n) => format!("BigInteger.valueOf({})", n),
        Value::Float(f) => {
            if f.is_nan() {
                "Double.NaN".to_string()
            } else if f.is_infinite() {
                if *f > 0.0 {
                    "Double.POSITIVE_INFINITY".to_string()
                } else {
                    "Double.NEGATIVE_INFINITY".to_string()
                }
            } else if *f == 0.0 && f.is_sign_negative() {
                "-0.0".to_string()
            } else {
                let s = format!("{}", f);
                if s.contains('.') || s.contains('e') {
                    s
                } else {
                    format!("{}.0", s)
                }
            }
        }
        Value::String(s) => encode_java_string(s),
        Value::Reference(uri) => format!("new Reference({})", encode_java_string(uri)),
        Value::Symbol(name) => format!("new Symbol({})", encode_java_string(name)),
        Value::Tagged(tag, payload) => format!(
            "new Tagged({}, {})",
            encode_java_string(tag),
            encode_java(payload, indent)
        ),
        Value::Bytes(b) => {
            if b.is_empty() {
                "new byte[0]".to_string()
            } else {
                let items: Vec<String> = b
                    .iter()
                    .map(|byte| format!("(byte) 0x{:02x}", byte))
                    .collect();
                format!("new byte[] {{{}}}", items.join(", "))
            }
        }
        Value::Array(arr) => {
            if arr.is_empty() {
                "List.of()".to_string()
            } else {
                // Always try single-line first, only go multi-line if items are multi-line
                let items: Vec<String> = arr.iter().map(|v| encode_java(v, 0)).collect();
                let constructor = if arr.iter().any(|value| matches!(value, Value::Null)) {
                    "Arrays.asList"
                } else {
                    "List.of"
                };
                let single_line = format!("{}({})", constructor, items.join(", "));
                if !items.iter().any(|i| i.contains('\n')) {
                    single_line
                } else {
                    let items: Vec<String> =
                        arr.iter().map(|v| encode_java(v, indent + 1)).collect();
                    format!(
                        "{}(\n{}\n{})",
                        constructor,
                        items
                            .iter()
                            .map(|i| format!("{}{}", pad1, i))
                            .collect::<Vec<_>>()
                            .join(",\n"),
                        pad
                    )
                }
            }
        }
        Value::Object(obj) => {
            if obj.is_empty() {
                "Map.of()".to_string()
            } else {
                let mut keys: Vec<&String> = obj.keys().collect();
                keys.sort();
                // Always try single-line first
                let items: Vec<String> = keys
                    .iter()
                    .flat_map(|k| vec![encode_java_string(k), encode_java(&obj[*k], 0)])
                    .collect();
                let single_line = format!("Map.of({})", items.join(", "));
                if !items.iter().any(|i| i.contains('\n')) {
                    single_line
                } else {
                    let pairs: Vec<String> = keys
                        .iter()
                        .map(|k| {
                            format!(
                                "{}{}, {}",
                                pad1,
                                encode_java_string(k),
                                encode_java(&obj[*k], indent + 1)
                            )
                        })
                        .collect();
                    format!("Map.of(\n{}\n{})", pairs.join(",\n"), pad)
                }
            }
        }
    }
}

fn encode_java_string(s: &str) -> String {
    let mut result = String::from("\"");
    for c in s.chars() {
        match c {
            '"' => result.push_str("\\\""),
            '\\' => result.push_str("\\\\"),
            '\n' => result.push_str("\\n"),
            '\r' => result.push_str("\\r"),
            '\t' => result.push_str("\\t"),
            '\x08' => result.push_str("\\b"),
            '\x0c' => result.push_str("\\f"),
            c => result.push(c),
        }
    }
    result.push('"');
    result
}

// =============================================================================
// Scheme Encoder
// =============================================================================

/// A symbol name that reads back as itself after a quote in any Scheme: an
/// ordinary identifier that starts with a letter or one of `!$%&*/:<=>?^_~`
/// and continues with those, digits, `+`, `-`, `.` and `@`. Any other name,
/// the empty name included, is written `(string->symbol "...")`.
fn is_plain_scheme_identifier(name: &str) -> bool {
    let initial = |c: char| c.is_ascii_alphabetic() || "!$%&*/:<=>?^_~".contains(c);
    let mut chars = name.chars();
    match chars.next() {
        Some(c) if initial(c) => {
            chars.all(|c| initial(c) || c.is_ascii_digit() || "+-.@".contains(c))
        }
        _ => false,
    }
}

fn encode_scheme(value: &Value) -> String {
    match value {
        Value::Undefined => "*unspecified*".to_string(),
        Value::Null => "#nil".to_string(),
        Value::Bool(true) => "#t".to_string(),
        Value::Bool(false) => "#f".to_string(),
        Value::Integer(n) => n.to_string(),
        Value::Float(f) => {
            if f.is_nan() {
                "+nan.0".to_string()
            } else if f.is_infinite() {
                if *f > 0.0 {
                    "+inf.0".to_string()
                } else {
                    "-inf.0".to_string()
                }
            } else if *f == 0.0 && f.is_sign_negative() {
                "-0.0".to_string()
            } else {
                let s = format!("{}", f);
                if s.contains('.') || s.contains('e') {
                    s
                } else {
                    format!("{}.0", s)
                }
            }
        }
        Value::String(s) => encode_scheme_string(s),
        Value::Reference(uri) => format!("(make-reference {})", encode_scheme_string(uri)),
        Value::Symbol(name) => {
            if is_plain_scheme_identifier(name) {
                format!("'{}", name)
            } else {
                format!("(string->symbol {})", encode_json_string(name))
            }
        }
        Value::Tagged(tag, payload) => format!(
            "(make-tagged {} {})",
            encode_scheme_string(tag),
            encode_scheme(payload)
        ),
        Value::Bytes(b) => {
            if b.is_empty() {
                "#vu8()".to_string()
            } else {
                let items: Vec<String> = b.iter().map(|byte| byte.to_string()).collect();
                format!("#vu8({})", items.join(" "))
            }
        }
        Value::Array(arr) => {
            if arr.is_empty() {
                "#()".to_string()
            } else {
                let items: Vec<String> = arr.iter().map(encode_scheme).collect();
                format!("#({})", items.join(" "))
            }
        }
        Value::Object(obj) => {
            if obj.is_empty() {
                "()".to_string()
            } else {
                let mut keys: Vec<&String> = obj.keys().collect();
                keys.sort();
                let items: Vec<String> = keys
                    .iter()
                    .map(|k| {
                        format!(
                            "({} . {})",
                            encode_scheme_string(k),
                            encode_scheme(&obj[*k])
                        )
                    })
                    .collect();
                format!("({})", items.join(" "))
            }
        }
    }
}

fn encode_scheme_string(s: &str) -> String {
    let mut result = String::from("\"");
    for c in s.chars() {
        let code = c as u32;
        match c {
            '"' => result.push_str("\\\""),
            '\\' => result.push_str("\\\\"),
            '\n' => result.push_str("\\n"),
            '\r' => result.push_str("\\r"),
            '\t' => result.push_str("\\t"),
            '\x08' => result.push_str("\\b"),
            '\x0c' => result.push_str("\\f"),
            _ if code > 127 && code <= 0xFFFF => {
                result.push_str(&format!("\\u{:04X}", code));
            }
            _ if code > 0xFFFF => {
                // Emoji or other high code points - keep as literal
                result.push(c);
            }
            c => result.push(c),
        }
    }
    result.push('"');
    result
}

// =============================================================================
// JSON Encoder
// =============================================================================

fn encode_json(value: &Value, indent: usize) -> String {
    let pad = "  ".repeat(indent);
    let pad1 = "  ".repeat(indent + 1);

    match value {
        Value::Undefined => encode_json_string("#undefined"),
        Value::Null => "null".to_string(),
        Value::Bool(true) => "true".to_string(),
        Value::Bool(false) => "false".to_string(),
        Value::Integer(n) => n.to_string(),
        Value::Float(f) => {
            if f.is_nan() || f.is_infinite() {
                "null".to_string() // JSON doesn't support NaN/Infinity
            } else {
                format!("{}", f)
            }
        }
        Value::String(s) => encode_json_string(s),
        Value::Reference(uri) => encode_json_string(&format!("${}", uri)),
        Value::Symbol(name) => encode_json_string(&format!("%{}", name)),
        Value::Tagged(tag, payload) => format!(
            "{{\n{}\"#tag\": {},\n{}\"payload\": {}\n{}}}",
            pad1,
            encode_json_string(tag),
            pad1,
            encode_json(payload, indent + 1),
            pad
        ),
        Value::Bytes(_) => "null".to_string(), // JSON doesn't support bytes
        Value::Array(arr) => {
            if arr.is_empty() {
                "[]".to_string()
            } else {
                let items: Vec<String> = arr.iter().map(|v| encode_json(v, indent + 1)).collect();
                format!(
                    "[\n{}\n{}]",
                    items
                        .iter()
                        .map(|i| format!("{}{}", pad1, i))
                        .collect::<Vec<_>>()
                        .join(",\n"),
                    pad
                )
            }
        }
        Value::Object(obj) => {
            if obj.is_empty() {
                "{}".to_string()
            } else {
                let mut keys: Vec<&String> = obj.keys().collect();
                keys.sort();
                let items: Vec<String> = keys
                    .iter()
                    .map(|k| {
                        format!(
                            "{}: {}",
                            encode_json_string(k),
                            encode_json(&obj[*k], indent + 1)
                        )
                    })
                    .collect();
                format!(
                    "{{\n{}\n{}}}",
                    items
                        .iter()
                        .map(|i| format!("{}{}", pad1, i))
                        .collect::<Vec<_>>()
                        .join(",\n"),
                    pad
                )
            }
        }
    }
}

fn encode_json_string(s: &str) -> String {
    let mut result = String::from("\"");
    for c in s.chars() {
        match c {
            '"' => result.push_str("\\\""),
            '\\' => result.push_str("\\\\"),
            '\n' => result.push_str("\\n"),
            '\r' => result.push_str("\\r"),
            '\t' => result.push_str("\\t"),
            '\x08' => result.push_str("\\b"),
            '\x0c' => result.push_str("\\f"),
            c if c.is_control() => {
                result.push_str(&format!("\\u{:04x}", c as u32));
            }
            c => result.push(c),
        }
    }
    result.push('"');
    result
}

/// Encode a string for JavaScript, preferring single quotes when the string
/// contains double quotes but no single quotes (reduces escaping).
fn encode_js_string(s: &str) -> String {
    let has_double = s.contains('"');
    let has_single = s.contains('\'');

    // Prefer single quotes if string has double quotes but no single quotes
    if has_double && !has_single {
        let mut result = String::from("'");
        for c in s.chars() {
            match c {
                '\\' => result.push_str("\\\\"),
                '\n' => result.push_str("\\n"),
                '\r' => result.push_str("\\r"),
                '\t' => result.push_str("\\t"),
                '\x08' => result.push_str("\\b"),
                '\x0c' => result.push_str("\\f"),
                c if c.is_control() => {
                    result.push_str(&format!("\\u{:04x}", c as u32));
                }
                c => result.push(c),
            }
        }
        result.push('\'');
        result
    } else {
        // Use double quotes (escape double quotes if present)
        encode_json_string(s)
    }
}

// =============================================================================
// YSON Encoder
// =============================================================================

fn encode_yson(value: &Value, indent: usize) -> String {
    let pad = "  ".repeat(indent);
    let pad1 = "  ".repeat(indent + 1);

    match value {
        Value::Undefined => encode_json_string("#undefined"),
        Value::Null => "null".to_string(),
        Value::Bool(true) => "true".to_string(),
        Value::Bool(false) => "false".to_string(),
        Value::Integer(n) if n.sign() == num_bigint::Sign::Minus => format!("\"{}\"", n),
        Value::Integer(n) => format!("\"+{}\"", n), // BigInt, as smallcaps writes it
        Value::Float(f) => {
            if f.is_nan() {
                "\"#NaN\"".to_string()
            } else if f.is_infinite() {
                if *f > 0.0 {
                    "\"#Infinity\"".to_string()
                } else {
                    "\"#-Infinity\"".to_string()
                }
            } else {
                format!("{}", f)
            }
        }
        Value::String(s) => encode_yson_string(s),
        Value::Reference(uri) => encode_json_string(&format!("${}", uri)),
        Value::Symbol(name) => encode_json_string(&format!("%{}", name)),
        Value::Tagged(tag, payload) => format!(
            "{{\n{}\"#tag\": {},\n{}\"payload\": {}\n{}}}",
            pad1,
            encode_yson_string(tag),
            pad1,
            encode_yson(payload, indent + 1),
            pad
        ),
        Value::Bytes(b) => {
            // Bytes prefix
            let hex: String = b.iter().map(|byte| format!("{:02x}", byte)).collect();
            format!("\"*{}\"", hex)
        }
        Value::Array(arr) => {
            if arr.is_empty() {
                "[]".to_string()
            } else {
                let items: Vec<String> = arr.iter().map(|v| encode_yson(v, indent + 1)).collect();
                format!(
                    "[\n{}\n{}]",
                    items
                        .iter()
                        .map(|i| format!("{}{}", pad1, i))
                        .collect::<Vec<_>>()
                        .join(",\n"),
                    pad
                )
            }
        }
        Value::Object(obj) => {
            if obj.is_empty() {
                "{}".to_string()
            } else {
                let mut keys: Vec<&String> = obj.keys().collect();
                keys.sort();
                let items: Vec<String> = keys
                    .iter()
                    .map(|k| {
                        format!(
                            "{}: {}",
                            encode_yson_key(k),
                            encode_yson(&obj[*k], indent + 1)
                        )
                    })
                    .collect();
                format!(
                    "{{\n{}\n{}}}",
                    items
                        .iter()
                        .map(|i| format!("{}{}", pad1, i))
                        .collect::<Vec<_>>()
                        .join(",\n"),
                    pad
                )
            }
        }
    }
}

/// An object key: one that begins with `#`, `*` or `!` takes the `!`
/// escape, so that no key reads as smallcaps' `#tag` or a special.
fn encode_yson_key(k: &str) -> String {
    if k.starts_with(['#', '*', '!']) {
        let json = encode_json_string(k);
        format!("\"!{}", &json[1..])
    } else {
        encode_json_string(k)
    }
}

fn encode_yson_string(s: &str) -> String {
    // Check if string starts with a reserved prefix (! through /)
    let needs_escape = s
        .chars()
        .next()
        .map(|c| ('!'..='/').contains(&c))
        .unwrap_or(false);

    if needs_escape {
        // Escape with ! prefix. Slice the ENCODED string: escapes make it
        // longer than s, and slicing by s.len() cut the tail off.
        let json = encode_json_string(s);
        format!("\"!{}", &json[1..])
    } else {
        encode_json_string(s)
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_encode_js_integer() {
        let value = Value::Integer(42.into());
        assert_eq!(encode(&value, Format::JavaScript), "42n");
    }

    #[test]
    fn test_encode_go_integer() {
        let value = Value::Integer(42.into());
        assert_eq!(encode(&value, Format::Go), "big.NewInt(42)");
    }

    #[test]
    fn test_encode_yson_escaped_string_with_escapes() {
        // A string with a reserved prefix is escaped with "!"; JSON escapes
        // inside it must not shorten the result.
        let value = Value::String("# Title\n\nBody with \"quotes\".\n".to_string());
        assert_eq!(
            encode(&value, Format::Yson),
            "\"!# Title\\n\\nBody with \\\"quotes\\\".\\n\""
        );
    }

    #[test]
    fn test_encode_yson_bytes() {
        let value = Value::Bytes(vec![0xca, 0xfe]);
        assert_eq!(encode(&value, Format::Yson), "\"*cafe\"");
    }

    #[test]
    fn test_encode_yson_bigint() {
        let value = Value::Integer(12345678901234567890u64.into());
        assert_eq!(encode(&value, Format::Yson), "\"+12345678901234567890\"");
    }

    #[test]
    fn test_encode_yson_escaped_string() {
        let value = Value::String("*hello".into());
        assert_eq!(encode(&value, Format::Yson), "\"!*hello\"");
    }

    #[test]
    fn test_encode_yson_nan() {
        let value = Value::Float(f64::NAN);
        assert_eq!(encode(&value, Format::Yson), "\"#NaN\"");
    }

    #[test]
    fn test_encode_yson_infinity() {
        let value = Value::Float(f64::INFINITY);
        assert_eq!(encode(&value, Format::Yson), "\"#Infinity\"");
    }

    #[test]
    fn test_encode_yson_neg_infinity() {
        let value = Value::Float(f64::NEG_INFINITY);
        assert_eq!(encode(&value, Format::Yson), "\"#-Infinity\"");
    }

    #[test]
    fn test_encode_slash_unescaped() {
        // "\/" is a legal escape to read, but "/" needs none: the encoders
        // write it as itself.
        let value = Value::Object(
            [(
                "a/b".to_string(),
                Value::String("kriskowal.com/go/cask".into()),
            )]
            .into_iter()
            .collect(),
        );
        let text = encode(&value, Format::Yay);
        assert_eq!(text, "{\"a/b\": \"kriskowal.com/go/cask\"}");
        assert_eq!(crate::parse(&text).unwrap(), value);
        assert_eq!(
            encode(&Value::String("a/b".into()), Format::Scheme),
            "\"a/b\""
        );
    }

    #[test]
    fn test_encode_yay_key_beginning_with_dash() {
        // In block form, a bare key that begins with "-" reads as a list item.
        let value = Value::Object(
            [("-a", 1), ("---", 2), ("a-b", 3), ("b", 4)]
                .iter()
                .map(|(k, v)| (k.to_string(), Value::Integer((*v).into())))
                .collect(),
        );
        let text = encode(&value, Format::Yay);
        assert_eq!(text, "\"---\": 2\n\"-a\": 1\na-b: 3\nb: 4");
        assert_eq!(crate::parse(&text).unwrap(), value);
    }

    #[test]
    fn test_encode_yay_nested_blocks() {
        fn n(i: i32) -> Value {
            Value::Integer(i.into())
        }
        fn obj(pairs: Vec<(&str, Value)>) -> Value {
            Value::Object(pairs.into_iter().map(|(k, v)| (k.to_string(), v)).collect())
        }
        // An array under a key is indented under it, and each later item is
        // at its first item's indent, at every depth.
        let big = obj(vec![("p", n(1)), ("q", n(2)), ("r", n(3)), ("s", n(4))]);
        let cases = vec![
            (
                obj(vec![(
                    "a",
                    Value::Array(vec![Value::Array(vec![n(1)]), big.clone(), n(2)]),
                )]),
                "a:\n  - [1]\n  - p: 1\n    q: 2\n    r: 3\n    s: 4\n  - 2",
            ),
            (
                obj(vec![(
                    "x",
                    obj(vec![
                        ("k", Value::Array(vec![n(1), n(2), big.clone()])),
                        ("t", obj(vec![])),
                    ]),
                )]),
                "x:\n  k:\n    - 1\n    - 2\n    - p: 1\n      q: 2\n      r: 3\n      s: 4\n  t: {}",
            ),
            (
                Value::Array(vec![obj(vec![("a", big.clone()), ("b", n(2))]), n(3)]),
                "- a:\n    p: 1\n    q: 2\n    r: 3\n    s: 4\n  b: 2\n- 3",
            ),
        ];
        for (value, text) in cases {
            assert_eq!(encode(&value, Format::Yay), text);
            assert_eq!(crate::parse(text).unwrap(), value, "{}", text);
        }
    }
}

#[cfg(test)]
mod scheme_tests {
    use super::*;

    #[test]
    fn scheme_speaks_guile() {
        let sym = |s: &str| encode_scheme(&Value::Symbol(s.to_string()));
        assert_eq!(sym("method-name"), "'method-name");
        assert_eq!(sym("@@iterator"), "(string->symbol \"@@iterator\")");
        assert_eq!(sym(""), "(string->symbol \"\")");
        assert_eq!(sym("a)b"), "(string->symbol \"a)b\")");
        assert_eq!(sym("1"), "(string->symbol \"1\")");
        assert_eq!(sym("+"), "(string->symbol \"+\")");
        assert_eq!(encode_scheme(&Value::Null), "#nil");
        assert_eq!(encode_scheme(&Value::Undefined), "*unspecified*");
        assert_eq!(encode_scheme(&Value::Bytes(vec![0, 0, 0])), "#vu8(0 0 0)");
        assert_eq!(encode_scheme(&Value::Bytes(vec![])), "#vu8()");
    }
}
