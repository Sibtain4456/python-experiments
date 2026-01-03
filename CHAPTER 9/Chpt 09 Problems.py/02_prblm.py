import random

def game():

    comp1 = random.randint(0,67)
    with open("game file.txt") as n:
        r =n.read()
        print(r)

        with open("game file.txt","w") as s:
            if (r == ""):
                print(s.write(f"{comp1}"))
                s.close()

            elif(int(r)<comp1):
                print(s.write(f"{comp1}"))
                s.close()
            else:
                print(s.write(f"{r}"))

       
    print(comp1)
    
game()