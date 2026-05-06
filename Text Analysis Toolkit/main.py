"""
Text Analysis Toolkit
Author: Ali Al-Khazraji
"""

from analyzer import *
from formatter import *

def main():
    while True:
        print("\n=== Text Analysis Toolkit ===")
        print("1. Analyze text")
        print("2. Format text")
        print("0. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            text = input("Enter text: ")

            print("\n--- Analysis ---")
            print("Characters:", count_characters(text))
            print("Words:", count_words(text))
            print("Vowels:", count_vowels(text))
            print("Longest word:", find_longest_word(text))
            print("Palindrome:", is_palindrome(text))

        elif choice == "2":
            text = input("Enter text: ")

            print("\n--- Formatting ---")
            print("Uppercase:", to_uppercase(text))
            print("Lowercase:", to_lowercase(text))
            print("Reversed:", reverse_text(text))
            print("No spaces:", remove_spaces(text))

        elif choice == "0":
            print("Exiting...")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()