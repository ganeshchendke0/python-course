n=3
sum=0
for i in range(1,n+1):
    fact=1
    for j in range(1,i+1):
        fact*=j
    print('fact:',fact)
    sum+=fact
    print('sum:',sum)
print(sum)

