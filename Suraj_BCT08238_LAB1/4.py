#4. Print multiplication table of number entered by the user.
num = int(input("Enter a number: "))
for i in range(1,11): #(start, stop)
    print(num, "*", i, "=", num*i)
    