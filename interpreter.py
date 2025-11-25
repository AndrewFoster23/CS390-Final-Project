from ast_nodes import Number, Var, BinOp, Assign, Print, Program
from tokens import TokenType

class InterpreterError(Exception):
    pass

class Interpreter:
    def __init__(self):
        self.env = {}  #Symbol table (variables)

    def visit(self, node):
        method = 'visit_' + node.__class__.__name__
        visitor = getattr(self, method, None)
        if not visitor:
            raise InterpreterError(f'No visit_{node.__class__.__name__} method')
        return visitor(node)

    def visit_Program(self, program):
        results = []
        for stmt in program.statements:
            res = self.visit(stmt)
            results.append(res)
        return results

    def visit_Number(self, node):
        return node.value

    def visit_Var(self, node):
        if node.name not in self.env:
            raise InterpreterError(f"Undefined variable '{node.name}'")
        return self.env[node.name]

    def visit_BinOp(self, node):
        left = self.visit(node.left)
        right = self.visit(node.right)
        op = node.op
        #Convert to float when division or if any operand a float
        if op == TokenType.PLUS:
            return left + right
        elif op == TokenType.MINUS:
            return left - right
        elif op == TokenType.MUL:
            return left * right
        elif op == TokenType.DIV:
            if right == 0:
                raise InterpreterError('Division by zero')
            return left / right
        else:
            #Also accept string op if parser set op like '+' (but in our parser op is TokenType)
            if op == '+':
                return left + right
            if op == '-':
                return left - right
            if op == '*':
                return left * right
            if op == '/':
                if right == 0:
                    raise InterpreterError('Division by zero')
                return left / right
            raise InterpreterError(f'Unknown binary operator {op}')

    def visit_Assign(self, node):
        val = self.visit(node.expr)
        self.env[node.name] = val
        return None

    def visit_Print(self, node):
        val = self.visit(node.expr)
        #Print as integer if it is an int type, else float
        if isinstance(val, float):
            #Pretty-print floats: drop .0 for whole numbers
            if val.is_integer():
                print(int(val))
            else:
                print(val)
        else:
            print(val)
        return None
