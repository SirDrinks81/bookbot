
from stats import get_num_words, get_chars_dict, get_chars_sort


def main():
    book_path = "books/frankenstein.txt"
    text = get_book_text(book_path)
    num_words = get_num_words(text)
    chars_dict = get_chars_dict(text)
    chars_sort = get_chars_sort(chars_dict)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"{num_words} words found in the document")
    print("--------- Character Count -------")
    for key in chars_sort:
        print(f"{key}: {chars_sort[key]}")
    


def get_book_text(path):
    with open(path) as f:
        return f.read()


main()

