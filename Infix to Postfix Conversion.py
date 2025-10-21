#Implementation of Infix to Postfix Conversion using Stack in Python
def infix_to_postfix(expression):
    """
    Convert an infix expression to postfix (RPN).
    Supports +, -, *, /, ^ and parentheses.
    """
    precedence = {'+': 1, '-': 1, '*': 2, '/': 2, '^': 3}
    stack = []   # operator stack
    output = []  # result list

    for char in expression:
        if char.isalnum():  # Operand (number/variable)
            output.append(char)
        elif char == '(':
            stack.append(char)
        elif char == ')':
            # Pop until '('
            while stack and stack[-1] != '(':
                output.append(stack.pop())
            stack.pop()  # remove '('
        else:
            # Operator
            while (stack and stack[-1] != '(' and
                   precedence.get(stack[-1], 0) >= precedence.get(char, 0)):
                output.append(stack.pop())
            stack.append(char)

    # Pop any remaining operators
    while stack:
        output.append(stack.pop())

    return ''.join(output)
# Example usage
print(infix_to_postfix("A+B*C"))       # ABC*+
print(infix_to_postfix("(A+B)*C"))     # AB+C*
print(infix_to_postfix("A+B*C-D/E"))   # ABC*+DE/-
print(infix_to_postfix("A^B^C"))       # ABC^^
