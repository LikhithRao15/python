arr=[1,1,2,3,4,4,3,5,5,1]

def addjCount(arr):
    count=0
    for i in range(len(arr)):
        if arr[i]==arr[i-1]:
            count+=1
    return count

print(addjCount(arr))