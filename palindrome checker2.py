# A function that checks if a given string is a palindrome.
def palindrome_checker():

    # while true the function prints a word is a palindrome if not it prompts the user to enter another word.
    while True:
        word = input("Enter a word: ").lower().strip()
        reversed_word = word[::-1]

        if reversed_word == word:
            print(f"'{word}' is a palindrome.")
            return word
        else:
            print(f"'{word}' is not a palindrome. Try again.")


print(palindrome_checker())
