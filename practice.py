# count=5
# while count > 0:
#     print("T-minus",count)
#     count-=1
# print("Liftoff!")

attempts = ["","12","1234"]
i=0
pin=""

while len(pin)!=4:
    pin=attempts[i]
    i+=1
    if len(pin)!=4:
        print("Invalid pin, try again")

print("Pin accepted:",pin)
    