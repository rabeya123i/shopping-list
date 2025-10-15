# Program to split a string into words

# take input from user
text = input("Enter a sentence: ")

# split the sentence into words
words = text.split()

# display the result
print("List of words:", words)

# optionally, display each word separately
for word in words:
    print(word)
