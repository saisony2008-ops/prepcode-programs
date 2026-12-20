def count(arr,n,x):
    if n==0:
       return 0
    if arr[n]==x:
        return 1+count(arr,n-1,x)
    else:
        return count(arr,n-1,x)
n=int(input("enter number of elements:"))
if n!=5:
    print("error:enter only 5 elements")
else:
    arr =[]
    for i in range(5):
        nu

x=int(input("elements to count:")) 
print("count=",count(arr,n,x))             