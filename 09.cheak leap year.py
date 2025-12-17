k=int(input("enter number:"))
if k%4==0 and k%100==0 and k%400:
    print("leap year",k)
else:
    print("not an leap year",k)    