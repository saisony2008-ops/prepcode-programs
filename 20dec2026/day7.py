def count(arr,n,x):
    if n==0:
       return 0
    if arr[n]==x:
        return 1+count(arr,n-1,x)
    else:
        return count(arr,n-1,x)


    
n=int(input("enter number of elements:"))
arr=list(map(int,input("enter array elements:").split()))
for i in range() 
x=int(input("enter elements to count:")) 
print("count=",count(arr,n,x))             