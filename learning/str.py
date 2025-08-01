str = "aaaaabbaabbhihaaahi"
print("Original string:", str)
print(len(str))

# 1. Reverse a string without using slicing
reversed_chars = []
for i in range(len(str) - 1, -1, -1):
    reversed_chars.append(str[i])

reversed_string = "".join(reversed_chars)
print("Reversed string:\n", reversed_string)


# 1. Counting how many times each character appears in string.
str2 = "aabbbccccddddeeee"
char_count = {}

for char in str2:
    if char in char_count:
        char_count[char] += 1
    else:
        char_count[char] = 1

for key, value in char_count.items():
    print(f"{key}--> {value}")


# Converting to title case wihout using tite()
str1 = " hello world i am atomic"

chs = list(str1)

if chs[0].isalpha():
    chs[0] = chs[0].upper()

for i in range(1, len(chs)):
    if chs[i - 1] == " " and chs[i].isalpha():
        chs[i] = chs[i].upper()

title_case = "".join(chs)
print(title_case)

# Checking if the string is palindrome

is_pal = "abccba"
is_pal_list = list(is_pal)
rev_pal_list = []
for i in range(len(is_pal_list) - 1, -1, -1):
    rev_pal_list.append(is_pal_list[i])

rev_pal = "".join(rev_pal_list)
(
    print(f"The string : {is_pal} is palindrome")
    if is_pal == rev_pal
    else print(f"The string : {is_pal} is not palindrome")
)
