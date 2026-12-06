//! Reads every case in test/yay and test/nay with the Rust port and prints
//! one JSON line per case: the value it reads, in the canonical form every
//! observe driver shares, or the whole message of its error.
//!
//! Usage: cargo run --release -- <repo>

use libyay::{parse_with_filename, Value};
use std::fmt::Write;
use std::{env, fs, path::Path};

fn hex(bytes: &[u8]) -> String {
    let mut s = String::new();
    for b in bytes {
        write!(s, "{:02x}", b).unwrap();
    }
    s
}

fn json_str(s: &str) -> String {
    let mut out = String::from("\"");
    for c in s.chars() {
        match c {
            '"' => out.push_str("\\\""),
            '\\' => out.push_str("\\\\"),
            c if (c as u32) < 0x20 => write!(out, "\\u{:04x}", c as u32).unwrap(),
            c => out.push(c),
        }
    }
    out.push('"');
    out
}

fn canon(v: &Value) -> String {
    match v {
        Value::Undefined => "[\"undefined\"]".into(),
        Value::Null => "[\"null\"]".into(),
        Value::Bool(b) => format!("[\"bool\",{}]", b),
        Value::Integer(i) => format!("[\"int\",\"{}\"]", i),
        Value::Float(f) if f.is_nan() => "[\"float\",\"nan\"]".into(),
        Value::Float(f) => format!("[\"float\",\"{:016x}\"]", f.to_bits()),
        Value::String(s) => format!("[\"str\",\"{}\"]", hex(s.as_bytes())),
        Value::Bytes(b) => format!("[\"bytes\",\"{}\"]", hex(b)),
        Value::Array(items) => {
            let items: Vec<String> = items.iter().map(canon).collect();
            format!("[\"array\",[{}]]", items.join(","))
        }
        Value::Object(map) => {
            let pairs: Vec<String> = map
                .iter()
                .map(|(k, v)| format!("[\"{}\",{}]", hex(k.as_bytes()), canon(v)))
                .collect();
            format!("[\"object\",[{}]]", pairs.join(","))
        }
        Value::Tagged(tag, payload) => {
            format!("[\"tag\",\"{}\",{}]", hex(tag.as_bytes()), canon(payload))
        }
        Value::Reference(r) => format!("[\"ref\",\"{}\"]", hex(r.as_str().as_bytes())),
        Value::Symbol(name) => format!("[\"symbol\",\"{}\"]", hex(name.as_bytes())),
    }
}

fn main() {
    let root = env::args().nth(1).expect("usage: observe <repo>");
    for kind in ["yay", "nay"] {
        let dir = Path::new(&root).join("test").join(kind);
        let mut names: Vec<String> = fs::read_dir(&dir)
            .unwrap()
            .map(|e| e.unwrap().file_name().to_string_lossy().to_string())
            .filter(|n| n.ends_with(&format!(".{}", kind)))
            .collect();
        names.sort();
        for name in names {
            let base = &name[..name.len() - 4];
            // As fixtures.rs reads them: a UTF-8 string, the file name given.
            let text = fs::read_to_string(dir.join(&name)).unwrap();
            let body = match parse_with_filename(&text, Some(&name)) {
                Ok(v) => format!("\"value\":{}", canon(&v)),
                Err(e) => format!("\"error\":{}", json_str(e.to_string().trim())),
            };
            println!("{{\"case\":\"{}/{}\",{}}}", kind, base, body);
        }
    }
}
