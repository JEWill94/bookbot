from stats import num_of_words, get_character_count, sort_on, build_sorted_char_list
import sys

if len(sys.argv) != 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)

path = sys.argv[1]

def get_book_text(path):
    with open(path) as f:
        return f.read()

def main():
    book = get_book_text(path)
    num_words = num_of_words(book)
    counts = get_character_count(book)
    items = build_sorted_char_list(counts)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {path}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for item in items:
      ch = item["char"]
      if ch.isalpha():
        print(f"{ch}: {item['num']}")


main()

