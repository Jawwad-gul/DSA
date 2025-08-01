arr = [1, 2, 3, 4, 5]
print("Original array:\n", arr)

# 1. Adding a number at the ned
arr.append(6)
print("Added(6) at te end:\n", arr)

# 2 Inserting a number at the index two
arr.insert(2, 4)
print("Added (4) at the index 2\n", arr)

# 3. Removing third element
arr.pop(2)
print("Removed third element, located at index 2\n", arr)


# 4. Reversing the list
reversed_arr = []
for i in range(len(arr)):
    reversed_arr.append(arr.pop())
print("Reversed array:\n", reversed_arr)

again = reversed_arr[::-1]
print(again)
