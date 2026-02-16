import re

# Q1
print(re.findall(r"\d*", "ab12cd3"))
# A) ['12', '3']
# B) ['', '', '12', '', '3', '']
# C) ['', '', '12', '', '', '3', '']   # Correct
# D) ['12', '', '3']


# Q2
print(re.findall(r"^ab", "ab\nabc\nab", re.M))
# A) ['ab']
# B) ['ab', 'ab', 'ab']   # Correct
# C) ['ab', 'abc', 'ab']
# D) []


# Q3
print(re.findall(r"[A-Z]+", "PyTHon IS Fun"))
# A) ['P', 'TH', 'IS', 'F']   # Correct
# B) ['TH', 'IS', 'F']
# C) ['P', 'TH', 'IS', 'F', 'F']
# D) ['P', 'T', 'H', 'I', 'S', 'F']


# Q4
print(re.findall(r"(ha){2,3}", "hahaha haha hahahaha"))
# A) ['hahaha', 'haha', 'hahaha']
# B) ['ha', 'ha', 'ha']   # Correct
# C) ['ha', 'ha']
# D) ['ha', 'ha', 'ha', 'ha']


# Q5
print(re.findall(r"\b\w{4}\b", "This test code runs well"))
# A) ['This', 'test', 'code', 'runs', 'well']   # Correct
# B) ['This', 'test', 'code', 'runs']
# C) ['This', 'code', 'runs']
# D) ['well']


# Q6
print(re.findall(r".+?", "abc"))
# A) ['abc']
# B) ['a', 'b', 'c']   # Correct
# C) ['a', 'bc']
# D) ['abc', '']


# Q7
print(re.findall(r"\w+\B", "cat scatter dog"))
# A) ['cat', 'scatter', 'dog']
# B) ['sca', 'scatte']
# C) ['ca', 'scatte', 'do']   # Correct
# D) ['scatte']


# Q8
print(re.findall(r"(ab|cd)+", "ab cd abab cdcd"))
# A) ['ab', 'cd', 'abab', 'cdcd']
# B) ['ab', 'cd', 'ab', 'cd']
# C) ['ab', 'cd', 'ab', 'ab', 'cd', 'cd']
# D) ['ab', 'cd', 'ab', 'cd']   # Correct


# Q9
print(re.findall(r"\Acat", "cat\ncat"))
# A) ['cat']   # Correct
# B) ['cat', 'cat']
# C) []
# D) Error


# Q10
print(re.findall(r"(?<!\d)\d{2}", "123 45 6 789"))
# A) ['12', '45', '78'] # correct
# B) ['23', '45', '89']
# C) ['45', '78']
# D) ['23', '45']
