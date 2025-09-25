def find_duplicates(lst):
    """Find duplicate elements in a list"""
    seen = set()
    duplicates = set()
    
    for item in lst:
        if item in seen:
            duplicates.add(item)
        else:
            seen.add(item)
    
    return list(duplicates)

# Test Problem 3
tags = ["ai", "ml", "python", "ml", "dl", "ai"]
duplicates = find_duplicates(tags)
print(f"Problem 3: Duplicates in {tags} are {duplicates}")