def is_palindrome(text: str) -> bool:
    cleaned = ""
    for char in text.lower():
        if char.isalnum():
            cleaned += char
    return cleaned == cleaned[::-1]

print(is_palindrome("топот"))
print(is_palindrome("python"))