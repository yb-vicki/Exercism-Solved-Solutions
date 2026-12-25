def translate(text):#par-text:text of words to be translated.
    
    word_separator = list(text.split())#list created to separate words.
    word_receiver = []#list created to store translated words.
    
    for text in word_separator:#for loop for each word translating.
        for i in range(len(text)):#For loop for each letter.
            if not text.startswith(('a','e','i','o','u','xr','yt','qu')):#Filters out letters in the list
                text = text.lstrip(text[0])+text[0]#Removes consonants at start of the word and adds them to the end.    
            if text.startswith('qu'):#checks if 'qu' is at the start of the word and breaks loop
                text = text.lstrip('qu')+'qu'#Removes 'qu' and adds it to the end
                break
            if text[0] in ['a','e','i','o','u','xr','yt','y']:#Breaks loop if the word starts with letter in the list
                break
        word_receiver.append(text+"ay")#Adds translated words to the list
    return ' '.join(word_receiver)#Returns translated words and converts the list to str
        
