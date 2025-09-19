def recurse(n): 
    if n > 10: 
        return  
    
    print(n) 
    recurse(n + 1) 

recurse(1)