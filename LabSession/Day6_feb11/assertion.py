# Regex Lookaround & Boundary Assertions – All in One File
# Each section has 1-2 line comments for quick understanding

import re

# 1. ^ Start of String
# Matches pattern only if it appears at beginning of string
text1 = "Hello Python"
print(re.findall(r"^Hello", text1))

# 2. $ End of String
# Matches pattern only if it appears at end of string
text2 = "Learn Python"
print(re.findall(r"Python$", text2))

# 3. \b Word Boundary
# Matches whole word only, not inside another word
text3 = "cat scatter catalog"
print(re.findall(r"cat\b", text3))

# 4. \B Not Word Boundary
# Matches pattern only if it is inside a word
text4 = "Python"
print(re.findall(r"\Bthon", text4))

# 5. (?=...) Positive Lookahead
# Match only if pattern is followed by given pattern
text5 = "user1 admin2 test"
print(re.findall(r"\w+(?=\d)", text5))

# 6. (?!...) Negative Lookahead
# Match only if pattern is NOT followed by given pattern
text6 = "user1 admin test2"
print(re.findall(r"\w+(?!\d)", text6))

# 7. (?<=...) Positive Lookbehind
# Match only if pattern is preceded by given pattern
text7 = "Price ₹500"
print(re.findall(r"(?<=₹)\d+", text7))

# 8. (?<!...) Negative Lookbehind
# Match only if pattern is NOT preceded by given pattern
text8 = "₹500 $400 300"
print(re.findall(r"(?<!₹)\d+", text8))
