with open ("old.txt","w") as f:
    f.write("i am old")

with open ("old.txt") as f:
    content = f.read()
    
with open ("rename.txt","w") as f:
    f.write(content)