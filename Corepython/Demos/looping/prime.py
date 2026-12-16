
'''num = 1

if(num>1):

    for i in range (2,num):
        if (num%i==0):
         print(f'{num} is not a prime num.')
        break
    else:
        print(f'{num} is a prime num.')
else:
    print(f'{num} is not prime num') '''


# wap to print prime 1 to 10 
for num in range(1,11):
   if(num>1):
      for i in range(2,num):    
         if num%i==0:
            break
         else:
            print(num)