.sentence=input("enter a string")
vowels="aeiouAEIOU"
vowel_count=0
consonant_count=0 
for ch in sentence:
    if  ('a'<= ch <='z') or ('A'<= ch <='Z'):
        if ch in vowels:
            vowel_count+=1
        else:
            consonant_count+=1
print("vowels:",vowel_count)
print("consonants:",consonant_count)