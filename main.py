import sys
from mylexer import Lexer, LexerError
from myparser import Parser, ParserError
from interpreter import Interpreter, InterpreterError

SAMPLE_CODE = """
let x = 10 + 5;
let y = x * 2;
print(x);
print(y);
let z = (x + y) / 3;
print(z);
"""

SAMPLE_CODE_2 = """
let a = 4;
let b = 6;
print(a);
print(b);
let c = a * b + 2;
print(c);
"""



def run(source):
    try:
        lexer = Lexer(source)
        tokens = lexer.tokenize()
        #Debug: print tokens
        #Print(tokens)
        parser = Parser(tokens)
        program = parser.parse()
        #Debug: print program AST
        #Print(program)
        interp = Interpreter()
        interp.visit(program)
    except (LexerError, ParserError, InterpreterError) as e:
        print("Error:", e)

if __name__ == '__main__':
    if len(sys.argv) > 1:
        #Read file
        with open(sys.argv[1], 'r') as f:
            run(f.read())
    else:
        print("Running sample program:")
        run(SAMPLE_CODE)
