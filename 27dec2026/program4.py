def search(a,i,key):
    if i == len(a):
        return False
    if a[i] == key:
        return True
    return search(a,i+1,key)
print(search([10,20,30],0,20))            