word = input("Enter any word:").lower()
word = word.replace(" ", "")
if word == word[::-1]:
    print(f"{word}, is a palindrome.")
else:
    print(f"{word}, not a palindrome.")