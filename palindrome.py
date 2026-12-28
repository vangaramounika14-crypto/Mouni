#palindrome.py
word = input("Enter a word: ")

if word == word[::-1]:
    print("It is a Palindrome")
else:
    print("It is not a Palindrome")
