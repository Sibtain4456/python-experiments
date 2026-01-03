f = open("poems.txt")
n = f.read()
if ("twinkle" in n):
    print("The word 'twinkle' is present in file")
else:
    print("The word 'twinkle' is not present in file")
f.close