#using third variable
x=13
y=12
temp=x#13
x=y#12
y=temp
print("swap a x and y",x,y)

print("--------------------------")
#without using third variable

x=11
y=34
x,y=y,x
print("swap two numbers value",x,y)