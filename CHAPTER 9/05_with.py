'''
        f = open("files.txt")
        print(f.read())
        f.close()
                          '''
# this can be written as :

with open("files.txt") as f:
    print(f.read())

# you dont have to explicity close file