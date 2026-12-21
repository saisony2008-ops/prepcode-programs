class palindrome:
    def check(self,n):
        
            if n == n[::-1]:
                print("it is palindrome:")
            else:
                print("it is not palindrome:")
c =palindrome()
n = input("enter the word")
c.check(n)                   