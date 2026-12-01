#Write is_even(n) that returns True or False.

def is_even(n):
    if n%2==0:
        return True
    else:
        return False
    
n= int(input("Enter a number: "))
print(f"{n} is even:", is_even(n))

