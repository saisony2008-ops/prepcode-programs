with open("data.bin","wb")as f:
    f.write(b"ABC")
with open("data.bin","rb")as f:
    data =f.read()
print(data)
print(data.decode("utf-8"))    

