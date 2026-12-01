# Print the sum of all numbers from 1 to n (user input).
n= int(input("Enter the value of n: "))
sum=0
for i in range(1,n+1,1):
    sum +=i    
print(f"sum of {n} numbers: ",sum)