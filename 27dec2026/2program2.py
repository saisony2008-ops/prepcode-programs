with open("demo.txt","w")as f:
    print("python\n")
with open("demo.text","a")as f:
    print("java\n")
with open("demo.txt","r")as f:
    print(f.read(),end="")       