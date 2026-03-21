word = input("Enter a word: ")

if word == word[::-1]:
    print("Palindrome")
else:
    print("Not palindrome")
    
    x = 5
y = 10
print(x < 10 and y > 5)   # True (both true)
print(x < 10 or y < 5)    # True (one true)
print(not(x < 10))         # False (negates True)