def get_num_words(text):
    words = text.split()
    return len(words)


def get_chars_dict(text):
    chars = {}
    for c in text:
        lowered = c.lower()
        if lowered in chars:
            chars[lowered] += 1
        else:
            chars[lowered] = 1
    return chars
    
def sort_on(items):
    return items["num"]


def get_chars_sort(char_list):
    #newsortlist = list(char_list)
    #print(char_list)
    #print(newsortlist)
    sorted_items = sorted(char_list.items(), key=lambda item: item[1], reverse=True)
    #print(sorted_items)
    #print(len(sorted_items))
    sorted_dict = dict(sorted_items)
    return sorted_dict



    



            

    
        

