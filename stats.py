def get_num_words(book_words: str) -> int:
    list_words = book_words.split()
    return len(list_words)

def count_characters(book_content:str) -> int:
    count_char = {}
    for i in book_content.lower():
        if i in count_char:
            count_char[i] += 1
        else:
            count_char[i] = 1
    return count_char

def sort_on(d):
    return d["num"]

def sorted_dict(char_dict: dict) -> list:

    
    list_dict = []
    for char, num in char_dict.items():
        dict_sort_val = {}
        if not char.isalpha():
            continue
        #print(num, char)
        dict_sort_val["char"] = char
        dict_sort_val["num"] = num
        list_dict.append(dict_sort_val)

    list_dict.sort(reverse=True, key=sort_on)
    return list_dict


