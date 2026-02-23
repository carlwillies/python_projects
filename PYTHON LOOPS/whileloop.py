#count=1
#while count<=5:
   # print(count)
    #count+=1
#else:
  #  print("out of the block")
number=int(input("enter the number(0 to quit :)")) 
total=0
while number!=0:
    total=total+number
    number=int(input("enter the number"))
    print(total)
else:
    print("out of the loop")       