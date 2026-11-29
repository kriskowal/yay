// Command observe reads every case in test/yay and test/nay with the Go port
// and prints one JSON line per case: the value it reads, in the canonical
// form every observe driver shares, or the whole message of its error.
//
// Usage: go run . <repo>
package main

import (
	"encoding/hex"
	"encoding/json"
	"fmt"
	"math"
	"math/big"
	"os"
	"path/filepath"
	"sort"
	"strings"

	yay "kriskowal.com/go/yay"
)

func h(s string) string { return hex.EncodeToString([]byte(s)) }

func canon(v any) any {
	switch x := v.(type) {
	case yay.Undefined:
		return []any{"undefined"}
	case nil:
		return []any{"null"}
	case bool:
		return []any{"bool", x}
	case *big.Int:
		return []any{"int", x.String()}
	case float64:
		if math.IsNaN(x) {
			return []any{"float", "nan"}
		}
		return []any{"float", fmt.Sprintf("%016x", math.Float64bits(x))}
	case string:
		return []any{"str", h(x)}
	case []byte:
		return []any{"bytes", hex.EncodeToString(x)}
	case []any:
		items := []any{}
		for _, item := range x {
			items = append(items, canon(item))
		}
		return []any{"array", items}
	case map[string]any:
		pairs := []any{}
		for k, item := range x {
			pairs = append(pairs, []any{h(k), canon(item)})
		}
		return []any{"object", pairs}
	case yay.Tagged:
		return []any{"tag", h(x.Tag), canon(x.Payload)}
	case yay.Reference:
		return []any{"ref", h(x.URI())}
	case yay.Symbol:
		return []any{"symbol", h(x.Name)}
	}
	return []any{"unknown", fmt.Sprintf("%T %v", v, v)}
}

func main() {
	root := os.Args[1]
	out := json.NewEncoder(os.Stdout)
	out.SetEscapeHTML(false)
	for _, kind := range []string{"yay", "nay"} {
		dir := filepath.Join(root, "test", kind)
		entries, err := os.ReadDir(dir)
		if err != nil {
			panic(err)
		}
		names := []string{}
		for _, e := range entries {
			if strings.HasSuffix(e.Name(), "."+kind) {
				names = append(names, e.Name())
			}
		}
		sort.Strings(names)
		for _, name := range names {
			data, err := os.ReadFile(filepath.Join(dir, name))
			if err != nil {
				panic(err)
			}
			line := map[string]any{"case": kind + "/" + strings.TrimSuffix(name, "."+kind)}
			func() {
				defer func() {
					if r := recover(); r != nil {
						line["crash"] = fmt.Sprint(r)
					}
				}()
				// As yay_test.go reads them: the file name given.
				value, err := yay.UnmarshalFile(data, name)
				if err != nil {
					line["error"] = strings.TrimSpace(err.Error())
				} else {
					line["value"] = canon(value)
				}
			}()
			if err := out.Encode(line); err != nil {
				panic(err)
			}
		}
	}
}
