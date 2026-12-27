with open("demo.text","w")as f:
    f.write("PYTHON")
    f.flush()
with open("demo.text")as f:
    print(f.read(3))
    print(f.tell())
    f.seek(0)
    print(f.read())    