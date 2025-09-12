from stats import character_count_list, count_words
from stats import character_count
import sys


def get_book_text(path_to_file):
    with open(path_to_file,"r") as f:
        file_contents = f.read()# do something with f (the file) here
    return file_contents


def main():
    if len(sys.argv)<2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)



    file_location  = sys.argv[1]
    text = get_book_text(file_location)
    num_words =count_words(text)
    num_characters=character_count(text)
    num_character_count = character_count_list(text)
    print_report(file_location,num_words,num_character_count)
  



def print_report(file_location,num_words,num_character_count):
    print(f"============ BOOKBOT ============")
    print(f"Analyzing book found at {file_location}...")
    print(f"----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print(f"--------- Character Count -------")
    for char_count in num_character_count:
        if char_count["char"].isalpha():
            print(f"{char_count["char"]}: {char_count["num"]}")
    print(f"============= END ===============")




main()

