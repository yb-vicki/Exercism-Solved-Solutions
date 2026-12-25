def is_armstrong_number(number): #Takes param:number
    
    armstrong_total = 0 #creates variable that stores 0
    number_str = str(number) #converts number to a string
    for no_str in number_str: #iterates through the the string
        armstrong_total += int(no_str)**len(number_str) 
        #The no_str is converted to an int and each raised to the power of length of digits in number then added to armstrong_total.
    return number == armstrong_total #returns bool value. 
        
    
