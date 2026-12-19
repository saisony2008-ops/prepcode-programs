s=input()
words ="aeiouAEIOU"
result =" "
for ch in s:
    if ch not in words:
        result =result+ch
print("output:",result)        



