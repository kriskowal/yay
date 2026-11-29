"""YAY undefined: absence distinct from null."""


class Undefined:
    """The type of the singleton :data:`UNDEFINED` value."""

    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __repr__(self) -> str:
        return "UNDEFINED"


UNDEFINED = Undefined()
