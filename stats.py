def get_num_words():
    with open("books/frankenstein.txt") as f:
        file_contents = f.read()
        words = file_contents.split()
        actual_words = len(words)
                
        return actual_words
    
def get_characters():
    with open("books/frankenstein.txt") as f:
        file_contents = f.read()
        file_contents_low = file_contents.lower()
        charlist = {}
        for chars in file_contents_low:
            if chars in charlist:
                charlist[chars] +=1
            else:
                charlist[chars] = 1

        return charlist
            

    
        

