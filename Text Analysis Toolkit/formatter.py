"""
Text formatting utilities
"""

def to_uppercase(text):
    return text.upper()


def to_lowercase(text):
    return text.lower()


def reverse_text(text):
    return text[::-1]


def remove_spaces(text):
    result = ""
    for char in text:
        if char != " ":
            result += char
    return result