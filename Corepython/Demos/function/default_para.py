###Default parameter/ Argument

#1. To make parameter optional
#2. Assign value to parameter in function defination
#3. If we pass value to default para it takes passed value
       #If we dont pass vlaue it takes default value
#4. flow from right to left (why: postitional para flow from left to right)

def add(num1,num2,num3=0,num4=5):
    sum=num1+num2+num3+num4
    return sum

print("add:",add(10,20,30))
print("add:",add(1,2))
