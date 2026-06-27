def printPattern(input1):
   
   
   for i in range(input1,0,-1):
      print("."*(i-1)+"*")

input1 = int(input())
printPattern(input1)