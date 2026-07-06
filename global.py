b=20
def f1():
    a=10
    a=a+10
    global b
    print(a,b+15)
f1()
