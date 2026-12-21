#Write a program to enter P, T, R and calculate simple Interest.
p=int(input("enter principal amount:"))
t=int(input("enter time:"))
r=int(input("enter rate of interest:"))

SI=(p*t*r)/100

print("simple interest=",SI)