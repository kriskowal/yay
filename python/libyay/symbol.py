"""YAY symbols: names distinct from strings and tags."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Symbol:
    """A symbol, equal to and hashable like another symbol of the same name."""

    name: str

    def __post_init__(self):
        if not isinstance(self.name, str):
            raise TypeError("A symbol name must be a string")
        if any(0xD800 <= ord(ch) <= 0xDFFF for ch in self.name):
            raise ValueError("Illegal surrogate")
