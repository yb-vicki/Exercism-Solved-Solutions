def is_isogram(string):
    
    alpha_lst = []
    
    for alpha in string:
        if alpha.isalpha():
            alpha_lst.append(alpha.lower())
        
    return True if len(set(alpha_lst)) >= len(alpha_lst) else False
    