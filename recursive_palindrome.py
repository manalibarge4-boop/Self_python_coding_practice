def is_palindrome(text):
    text = text.lower().replace(" ", "")

    if len(text) <= 1:
        return True

    if text[0] != text[-1]:
        return False

    return is_palindrome(text[1:-1])


word = input("Enter a word or phrase: ")

if is_palindrome(word):
    print("It's a palindrome!")
else:
    print("It's not a palindrome.")