# x=lambda a:a+10
# print(x(10))
# def odd(x):
#     return x%2!=0
# x=[1,2,3,4,5,6,7,8,9,10]
# oddnumber=list(filter(odd,x))
# print(oddnumber)

# numbers=[1,2,3,4,5]
# double=list(map(lambda x:x*2,numbers))
# print(double)
# from functools import reduce
# nums=[1,2,3,4]
# total=reduce(lambda x,y:x+y,nums)

# print(total)


# def findEleven(listOfNumbers):
#     if len(listOfNumbers)<5:
#         return False
#     for i in range(5):
#         if map(lambda x:x==11,listOfNumbers):
#             return True
        


# size = int(input())
# listOfNumbers = []
# for i in range(0,size):
#     listOfNumbers.append(int(input()))
# print(findEleven(listOfNumbers))

a=4
b=3
lt=[]
for i in range(a):
    row=[]
    for j in range(b):
        row.append(f"{i},{j}")
    lt.append(row)
print(lt)
