use libyay::{encode, parse, parse_shon, parse_yson, Format, Value};

#[test]
fn symbols_compare_by_name_and_not_as_strings() {
    let a = Value::Symbol("method".into());
    assert_eq!(a, Value::Symbol("method".into()));
    assert_ne!(a, Value::Symbol("other".into()));
    assert_ne!(a, Value::String("method".into()));
    assert_eq!(a.as_symbol(), Some("method"));
}

#[test]
fn symbols_round_trip_through_yay_and_yson() {
    for source in ["()", "(method)", "(a) (tag)", "[(a), (b) (tag)]"] {
        let value = parse(source).unwrap();
        assert_eq!(parse(&encode(&value, Format::Yay)).unwrap(), value);
        assert_eq!(parse_yson(&encode(&value, Format::Yson)).unwrap(), value);
    }
    assert_eq!(
        parse_yson("\"!%literal\"").unwrap(),
        Value::String("%literal".into())
    );
}

#[test]
fn symbol_led_block_array_preserves_string_values() {
    let value = Value::Array(vec![
        Value::Symbol("call".into()),
        Value::String("42".into()),
        Value::String("true".into()),
        Value::String("null".into()),
        Value::String("e".into()),
        Value::Object(Default::default()),
    ]);

    let source = encode(&value, Format::Yay);
    assert_eq!(parse(&source).unwrap(), value, "encoded as {source:?}");
}

#[test]
fn shon_s_makes_a_symbol() {
    let args = ["-S".to_string(), "list".to_string()];
    assert_eq!(
        parse_shon(&args),
        Ok((Value::Symbol("list".into()), args.len()))
    );
}
