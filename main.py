from stats import get_text_count, get_count_word, post_higest_count_of_alpabhat
import sys

def get_book_text(file_path):
    with open(file_path) as f:
        file_contents = f.read()
    return file_contents




    

def main():

    

    
    try:
        
        string = get_book_text(f"{sys.argv[1]}")
    except IndexError:
        print("'Usage: python3 main.py <path_to_book>'")
        sys.exit(1)
    
    print("""============ BOOKBOT ============""")
    print(f"Analyzing book at {sys.argv[1]}...")


    number = get_text_count(string)
    
    print("----------- Word Count ----------")
    print(f"Found {number} total words")

    disct_of_number = get_count_word(string)
    print("--------- Character Count -------")

    order_value = post_higest_count_of_alpabhat(disct_of_number)
    for item in order_value:
        if item['char'].isalpha():
            print(f"{item['char']}: {item['num']}")
if __name__ == '__main__':
    main()
