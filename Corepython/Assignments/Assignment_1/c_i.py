#Write a program to enter P, T, R and calculate Compound Interest.

p=int(input("enter principal amount:"))
t=int(input("enter time:"))
r=int(input("enter rate of interest"))

CI=p*(1+r/100)**t-p

print("compound Interest=",CI)