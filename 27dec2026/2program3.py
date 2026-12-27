with open("names.text","w")as f:
    f.writelines(["ravi\n","sita\n"])
with open("names.text")as f:
    print(f.readline().strip())
    print(f.readlines())
with open("names.text")as f:
    print(f.read(),end="")

