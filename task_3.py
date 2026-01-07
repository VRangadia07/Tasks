# Group Words by Pattern Two words follow the same pattern if the relative character mapping is the same.
def pattern_by_group(words):
    pattern_map = {}
    
    for word in words:
        char_index = {}
        pattern = []
        index = 0
        
        for char in word:
            if char not in char_index:
                char_index[char] = index
                index += 1
            pattern.append(char_index[char])
            
        
        signature_key = tuple(pattern)
        
        if signature_key not in pattern_map:
            pattern_map[signature_key] = []
        pattern_map[signature_key].append(word)
        
    return list(pattern_map.values())


wordds = ["foo", "egg", "bar", "paper", "title"]
print(pattern_by_group(wordds))