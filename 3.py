# A point (x, y), print which quadrant it is in (or whether it lies on an axis).

x= int(input("Enter value of x: "))
y= int(input("Enter value of y: "))

if x>0 and y>0:
    print("point lies in 1st: ",(x,y))
elif x<0 and y>0:
    print("point lies in 2nd: ",(x,y))
elif x<0 and y<0:
    print("point lies in 3rd: ",(x,y))
elif x>0 and y<0:
    print("point lies in 4th: ",(x,y))
elif x==0:
    print("point lies on y-axis: ",(x,y))
elif y==0:
    print("point lies on x-axis: ",(x,y))   
elif x==0 and y==0:
    print("point lies on origin: ",(x,y))