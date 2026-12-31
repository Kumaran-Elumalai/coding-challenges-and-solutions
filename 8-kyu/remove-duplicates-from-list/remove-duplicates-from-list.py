def distinct(seq):
    duplicates_removed = []
    
    for i in seq:
        
        if i not in duplicates_removed:
            duplicates_removed.append(i)
            
    return duplicates_removed