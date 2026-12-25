import string

def is_pangram(sentence):
    #Remove spaces and turn every letter to owercase
    sentence = sentence.strip().lower()
    #Use subset to check if the letters are in your set
    if set(string.ascii_lowercase).issubset(set(sentence)):
        return True
        
    return False