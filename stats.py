def get_book_text(file_path):
    with open(file_path) as file:
        return file.read()
def number_of_words(text):
    num_words = len(text.split())
    return num_words
def count_characters(text):
    new_text = text.lower()
    count_dict = {}
    for character in new_text:
        if character in count_dict:
            count_dict[character] += 1
        else:
            count_dict[character] = 1
    return count_dict
def sort_characters(char_count):
    list_of_char_dicts = []
    for char, count in char_count.items():
        list_of_char_dicts.append({"char": char, "num": count})
    def sort_on(item):
        return item["num"]
    list_of_char_dicts.sort(key=sort_on, reverse=True)
    return list_of_char_dicts