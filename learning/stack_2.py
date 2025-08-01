class Stack:
    def __init__(self, data=None):
        if data is not None:
            self.stack = list(data)
        else:
            self.stack = []

    def push(self, x):
        self.stack.append(x)

    def pop(self):
        if self.is_empty():
            return "Stack is empty, cannot pop"
        return self.stack.pop()

    def peek(self):
        if self.is_empty():
            return "Stack is empty, cannot peek"
        return self.stack[-1]

    def is_empty(self):
        return len(self.stack) == 0

    def size(self):
        return len(self.stack)


expression = "{(a+b)*[(x+y)-z]}"
stack = Stack()
match = {")": "(", "}": "{", "]": "["}
for char in expression:
    if char in "({[":
        stack.push(char)
    elif char in "]})":
        if stack.is_empty() or stack.peek() != match[char]:
            print(f"‼️ Error: Mismatched or extra closing bracket → {char}")
            break
        stack.pop()
if stack.is_empty():
    print("🔥 Expression is valid")
else:
    print("‼️ Error: Unmatched opening brackets remaining")


pal_string = "abcca"
is_palindrome = True
stack2 = Stack(list(pal_string))

for char in pal_string:
    if stack2.peek() != char:
        print(
            f"String is not palindrome,mismatch happened on this pair: ({stack2.peek()},{char})"
        )
        is_palindrome = False
        break
    stack2.pop()

if is_palindrome:
    print(f"The string: {pal_string} is palindrome")
else:
    print(f"The string: {pal_string} is not palindrome")
