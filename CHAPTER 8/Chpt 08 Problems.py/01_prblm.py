a = int(input("Enter your number: "))
b = int(input("Enter your number: "))
c = int(input("Enter your number: "))

def great(a,b,c):
    if(a>b or a>c):
        return a
    elif(b>a or b>c):
        return b
    elif(c>b or c>a):
        return c
    
print(great(a,b,c))