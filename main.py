import sys
from stats import get_num_words, get_num_repeated_char, get_sorted_repeats

def get_book_text(path):
    with open(path) as f:
        return f.read()

# "books/frankenstein.txt"

def main():
    if not len(sys.argv) == 2:
        print("Usage: python3 main.py <path_to_book>")
        exit(1)
    

    book_path = sys.argv[1]
    text = get_book_text(book_path)
    num_words = get_num_words(text)
    num_chars = get_num_repeated_char(text)
    sorted_char = get_sorted_repeats(num_chars)

    print("============ BOOKBOT ============")
    print("Analyzing book found at books/frankenstein.txt...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for item in sorted_char:
        char = item['char']
        num = item['num']
        if char.isalpha():
            print(f"{char}: {num}")
    print("============= END ===============")

main()