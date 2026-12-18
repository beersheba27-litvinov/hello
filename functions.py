import re

OPERAND = r"-?(?:\d+(?:\.\d+)?|[a-zA-Z_]\w*)"
OPERATOR = r"(?:\*\*|//|\+|-|\*|/|%)"
FRAMED_OPERAND = rf"[(\s]*{OPERAND}[)\s]*"

OPERAND_PATTERN = re.compile(rf"(?<!\w){OPERAND}")
EXPRESSION_PATTERN = re.compile(rf"{FRAMED_OPERAND}(?:{OPERATOR}{FRAMED_OPERAND})*")


def _is_balanced(expr: str) -> bool:
    counter = 0
    i = 0
    while counter >= 0 and i < len(expr):
        if expr[i] == "(":
            counter += 1
        elif expr[i] == ")":
            counter -= 1
        i += 1
    return counter == 0


def validate_expr(expr: str) -> tuple[str, list[str], list[str]] | None:
    """
    'expr' - string with arithmetic Python expression (no function calls inside an expression)
    may contain - operands, operators, parrentheses, spaces
    operands - either number ( like 10, -20, 10.2, -25.4, etc.)
      or Python name (like count, flag, mode123, etc. )
    returns - if expression is a valid one, tuple with following:
    - an initial expression but with neither spaces nor parrenthesses
    - list of operands in the expression order (before getting operands spaces and parrentheses should be removed)
    - list of operators in the expression order (the first and the las elements are empty strings)
    Validation should be performed in two steps:
    1. By iterating all characters of an input string there should be validated
    balancing of the parrentheses, each opened parrenthesis '(' should have the closed on ')'
    2. Validating expression against regex taking into consideration the following
     - only allowed operands (number  or Python name)
     - only allowed operators (+,-,*,/, //, **, %)
     - open parrenthesses may reside only before operand
     - close parrenthesses may reside only after operand
     - sign '-' should be linked part of operand with no a space
     - an operator may reside only between two operands
    """
    result = None
    if _is_balanced(expr) and EXPRESSION_PATTERN.fullmatch(expr):
        clean = re.sub(r"[\s()]", "", expr)
        operands = OPERAND_PATTERN.findall(clean)
        operators = OPERAND_PATTERN.split(clean)
        result = (clean, operands, operators)
    return result
