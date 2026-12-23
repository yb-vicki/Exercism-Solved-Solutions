def score(x, y):                #param: x and y for units on a cartesian plane
    count = 0                   #we add a counter to count scores
    radius = [1,5,10]           #creates a list ro store the radius of circles
    for r in radius:            #iterating through the radius list
        if x**2 + y**2 <= r**2: #checking if the points on the cartesian plane fit into their radius
            count += radius[-(radius.index(r)+1)] #adds the score reverse indexed from the radius list, using (r) a value in the list  to get where the index .  
            break #breaks loop if count increases
    return count   #returns count
    