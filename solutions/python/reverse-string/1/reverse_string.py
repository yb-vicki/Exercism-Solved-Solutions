def reverse(text):
    length = len(text)
    new_text = ""
    
    for i in range(length-1, -1, -1):
        new_text = new_text+text[i]
        
    return new_text
