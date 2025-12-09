from enum import Enum, auto


class StatusEnum(Enum):
    SUCCESS = auto()
    FAILED = auto()
    NOT_FOUND = auto()
    WRONG_INPUT_DATA = auto()
