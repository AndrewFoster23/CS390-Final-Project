import re
from tokens import Token, TokenType

KEYWORDS = {
    'let': TokenType.LET,
    'print': TokenType.PRINT,
}

TOKEN_SPEC = [
    ('NUMBER',   r'\d+(\.\d+)?'),
    ('ID',       r'[A-Za-z_][A-Za-z0-9_]*'),
    ('PLUS',     r'\+'),
    ('MINUS',    r'-'),
    ('MUL',      r'\*'),
    ('DIV',      r'/'),
    ('LPAREN',   r'\('),
    ('RPAREN',   r'\)'),
    ('SEMI',     r';'),
    ('ASSIGN',   r'='),
    ('SKIP',     r'[ \t\n\r]+'),
    ('MISMATCH', r'.'),
]

MASTER_RE = re.compile('|'.join(f'(?P<{name}>{pattern})' for name, pattern in TOKEN_SPEC))

class LexerError(Exception):
    pass

class Lexer:
    def __init__(self, text):
        self.text = text

    def tokenize(self):
        tokens = []
        for mo in MASTER_RE.finditer(self.text):
            kind = mo.lastgroup
            val = mo.group()
            if kind == 'NUMBER':
                #Store numbers as float if contain dot else int for nicer printing
                tokval = float(val) if '.' in val else int(val)
                tokens.append(Token(TokenType.NUMBER, tokval))
            elif kind == 'ID':
                kw = KEYWORDS.get(val)
                if kw:
                    tokens.append(Token(kw))
                else:
                    tokens.append(Token(TokenType.ID, val))
            elif kind == 'PLUS':
                tokens.append(Token(TokenType.PLUS))
            elif kind == 'MINUS':
                tokens.append(Token(TokenType.MINUS))
            elif kind == 'MUL':
                tokens.append(Token(TokenType.MUL))
            elif kind == 'DIV':
                tokens.append(Token(TokenType.DIV))
            elif kind == 'LPAREN':
                tokens.append(Token(TokenType.LPAREN))
            elif kind == 'RPAREN':
                tokens.append(Token(TokenType.RPAREN))
            elif kind == 'SEMI':
                tokens.append(Token(TokenType.SEMI))
            elif kind == 'ASSIGN':
                tokens.append(Token(TokenType.ASSIGN))
            elif kind == 'SKIP':
                continue
            elif kind == 'MISMATCH':
                raise LexerError(f'Unexpected character: {val!r}')
        tokens.append(Token(TokenType.EOF))
        return tokens
