def tablegenerater(n):
    table = ""
    for i in range (1,11):
        table += f"{n} X {i} = {i*n}\n"

    with open(f"Tables/table_{n}.txt","w") as f:
        f.write(table)



for i in range(2,21):
    tablegenerater(i)