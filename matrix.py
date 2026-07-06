# rectangular representation og data

# lt=[1,2,3,4,5,6,7]
# max=lt[0]
# min=lt[0]
# for i in lt:
#     if i>max:
#         max=i
#     elif i<min:
#         min=i
# print("max=",max)
# print("min=",min)



# pres=int(input())
# if pres in lt:
#     print("present",lt.index(pres))
# else:
#     print("not present")


# lt=[[1,2,3],[4,5,6],[7,8,9]]
# for i in lt:
#     print(f'sum of {lt.index(i)+1} row is {sum(i)}')



# lt=[[1,2,3],[4,5,6],[7,8,9]]
# add=0
# for i in lt:
#     for j in i:
#         if lt.index(i)==i.index(j):
#            add+=j
# print("sum of diognal elements:",add)

lt=[[1,2,3],[4,5,6],[7,8,9]]
add=0
for i in lt:
    for j in i:
        if lt.index(i)+i.index(j)==len(lt)-1:
           add+=j
print("sum of diognal elements:",add)
