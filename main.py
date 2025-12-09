import sys

def get_book_text(filepath: str) -> str:
    with open(filepath) as f:
        file_contents = f.read()

    return file_contents

def main():
    from stats import get_num_words, count_characters, sorted_dict
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    book_content = get_book_text(sys.argv[1])
    #print(book_content)
    num_words = get_num_words(book_content)
    char_count = count_characters(book_content)
    sort_dict_count = sorted_dict(char_count)

    print("============ BOOKBOT ============")
    print("Analyzing book found at books/frankenstein.txt...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for i in sort_dict_count:
        print(f"{i['char']}: {i['num']}")
    print("============= END ===============")
    #print(sort_dict_count)

main()