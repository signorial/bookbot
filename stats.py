def count_words(text):
    word_count = len(text.split())
    return word_count

def character_count(text):
    letters = list(text.lower())      
    letter_counts = {}

    for letter in letters:
        letter_counts[letter] = letter_counts.get(letter,0) +1
    return letter_counts



def character_count_list(text):
    letter_counts =  character_count(text)  
  
    output = []
    dict = {}
    for key,value in letter_counts.items():
        output.append({"char":key,"num":value})
    return sorted(output,key=lambda x:x["num"],reverse=True)



            