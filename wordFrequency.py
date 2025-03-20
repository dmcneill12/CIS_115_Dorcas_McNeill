def word_frequency(sentence):
    
    frequency = {}
    
    words = sentence.split()
    
    for word in words:
        
        word = word.lower()
        
        if word in frequency:
            frequency[word] += 1
        else:
           
            frequency[word] = 1
    
    
    return frequency

sentence = input("Enter a sentence: ")

frequency = word_frequency(sentence)
print("Word frequency:", frequency)