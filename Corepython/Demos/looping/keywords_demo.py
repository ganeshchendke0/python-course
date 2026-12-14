#1 pass : neglect expected indented block error
for i in range (1,6):
        pass
#2 break : to terminate loop
for i in range(1,6):
        break
print(i)
#3 continue :to stop current iteration
#for i in range(1,6):
      # if (i==3):
           # continue
       # print(i)
#4 else: when the loop exeucted successfully then else will exucute 
for i in range(1,6):
       if (i==3):
            break 
       print(i)
else:
       print("else block execute")
        