from tokens import TokenType
from ast_nodes import Number, Var, BinOp, Assign, Print, Program

class ParserError(Exception):
    pass

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def current(self):
        return self.tokens[self.pos]

    def eat(self, typ=None):
        cur = self.current()
        if typ and cur.type != typ:
            raise ParserError(f'Expected {typ} but got {cur.type}')
        self.pos += 1
        return cur

    def parse(self):
        statements = []
        while self.current().type != TokenType.EOF:
            if self.current().type == TokenType.SEMI:
                self.eat(TokenType.SEMI)
                continue
            stmt = self.statement()
            statements.append(stmt)
            #Statements must be separated by semicolons; allow optional at EOF
            if self.current().type == TokenType.SEMI:
                self.eat(TokenType.SEMI)
            else:
                #Allow implicit end if EOF
                if self.current().type != TokenType.EOF:
                    raise ParserError(f"Missing semicolon at position {self.pos}, got {self.current()}")
        return Program(statements)

    def statement(self):
        cur = self.current()
        if cur.type == TokenType.LET:
            return self.let_statement()
        elif cur.type == TokenType.PRINT:
            return self.print_statement()
        else:
            #For now, only let and print are supported as standalone statements
            raise ParserError(f'Unknown statement starting with {cur}')

    def let_statement(self):
        self.eat(TokenType.LET)
        tok = self.eat(TokenType.ID)
        varname = tok.value
        self.eat(TokenType.ASSIGN)
        expr = self.expr()
        return Assign(varname, expr)

    def print_statement(self):
        self.eat(TokenType.PRINT)
        #Support two forms: print(expr) or print IDENT
        if self.current().type == TokenType.LPAREN:
            self.eat(TokenType.LPAREN)
            expr = self.expr()
            self.eat(TokenType.RPAREN)
        else:
            expr = self.expr()
        return Print(expr)

    #Expression parsing (with precedence)
    def expr(self):
        node = self.term()
        while self.current().type in (TokenType.PLUS, TokenType.MINUS):
            op = self.eat().type
            right = self.term()
            node = BinOp(node, op, right)
        return node

    def term(self):
        node = self.factor()
        while self.current().type in (TokenType.MUL, TokenType.DIV):
            op = self.eat().type
            right = self.factor()
            node = BinOp(node, op, right)
        return node

    def factor(self):
        cur = self.current()
        if cur.type == TokenType.NUMBER:
            self.eat(TokenType.NUMBER)
            return Number(cur.value)
        elif cur.type == TokenType.ID:
            self.eat(TokenType.ID)
            return Var(cur.value)
        elif cur.type == TokenType.LPAREN:
            self.eat(TokenType.LPAREN)
            node = self.expr()
            self.eat(TokenType.RPAREN)
            return node
        elif cur.type == TokenType.MINUS:
            #Unary minus
            self.eat(TokenType.MINUS)
            node = self.factor()
            return BinOp(Number(0), TokenType.MINUS, node)
        else:
            raise ParserError(f'Unexpected token in factor: {cur}')
