s = "sibtain are"
print(len(s))
print(s.endswith("in"))
print(s.startswith("sib"))
print(s.capitalize())
s = "Hello are"
print(s.lower())  # Output: hello
print(s.upper())  # Output: HELLO
s = "  hello  are   "
print(s.strip())   # Output: "hello"
print(s.lstrip())  # Output: "hello  "
print(s.rstrip())  # Output: "  hello"
s = "I like Python"
print(s.replace("Python", "Java"))  # Output: I like Java
s = "apple,banana,cherry"
print(s.split(","))  # Output: ['apple', 'banana', 'cherry']
words = ['one', 'two', 'three']
print(" ".join(words))  # Output: one two three

