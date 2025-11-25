from enum import Enum, auto

class TokenType(Enum):
    #Single Character
    PLUS = auto()
    MINUS = auto()
    MUL = auto()
    DIV = auto()
    LPAREN = auto()
    RPAREN = auto()
    SEMI = auto()
    ASSIGN = auto()   
    #Literals and Identifiers
    NUMBER = auto()
    ID = auto()
    #Keywords
    LET = auto()
    PRINT = auto()
    EOF = auto()

class Token:
    def __init__(self, typ, value=None):
        self.type = typ
        self.value = value

    def __repr__(self):
        if self.value is None:
            return f"Token({self.type})"
        return f"Token({self.type}, {self.value!r})"
