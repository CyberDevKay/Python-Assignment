# 1. .upper()
text = "hello world"
print(text.upper())  
# Output: HELLO WORLD

# 2. .title()
text = "hello world"
print(text.title())  
# Output: Hello World

# 3. .swapcase()
text = "Hello World"
print(text.swapcase())  
# Output: hELLO wORLD

# 4. .replace()
text = "I like apples"
print(text.replace("apples", "oranges"))  
# Output: I like oranges

# 5. .split()
text = "Python is fun"
print(text.split())  
# Output: ['Python', 'is', 'fun']

# 6. .join()
words = ["Python", "is", "fun"]
print(" ".join(words))  
# Output: Python is fun

# 7. .find()
text = "Hello World"
print(text.find("World"))  
# Output: 6

# 8. .index()
text = "Hello World"
print(text.index("World"))  
# Output: 6

# 9. .count()
text = "banana"
print(text.count("a"))  
# Output: 3

# 10. .startswith()
text = "Hello World"
print(text.startswith("Hello"))  
# Output: True

# 11. .endswith()
text = "Hello World"
print(text.endswith("World"))  
# Output: True

# 12. .isdigit()
text = "12345"
print(text.isdigit())  
# Output: True

# 13. .isalpha()
text = "Hello"
print(text.isalpha())  
# Output: True

# 14. .isalnum()
text = "Hello123"
print(text.isalnum())  
# Output: True

# 15. .isspace()
text = "   "
print(text.isspace())  
# Output: True

# 16. .islower()
text = "hello"
print(text.islower())  
# Output: True

# 17. .isupper()
text = "HELLO"
print(text.isupper())  
# Output: True

# 18. .lstrip()
text = "   Hello"
print(text.lstrip())  
# Output: "Hello"

# 19. .rstrip()
text = "Hello   "
print(text.rstrip())  
# Output: "Hello"

# 20. .zfill()
text = "42"
print(text.zfill())  
# Output: 00042