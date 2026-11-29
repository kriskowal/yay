"""Reads every case in test/yay and test/nay with the Python port and prints
one JSON line per case: the value it reads, in the canonical form every
observe driver shares, or the whole message of its error.

Usage: python3 observe.py <repo>
"""

import json
import math
import os
import struct
import sys

root = os.path.abspath(sys.argv[1])
sys.path.insert(0, os.path.join(root, "python"))
import libyay  # noqa: E402


def h(s):
    return s.encode("utf-8", "surrogatepass").hex()


def canon(v):
    if v is libyay.UNDEFINED:
        return ["undefined"]
    if v is None:
        return ["null"]
    if isinstance(v, bool):
        return ["bool", v]
    if isinstance(v, int):
        return ["int", str(v)]
    if isinstance(v, float):
        if math.isnan(v):
            return ["float", "nan"]
        return ["float", struct.pack(">d", v).hex()]
    if isinstance(v, str):
        return ["str", h(v)]
    if isinstance(v, (bytes, bytearray)):
        return ["bytes", bytes(v).hex()]
    if isinstance(v, list):
        return ["array", [canon(x) for x in v]]
    if isinstance(v, dict):
        return ["object", [[h(k), canon(x)] for k, x in v.items()]]
    if isinstance(v, libyay.Tagged):
        return ["tag", h(v.tag), canon(v.payload)]
    if isinstance(v, libyay.Reference):
        return ["ref", h(v.uri)]
    if isinstance(v, libyay.Symbol):
        return ["symbol", h(v.name)]
    return ["unknown", repr(v)]


for kind in ("yay", "nay"):
    directory = os.path.join(root, "test", kind)
    for name in sorted(n for n in os.listdir(directory) if n.endswith("." + kind)):
        with open(os.path.join(directory, name), "rb") as f:
            raw = f.read()
        # As test_yay.py reads them: UTF-8, or Latin-1 for a .nay that is not.
        try:
            source = raw.decode("utf-8")
        except UnicodeDecodeError:
            source = raw.decode("latin-1")
        line = {"case": kind + "/" + name[:-4]}
        try:
            line["value"] = canon(libyay.loads(source))
        except libyay.YayError as e:
            line["error"] = str(e).strip()
        except Exception as e:  # a crash, not a refusal
            line["crash"] = type(e).__name__ + ": " + str(e)
        print(json.dumps(line))
