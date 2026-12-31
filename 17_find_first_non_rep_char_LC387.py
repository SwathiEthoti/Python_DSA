def find_first_non_repeating_char(text):
    freq={}
    for ch in text:
        freq[ch]=freq.get(ch,0)+1
    
    # for x in freq:
    #     if freq[x]==1:
    #         return x
        
    for ch in text:
        if freq[ch] == 1:
            return ch
    return ""

text="aabcd"
print(find_first_non_repeating_char(text))    