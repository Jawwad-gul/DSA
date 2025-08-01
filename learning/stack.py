stack = []

# Add three numbers
stack.append(1)
stack.append(2)
stack.append(3)
print(stack)

# Remove the top one
stack.pop()
print(f"Stack after pop: {stack}")

# Paranthesis shi


def is_balanced(expression):
    stack = []
    match = {")": "(", "}": "{", "]": "["}

    for char in expression:
        if char in "({[":
            stack.append(char)
        elif char in "})]":
            if not stack or stack[-1] != match[char]:
                return False

            stack.pop()
    return len(stack) == 0


expression = "{(a+b)*[(x+y)-z]}"
if is_balanced(expression):
    print(f"🔥 The brackets syntax for the expression: {expression} is correct")
else:
    print(f"‼️  The brackets syntax for the expression: {expression} is wrong")
