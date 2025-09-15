def num_of_words(text):
    words = text.split()
    return len(words)

def get_character_count(text):
    character_count = {}
    for i in text:
        if i.lower() not in character_count:
            character_count[i.lower()] = 1
        else:
            character_count[i.lower()] += 1
    return character_count

def sort_on(item):
    return item["num"]

def build_sorted_char_list(char_counts):
    items = []
    for ch, cnt in char_counts.items():
       items.append({"char": ch, "num": cnt})
    items.sort(key=sort_on, reverse=True)
    return items
    
