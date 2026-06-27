def findNumber():
    #  Fill your code 420358
    
    for i in range(100000,999999):
        num=str(i)
        if int(num[0])>=int(num[1])+2 and int(num[1])>=int(num[2])+2 and int(num[3])>=int(num[2])+3 and int(num[4])>=int(num[3])+2 and int(num[5])==int(num[3])+int(num[4]):
            return num    

print(findNumber())