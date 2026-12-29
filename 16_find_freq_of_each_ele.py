def freq_of_each_ele(nums):
    freq={}
    for num in nums:
        freq[num]=freq.get(num,0)+1
    return freq
nums=[1,1,2,3,4,2,3]
print(freq_of_each_ele(nums))

#string count
def freq_char(text):
    freq_ch={}
    for ch in text:
        freq_ch[ch]=freq_ch.get(ch,0)+1
    return freq_ch
text="happy"
print(freq_char(text))