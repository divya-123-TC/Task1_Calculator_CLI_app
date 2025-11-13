#!/usr/bin/env python3
"""
calculator.py
A small command-line calculator supporting basic arithmetic operations.
Safe evaluation using Python's ast module (no raw eval).
Features:
 - +, -, *, /, // (floor), %, ** (power)
 - unary + and - (e.g. -3, +5)
 - parentheses
 - interactive REPL with history and commands: help, history, clear, exit, quit
 - also supports one-shot evaluation via command-line argument:
     python calculator.py "2 + 3*4"
"""

import ast
import operator
import sys
from pathlib import Path

# Allowed binary operators mapping AST node -> function
_BIN_OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
}

# Allowed unary operators mapping AST node -> function
_UNARY_OPS = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}

class SafeEval(ast.NodeVisitor):
    """Evaluate arithmetic AST nodes safely."""
    def visit(self, node):
        # Only allow nodes we explicitly implement; otherwise raise
        if isinstance(node, (ast.Expression, ast.BinOp, ast.UnaryOp,
                             ast.Num, ast.Constant, ast.UnaryOp, ast.Expr,
                             ast.Call, ast.Name)):
            return super().visit(node)
        raise ValueError(f"Unsupported expression: {type(node)._name_}")

    def visit_Expression(self, node: ast.Expression):
        return self.visit(node.body)

    def visit_Expr(self, node: ast.Expr):
        return self.visit(node.value)

    def visit_BinOp(self, node: ast.BinOp):
        left = self.visit(node.left)
        right = self.visit(node.right)
        op_type = type(node.op)
        if op_type in _BIN_OPS:
            try:
                return _BIN_OPS[op_type](left, right)
            except ZeroDivisionError:
                raise ZeroDivisionError("division by zero")
        raise ValueError(f"Unsupported binary operator: {op_type._name_}")

    def visit_UnaryOp(self, node: ast.UnaryOp):
        operand = self.visit(node.operand)
        op_type = type(node.op)
        if op_type in _UNARY_OPS:
            return _UNARY_OPS[op_type](operand)
        raise ValueError(f"Unsupported unary operator: {op_type._name_}")

    def visit_Constant(self, node: ast.Constant):
        if isinstance(node.value, (int, float)):
            return node.value
        raise ValueError("Only int and float constants are allowed")

    # For Python versions using ast.Num
    def visit_Num(self, node: ast.Num):
        return node.n

    # Block names and calls (like functions) for safety: explicitly disallow
    def visit_Name(self, node: ast.Name):
        raise ValueError("Names are not allowed in expressions")

    def generic_visit(self, node):
        raise ValueError(f"Unsupported expression element: {type(node)._name_}")

def evaluate_expression(expr: str):
    """Parse and safely evaluate an arithmetic expression string."""
    try:
        parsed = ast.parse(expr, mode='eval')
        evaluator = SafeEval()
        result = evaluator.visit(parsed)
        return result
    except SyntaxError:
        raise ValueError("Invalid syntax")
    # other exceptions (ZeroDivisionError, ValueError) pass through to caller

def repl():
    """Interactive read-eval-print loop."""
    print("Calculator CLI — type 'help' for commands. Ctrl-D or 'exit' to quit.")
    history = []
    while True:
        try:
            s = input("calc> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye.")
            return
        if not s:
            continue

        if s.lower() in ('exit', 'quit'):
            print("Goodbye.")
            return
        if s.lower() == 'help':
            print("Commands:")
            print("  help       Show this message")
            print("  history    Show previous expressions")
            print("  clear      Clear history")
            print("  exit/quit  Exit the calculator")
            print("You can type arithmetic expressions using + - * / // % ** and parentheses.")
            continue
        if s.lower() == 'history':
            if not history:
                print("(no history)")
            else:
                for i, (expr, res) in enumerate(history, start=1):
                    print(f"{i}: {expr} = {res}")
            continue
        if s.lower() == 'clear':
            history.clear()
            print("History cleared.")
            continue

        # Try to evaluate expression
        try:
            res = evaluate_expression(s)
            # Normalize integers: show as int if mathematically integer
            if isinstance(res, float) and res.is_integer():
                res = int(res)
            print(res)
            history.append((s, res))
        except Exception as e:
            print(f"Error: {e}")

def main(argv):
    if len(argv) > 1:
        # Evaluate the rest joined as a single expression
        expr = " ".join(argv[1:])
        try:
            res = evaluate_expression(expr)
            if isinstance(res, float) and res.is_integer():
                res = int(res)
            print(res)
        except Exception as e:
            print(f"Error: {e}")
    else:
        repl()

if __name__ == "__main__":
    main(sys.argv)