import re

# IGNORECASE (re.I) makes matching case-insensitive
s = "Python python PYTHON\nHello World\n123\nabc"
res1 = re.findall(r"python", s, re.I)
print("IGNORECASE:", res1)

# MULTILINE (re.M) makes ^ and $ work for each line
res2 = re.findall(r"^Hello", s, re.M)
print("MULTILINE:", res2)

# DOTALL (re.S) makes dot (.) match newline also
res3 = re.findall(r"P.*N", s, re.S)
print("DOTALL:", res3)

# VERBOSE (re.X) allows spaces and comments inside regex
pattern_verbose = re.compile(r"""\d+""", re.X)
res4 = pattern_verbose.findall(s)
print("VERBOSE:", res4)

# ASCII (re.A) makes \w, \d etc match only ASCII
res5 = re.findall(r"\w+", s, re.A)
print("ASCII:", res5)

# DEBUG (re.DEBUG) prints regex compilation debug info
pattern_debug = re.compile(r"\d+", re.DEBUG)
res6 = pattern_debug.findall(s)
print("DEBUG RESULT:", res6)

# Multiple flags can be used together
res7 = re.findall(r"python", s, re.I | re.M)
print("MULTIPLE FLAGS:", res7)


