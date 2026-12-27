def vowels_cons(text):
    vowel=0
    conso=0
    for ch in text:
        if ch in "aeiou":
            vowel+=1
        else:
            conso+=1
    return [vowel,conso]

text="programming"
print(vowels_cons(text))
