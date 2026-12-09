
# LeetCode 150 - Evaluate Reverse Polish Notation

def evalRPN(tokens):

    stack = []

    for token in tokens:

        # If token is a number
        if token not in ["+", "-", "*", "/"]:
            stack.append(int(token))

        else:
            # Pop last two numbers
            b = stack.pop()
            a = stack.pop()

            # Perform operation
            if token == "+":
                stack.append(a + b)

            elif token == "-":
                stack.append(a - b)

            elif token == "*":
                stack.append(a * b)

            elif token == "/":
                # Truncate division towards zero
                stack.append(int(a / b))

    return stack[-1]


# Main function
tokens = ["2", "1", "+", "3", "*"]

result = evalRPN(tokens)

print("Result:", result)
