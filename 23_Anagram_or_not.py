"""An anagram is a word or phrase formed by rearranging all the letters of another word or phrase, 
using each original letter exactly once.

Common Examples

• listen ↔ silent
• earth ↔ heart
• evil ↔ vile ↔ live"""
def is_anagram(s: str, t: str) -> bool:
    if len(s) != len(t):
        return False
    
    count={}
    for ch in s:
        count[ch]=count.get(ch,0)+1

    for ch in t:
        if count.get(ch,0) == 0:
            return False
        count[ch] -= 1
    return True


print(is_anagram("listen", "silent"))  # True
