def get_num_words(text):
    words = text.split()
    return len(words)

def get_num_repeated_char(text):
    repeated = {}
    for c in text:
        lower_char = c.lower()
        if lower_char not in repeated:
            repeated[lower_char] = 1
        else:
            repeated[lower_char] += 1
        
    return repeated

def sort_on(item):
        return item["num"]

def get_sorted_repeats(dict):
    
    list = []
    
    for char, repeated in dict.items():
        list.append({"char": char, "num": repeated})

    list.sort(reverse=True, key=sort_on)

    return list