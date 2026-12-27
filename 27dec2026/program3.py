def total(a,i):
    if i == len(a):
        return 0
    return a[i]+total(a,i+1)
print(total([10,20,30],0))        