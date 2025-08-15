s=input()
v_count=0
c_count=0
for i in s:
    if i.isalpha():
        if i in 'aeiouAEIOU':
            v_count+=1
        else:
            c_count+=1
print('vowels:',v_count)
print('consonants:',c_count)
