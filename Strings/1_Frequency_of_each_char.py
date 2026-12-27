def freq_ch(text):
    freq={}
    for ch in text:
        if ch not in freq:
            freq[ch]=1
        else:
            freq[ch]+=1
    return freq

text="Python Program"
print(freq_ch(text))