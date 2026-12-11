# text
sentence = "I completely agree with you"

# counts the number of letters in each word
result = list(map(lambda word: len(word), sentence.split()))

# prints the result
print("Text:", sentence)
print("No. of letters in words:", result)