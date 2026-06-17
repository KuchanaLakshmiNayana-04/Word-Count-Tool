import os
import string
from collections import Counter

def analyze_text_file():
    print("=========================================")
    print(" Advanced Word Count & Text Analyzer ")
    print("=========================================\n")
    file_name = input("Enter the file name or path to analyze: ").strip()

    try:
        with open(file_name, "r", encoding="utf-8") as file:
            lines = file.readlines()
    except FileNotFoundError:
        print(f" Error: The file '{file_name}' could not be found.")
        print("Please verify the filename spelling or ensure it is in this folder.")
        return
    except PermissionError:
        print(f" Error: Permission denied. Cannot read '{file_name}'.")
        return
    except Exception as e:
        print(f"\ An unexpected error occurred: {e}")
        return
    line_count = len(lines)
    full_text = "".join(lines)
    character_count = len(full_text)
    all_words = full_text.split()
    word_count = len(all_words)
    if word_count == 0:
        print("\n The selected file is completely empty. No analytics to show!")
        return
    cleaned_words = []
    for word in all_words:
        word = word.lower()
        word = word.strip(string.punctuation)
        if word:
            cleaned_words.append(word)
    word_frequencies = Counter(cleaned_words)
    most_common_words = word_frequencies.most_common(5)
    print("\n=========================================")
    print(f" TEXT METRICS ANALYSIS FOR: {file_name}")
    print("=========================================")
    print(f" 🔹 Total Lines      : {line_count:,}")
    print(f" 🔹 Total Words      : {word_count:,}")
    print(f" 🔹 Total Characters : {character_count:,}")
    print("-----------------------------------------")
    print(" TOP 5 MOST COMMON WORDS:")
    print("-----------------------------------------")
    
    for rank, (word, frequency) in enumerate(most_common_words, start=1):
        print(f"   {rank}. '{word}' -> seen {frequency} times")
        
    print("=========================================")


if __name__ == "__main__":
    analyze_text_file()
