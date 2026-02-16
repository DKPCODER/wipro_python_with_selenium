# \d	One digit
# \d+	One or more digits
# ^\d+$	Only digits (full string)
print("Given string → return all numbers.")
s="abc12cd13de34"
import re
print(re.findall(r"\d+",s))

# ✅ Q2. Check Only Digits
# Return True if string contains only digits.
l=0
s="12345abs"
res=re.findall(r"\d",s)
if len(s)==len(res):
    print("True")
else:
    print("False")

print(len(res))

import re

s="12345"

if re.match(r"^\d+$", s):
    print("True")
else:
    print("False")


# \w → Word Character

# \w matches word characters:
# a-z
# A-Z
# 0-9
# _ (underscore)
print("Method used")
# \w	Single word character
# \w+	One or more word characters
# ^\w+$	Only word characters allowed

# Q1->
st="Hello_123world test99"
print(re.findall(r"\w+",st))

# any single character
# start with b and any character after b (b.)
text = "cat bat rat bet bit bot but"

result = re.findall("b.", text)

print(result)

# start with b and match full word ending with at (not only one character)
text = "cat bat rat bet bit bot but"

result = re.findall("b\\w*", text)

print(result)

# start with b and any characters after it (no word boundary)
text = "cat bat rat bet bit bot but b123 b_at"

result = re.findall("b.*", text)

print(result)
# using \B (not a word boundary)
text = "cat bcat catrat bet bit bot but abcb bb"

# result = re.findall(r"\Bcat\w*", text)
result = re.findall(r"ing\B", "sing ing inga bring")


print(result)
# text = "cat bcat catrat bet bit bot but abcb bb cat123 scat"
#
# result = re.findall(r"\w*cat\w*", text)
#
# print(result)
# text = "cat bcat rat bet bit bot but abcb bb cat123 scat"
#
# result = re.findall(r"\b\w*cat\w*\b", text)
#
# print(result)
# Meta-characters have special meaning in regex.
#
# Meta-character  Meaning
# .   Any character
# ^   Start of string
# $   End of string
# *   0 or more
# +   1 or more
# ?   0 or 1
# {n} Exactly n times
# {n,}    n or more
# {n,m}   Between n and m
# []  Character set
# ()  Grouping
# '''
#

import re

text = "abc 123 aaa bbb cat scatter sing singer bringing start end"

# .  -> any single character
print(re.findall(r"c.t", text))  # matches cat

# ^  -> start of string
print(re.findall(r"^abc", text))  # matches abc only if at start

# $  -> end of string
print(re.findall(r"end$", text))  # matches end only if at end

# *  -> 0 or more of previous character
print(re.findall(r"a*", text))  # matches '', a, aa, aaa etc

# +  -> 1 or more of previous character
print(re.findall(r"a+", text))  # matches a, aa, aaa but not empty

# ?  -> 0 or 1 of previous character
print(re.findall(r"ab?c", text))  # matches ac or abc

# {n} -> exactly n times
print(re.findall(r"a{3}", text))  # matches aaa

# {n,} -> n or more times
print(re.findall(r"a{2,}", text))  # matches aa, aaa etc

# {n,m} -> between n and m times
print(re.findall(r"a{2,3}", text))  # matches aa or aaa

# [] -> character set
print(re.findall(r"[cs]at", text))  # matches cat or sat (if present)

# () -> grouping
print(re.findall(r"(cat)+", text))  # matches cat, catcat etc
