"""
YAY - Yet Another YAML

A Python parser and serializer for the YAY data format.
"""

from .parser import load, loads
from .dumper import dump, dumps
from .errors import YayError, YaySyntaxError
from .reference import Reference
from .symbol import Symbol
from .tagged import Tagged
from .undefined import UNDEFINED, Undefined

__all__ = [
    "load",
    "loads",
    "dump",
    "dumps",
    "Reference",
    "Symbol",
    "Tagged",
    "UNDEFINED",
    "Undefined",
    "YayError",
    "YaySyntaxError",
]
__version__ = "2.0.0"
