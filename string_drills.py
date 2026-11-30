import string


def reverse_words(s):
    """Return the words in reverse order."""
    return " ".join(s.split()[::-1])


def is_palindrome(s):
    """Return True if s is a palindrome after normalization."""
    cleaned = "".join(ch.lower() for ch in s if ch.isalnum())
    return cleaned == cleaned[::-1]


def char_frequency(s):
    """Return character counts while ignoring spaces."""
    return {
        char: s.replace(" ", "").count(char)
        for char in dict.fromkeys(s.replace(" ", ""))
    }


def is_anagram(a, b):
    """Return True if two strings are anagrams ignoring case and spaces."""
    first = "".join(ch.lower() for ch in a if not ch.isspace())
    second = "".join(ch.lower() for ch in b if not ch.isspace())
    return sorted(first) == sorted(second)


def capitalise_names(s):
    """Return each name word with its first letter capitalised."""
    return " ".join(word.capitalize() for word in s.split(" "))


def truncate(s, n):
    """Return s unchanged if short enough, otherwise truncate and append ellipsis."""
    if len(s) <= n:
        return s
    if n <= 3:
        return "." * n
    return s[:n - 3] + "..."


def count_vowels(s):
    """Return the number of vowels in a string."""
    return sum(1 for ch in s.lower() if ch in "aeiou")


def longest_word(s):
    """Return the longest word in a sentence."""
    words = s.split()
    return max(words, key=len, default="")


if __name__ == "__main__":
    print("1. reverse_words:")
    print(reverse_words("the sky is blue"))

    print("\n2. is_palindrome:")
    print(is_palindrome("A man, a plan, a canal: Panama"))

    print("\n3. char_frequency:")
    print(char_frequency("hello world"))

    print("\n4. is_anagram:")
    print(is_anagram("Listen", "Silent"))

    print("\n5. capitalise_names:")
    print(repr(capitalise_names("john  smith")))

    print("\n6. truncate:")
    print(truncate("Python programming", 10))

    print("\n7. count_vowels:")
    print(count_vowels("Hello World"))

    print("\n8. longest_word:")
    print(longest_word("Python makes programming enjoyable"))
