with open ("this.txt") as f:
    content = f.read()

with open ("this_copy.txt") as f:
    content2 = f.read()

if (content == content2):
    print("yes these files are identical")

else:
    print("NO these files are not identical")