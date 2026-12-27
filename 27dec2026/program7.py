def display(a,i=0):
    if i == len(a):
        return
    print(a[i])
    display(a,i+1)
display([10,20])
display("hi")
