p1 = "Make a lot of money"
p2 = "Subscribe now"
p3 = "boy now"
p4 = "click here"

messsage = input("Enter your message here : ")

if((p1 in messsage) or (p2 in messsage) or (p3 in messsage) or (p4 in messsage)):
    print("this comment is spam")

else:
    print("this comment is not a spam")
