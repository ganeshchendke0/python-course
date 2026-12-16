num=145
temp=num
sum=0
while(temp>0):
    d=temp%10
    temp=temp//10
    fact=1
    for i in range(1,d+1):
        fact*=i
    print('fact:',fact)
    sum+=fact
    print('sum:',sum)
if(sum==num):
    print('strong')
else:
    print('not strong')