per=int(input("Enter the percentage"))
if(per>=85):
    print("A+")
elif(per>65 and per<85):
    print("A")
elif(per>45 and per<65):
    print("B")
elif(per>25 and per<45):
    print("C")
elif(per<25):
    print("C")