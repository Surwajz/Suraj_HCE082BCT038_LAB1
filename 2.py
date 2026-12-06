# Take the age, test whether they are eligible or not (eligible age 18).

#taking input age of person
age = int(input("Enter the age: "))

# comparing with eligible age 
if age >= 18:
    print("\n This person is eligible. AGE: ",age)
else:
    print("\nThis person is not eligible. AGE: ",age)