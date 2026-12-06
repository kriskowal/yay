package yay

import (
	"math"
	"math/big"
	"testing"
)

func TestMarshal(t *testing.T) {
	values := []any{
		Undefined{}, nil, true, big.NewInt(42), math.Copysign(0, -1),
		"text", "don't \"panic\"\n", []byte{0xca, 0xfe}, Symbol{Name: "name"},
		Tagged{Tag: "kind", Payload: Undefined{}},
		[]any{Undefined{}, nil}, map[string]any{"a": Undefined{}},
	}
	for _, value := range values {
		text, err := Marshal(value)
		if err != nil {
			t.Fatalf("Marshal(%#v): %v", value, err)
		}
		got, err := Unmarshal(text)
		if err != nil {
			t.Fatalf("Unmarshal(%q): %v", text, err)
		}
		if !deepEqual(got, value) {
			t.Errorf("round trip %q: got %#v, want %#v", text, got, value)
		}
	}
	negativeZero, err := Marshal(math.Copysign(0, -1))
	if err != nil || string(negativeZero) != "-0.0" {
		t.Errorf("negative zero = %q, %v; want -0.0", negativeZero, err)
	}
}

func TestMarshalRejectsInvalidUTF8(t *testing.T) {
	bad := string([]byte{'a', 0xff, 'b'})
	values := []any{bad, map[string]any{bad: 1}, Tagged{Tag: bad, Payload: 1}, Symbol{Name: bad}}
	for _, value := range values {
		if _, err := Marshal(value); err == nil || err.Error() != "Illegal surrogate" {
			t.Errorf("Marshal(%#v) error = %v, want Illegal surrogate", value, err)
		}
	}
}

func TestUnmarshalRejectsInvalidUTF8(t *testing.T) {
	if _, err := Unmarshal([]byte{'\'', 0xff, '\''}); err == nil || err.Error() != "Illegal surrogate" {
		t.Fatalf("error = %v, want Illegal surrogate", err)
	}
}
