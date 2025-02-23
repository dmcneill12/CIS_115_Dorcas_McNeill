
def ifPalindrome(word):
    if (word==word[::-1]):
        print(f' The String {word} is a palindrome.')
    else:
        print(f'The string{word} is NOT a palindrome.')

word = input("Enter a word of at least 5 letters: ")
ifPalindrome(word)