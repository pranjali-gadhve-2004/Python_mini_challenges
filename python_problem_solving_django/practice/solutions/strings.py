def reverse_string(text):
    """Return the text in reverse order."""
    return text[::-1]


def count_vowels(text):
    """Count vowels without counting other characters."""
    vowels = "aeiou"
    count = 0
    for character in text.lower():
        if character in vowels:
            count += 1
    return count


def is_palindrome(text):
    """Check palindrome while ignoring spaces, punctuation and case."""
    cleaned_text = ""
    for character in text.lower():
        if character.isalnum():
            cleaned_text += character
    return cleaned_text == cleaned_text[::-1]


def sentence_case(text):
    """Capitalize the first character and make the remaining text lowercase."""
    return text.strip().capitalize()


def word_frequency(text):
    """Return each word and its frequency."""
    frequency = {}
    for word in text.lower().split():
        cleaned_word = word.strip(".,!?;:")
        if cleaned_word:
            frequency[cleaned_word] = frequency.get(cleaned_word, 0) + 1
    return frequency
