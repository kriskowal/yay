package yay

import (
	"math/big"
	"os"
	"path/filepath"
	"reflect"
	"strings"
	"testing"
)

// The shared symbol fixtures are generated into fixtures_gen_test.go from
// test/go, then exercised here as a group so a new symbol fixture cannot be
// added without the Go port reading it.
func TestSymbolFixtures(t *testing.T) {
	dir := filepath.Join("..", "test", "yay")
	entries, err := os.ReadDir(dir)
	if err != nil {
		t.Fatal(err)
	}
	count := 0
	for _, entry := range entries {
		name := entry.Name()
		if !strings.HasPrefix(name, "symbol-") || !strings.HasSuffix(name, ".yay") {
			continue
		}
		count++
		base := strings.TrimSuffix(name, ".yay")
		want, ok := fixtures[base]
		if !ok {
			t.Fatalf("shared fixture %s has no generated Go value", name)
		}
		input, err := os.ReadFile(filepath.Join(dir, name))
		if err != nil {
			t.Fatal(err)
		}
		got, err := UnmarshalFile(input, name)
		if err != nil {
			t.Errorf("%s: %v", name, err)
		} else if !deepEqual(got, want) {
			t.Errorf("%s: got %#v, want %#v", name, got, want)
		}
	}
	if count == 0 {
		t.Fatal("no shared symbol fixtures")
	}
}

func TestSymbolMehCasesRefused(t *testing.T) {
	dir := filepath.Join("..", "test", "meh")
	entries, err := os.ReadDir(dir)
	if err != nil {
		t.Fatal(err)
	}
	count := 0
	for _, entry := range entries {
		name := entry.Name()
		if !strings.HasPrefix(name, "symbol-") || !strings.HasSuffix(name, ".meh") {
			continue
		}
		count++
		input, err := os.ReadFile(filepath.Join(dir, name))
		if err != nil {
			t.Fatal(err)
		}
		if got, err := UnmarshalFile(input, name); err == nil {
			t.Errorf("%s: expected YAY to refuse MEH spacing, got %#v", name, got)
		}
	}
	if count == 0 {
		t.Fatal("no shared MEH symbol fixtures")
	}
}

func TestSymbolEquality(t *testing.T) {
	got, err := Unmarshal([]byte("(list)\n"))
	if err != nil {
		t.Fatal(err)
	}
	want := Symbol{Name: "list"}
	if got != want || !reflect.DeepEqual(got, want) {
		t.Fatalf("got %#v, want %#v", got, want)
	}
	for _, other := range []any{
		Symbol{Name: "map"},
		"list",
		Tagged{Tag: "list", Payload: big.NewInt(1)},
	} {
		if got == other || reflect.DeepEqual(got, other) || deepEqual(got, other) {
			t.Errorf("%#v should not equal %#v", got, other)
		}
	}
	wellKnownLooking, err := Unmarshal([]byte("(@@iterator)\n"))
	if err != nil {
		t.Fatal(err)
	}
	if wellKnownLooking != (Symbol{Name: "@@iterator"}) {
		t.Errorf("got %#v, want an ordinary symbol named @@iterator", wellKnownLooking)
	}
}
