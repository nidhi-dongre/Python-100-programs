a=int(input("enter a"))
b=int(input('enter b'))
def calc(a,b):
    return a+b,a-b,a*b,a/b,a//b
print("cal",calc(a,b))