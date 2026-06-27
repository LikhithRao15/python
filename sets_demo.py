set1={1,'err',56,True,90,10}
print(type(set1))
#this becomes tuple
se2=()
print(type(se2))
set2=set()
print(type(set2))
print(set1)
set1.add(False)
print(len(set1))
print(set1.add((2,34,4)))
print(set1)
#using update
fruits={"abc","def","ghi"}
print(set.update(fruits))
print(set1)