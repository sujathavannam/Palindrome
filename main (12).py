def reverse(n):
    out=0
    a=n
    while n>0:
        rem=n%10
        out=out*10+rem
        n=n//10
    if a==out:
       return(f"{a} is a palindrome number")
    else:
        return(f"{a} is not a palindrome number")
n=int(input("enter a number:"))
print(reverse(n))