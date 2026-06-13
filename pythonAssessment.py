import re
from collections import Counter


def clean_words(text):
    """Return a list of lowercase words without punctuation."""
    return re.findall(r"\b[a-zA-Z]+\b", text.lower())


def count_specific_word(text, search_word):
    """
    Count how many times a specific word appears in the text.

    Arguments:
        text: The text to search through.
        search_word: The word to search for.

    Returns:
        Integer count of the word.
    """
    words = clean_words(text)
    count = 0

    for word in words:
        if word == search_word.lower():
            count += 1

    return count


def identify_most_common_word(text):
    """
    Identify the most common word in the text.

    Arguments:
        text: The text to analyze.

    Returns:
        The most common word as a string.
    """
    words = clean_words(text)

    if len(words) == 0:
        return None

    word_counter = Counter(words)
    most_common = word_counter.most_common(1)

    return most_common[0][0]


def calculate_average_word_length(text):
    """
    Calculate the average length of words in the text.

    Arguments:
        text: The text to analyze.

    Returns:
        Average word length as a float.
    """
    words = clean_words(text)

    if len(words) == 0:
        return 0

    total_length = 0

    for word in words:
        total_length += len(word)

    average_length = total_length / len(words)

    return average_length


def count_paragraphs(text):
    """
    Count the number of paragraphs in the text.

    Arguments:
        text: The text to analyze.

    Returns:
        Number of paragraphs as an integer.
    """
    if text == "":
        return 1

    paragraphs = re.split(r"\n\s*\n", text.strip())

    if paragraphs == [""]:
        return 1

    return len(paragraphs)


def count_sentences(text):
    """
    Count the number of sentences in the text.

    Arguments:
        text: The text to analyze.

    Returns:
        Number of sentences as an integer.
    """
    if text == "":
        return 1

    sentences = re.findall(r"[^.!?]+[.!?]", text)

    if len(sentences) == 0:
        return 1

    return len(sentences)


def read_article_file(filename):
    """Read the contents of a text file."""
    with open(filename, "r", encoding="utf-8") as file:
        return file.read()


def main():
    article_text = read_article_file("news_article.txt")

    running = True

    while running:
        print("\nNews Article Text Analysis")
        print("1. Count a specific word")
        print("2. Identify the most common word")
        print("3. Calculate average word length")
        print("4. Count paragraphs")
        print("5. Count sentences")
        print("6. Run full analysis")
        print("7. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            search_word = input("Enter the word to count: ")
            result = count_specific_word(article_text, search_word)
            print(f"The word '{search_word}' appears {result} times.")

        elif choice == "2":
            result = identify_most_common_word(article_text)
            print(f"The most common word is: {result}")

        elif choice == "3":
            result = calculate_average_word_length(article_text)
            print(f"The average word length is: {result:.2f}")

        elif choice == "4":
            result = count_paragraphs(article_text)
            print(f"The number of paragraphs is: {result}")

        elif choice == "5":
            result = count_sentences(article_text)
            print(f"The number of sentences is: {result}")

        elif choice == "6":
            search_word = input("Enter the word to count: ")

            print("\nFull Text Analysis Results")
            print("--------------------------")
            print(f"Count of '{search_word}': {count_specific_word(article_text, search_word)}")
            print(f"Most common word: {identify_most_common_word(article_text)}")
            print(f"Average word length: {calculate_average_word_length(article_text):.2f}")
            print(f"Number of paragraphs: {count_paragraphs(article_text)}")
            print(f"Number of sentences: {count_sentences(article_text)}")

        elif choice == "7":
            print("Exiting program.")
            running = False

        else:
            print("Invalid option. Please choose a number from 1 to 7.")


if __name__ == "__main__":
    main()