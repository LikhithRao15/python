numbers={
    'abc':123,
    'def':455,
    'ghi':498
}
#2nd way
print(numbers['def'])

nums=dict({
    'trai':1967,
    'JNU':8902,
    'fghi':3456
})
#this is case sensetive
print(nums['JNU'])

phone_no=dict([('ram',123),('shyam',)])
phone_no['Maddy']={222,333,444}
phone_no['asde']={'def':3535,'dfg'}
print(phone_no['asde'])

del phone_no['ram']
phone_no.pop('asde')
print(phone_no)

for i in phone_no:
    print(f"key : {i},value : {phone_no[i]} ")

phone_numbers_copy = phone_no.copy()
print(phone_numbers_copy)

print("Length of dictionary",len(phone_no))
student_data={
    'Ram':{'rollno':20,'age':20,'course':'Java'},
    'Shyam':{'rollno':21,'age':20,'course':'Python'},
    'Tam':{'rollno':22,'age':21,'course':'Python'}
}
student_data['Shyam']['phoneNo']=123456
print(student_data['Shyam'].pop('age'))
print(student_data )