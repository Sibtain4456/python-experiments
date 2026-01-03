b = {} # empty dictionary
marks = {
    "rohan": 26,
    "sibtain": 100,
    99 :"sibtain",
    "zaid" : 89
}

print(marks.items())
print(marks.keys())
print(marks.values())
marks.update({"sibtain":99})
print(marks)
print(marks.get("sibtain")) # if name does not exits - prints none
print(marks["sibtain"])   # if name does not found it returns error
print(marks.pop("rohan"))
print(marks.popitem())
print(marks)