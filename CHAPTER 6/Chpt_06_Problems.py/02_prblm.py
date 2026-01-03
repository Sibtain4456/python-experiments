marks1= int(input("Enter your marks 1: "))
marks2= int(input("Enter your marks 2: "))
marks3= int(input("Enter your marks 3: "))

total_percentage = (100*(marks1 + marks2 + marks3 ))/300

if(marks1>=33):
    print("you passed in marks1:",marks1)
    
else:
    print("You failed in marks1",marks1)

if(marks2>=33):
    print("you passed in marks2:",marks2)

else:
    print("You failed in marks2",marks2)

if(marks3>=33):
    print("you passed in marks3:",marks3)
else:
    print("You failed in marks3",marks3)

if(total_percentage<40):
    print("you are failed")

elif(total_percentage>=40 and marks1<33 or marks2<33 or marks3<33 ):
    print('you have kt but you can go in next year.')

elif(total_percentage>=40 and marks1>33 and marks2> 33 and marks3>33):
    print("congratulation you are paseed!")

# else:
#     print('you are failed , try again next year!')