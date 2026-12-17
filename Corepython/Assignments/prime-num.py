num = 2

if(num>1):

    for i in range (2,num):
        if (num%i==0):
         print(f'{num} is not a prime num.')
        break
    else:
        print(f'{num} is a prime num.')
else:
    print(f'{num} is not prime num')
