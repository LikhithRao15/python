# l1=[1,2,3,4,5]
# l2=[6,7,8,9,10]
# for i in range(len(l1)):
#     print(l1[i],l2[i])

def is_prime(sum):
    for i in range(2,sum):
        if sum%i==0:
            break
    else:
        print(sum)

def add_value(arr1,arr2):
    for i in arr1:
        for j in arr2:
            is_prime(i+j)

import array as arr
arr1=arr.array('i',[1,2,3,4])
arr2=arr.array('i',[5,6,7,8])
sum=add_value(arr1,arr2)


