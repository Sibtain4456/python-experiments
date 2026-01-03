# Negative slicing
name = "sibtain"
print(name[0:3])
print(name[-7:-4]) # same as (name[0:3])

print(name[ :3]) # same as (name[0:3])
print(name[0:]) # same as (name[0:7]) 7 means till last index include (length)

# skip value 
a = "abcdefghijklmnopqrstuvwxyz"
print(a[1:9:3]) # print staring from 1 till 9 with space of 3
