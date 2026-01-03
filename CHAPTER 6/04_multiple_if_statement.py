a = int(input("Enter your age : "))

if(a%2==0):                           # independent IF Statement
    print('your age is evven')

if(a>=18):
    print("your age is above consent")
    print("you are in good place")

elif(a<0):
    print("you are enterring an negative invalid age!")
    
elif(a==0):
    print("you have enter your age 0 which is an invalid")

else:
    print("sorry your are under age consent")

print("END OF PROGHRAMME!")