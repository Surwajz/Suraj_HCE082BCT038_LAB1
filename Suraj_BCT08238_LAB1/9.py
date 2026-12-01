# Write slope(p1, p2) that returns dy/dx, or None for a vertical line.

def slope(p1, p2):
    if p1[0] == p2[0]:
        return None
    return (p2[1] - p1[1]) / (p2[0] - p1[0])

x1= int(input("Enter x1: "))
y1= int(input("Enter y1: "))
x2= int(input("Enter x2: "))
y2= int(input("Enter y2: "))
p1 = (x1, y1)
p2 = (x2, y2)
print(f"dy/dx: ", slope(p1, p2))
    