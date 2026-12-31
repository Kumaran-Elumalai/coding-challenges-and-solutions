def capitalize(s):
    eve, odd = "", ""
    
    for i in range(len(s)):
        
        if i % 2 == 0:
            eve = eve + s[i].upper()
            odd = odd + s[i]
            
        else:
            eve = eve + s[i]
            odd = odd + s[i].upper()
            
    return [eve, odd]