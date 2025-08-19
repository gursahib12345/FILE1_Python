a1=int(input("Enter the angle"))
a2=int(input("ENter the angle"))
a3=int(input("Enter the angle"))
if(a1+a2+a3!=180):
    print("not an triangle")
elif(a1==90 or a2==90 or a3==90 ):
    print("this is a right triangle")
elif(a1>90 or a2>90 or a3 >90):
    print("obtuse triangle")
else:
    print("acute triangle")
