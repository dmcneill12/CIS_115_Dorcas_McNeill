def word_frequency(sentence):
    
    word_count = {}
    
    words = sentence.split()
    
    
    for word in words:
        
        word = word.lower()
        
    
        if word in word_count:
            word_count[word] += 1
        else:
            # If the word is not in the dictionary, add it with a count of 1
            word_count[word] = 1
    
    # Return the dictionary containing the word counts
    return word_count

# Get input from the user
sentence = input("Enter a sentence: ")

# Call the word_frequency function and print the result
result = word_frequency(sentence)

# Print the word frequencies
print("Word frequencies:")
for word, count in result.items():
    print(f"'{word}': {count}")