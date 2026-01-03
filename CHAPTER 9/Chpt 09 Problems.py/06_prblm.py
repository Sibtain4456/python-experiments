with open ("log.txt") as f:
    content = f.read()
if("python" in content):
    print("yes python is preent")
else:
    print("NO python is not present")