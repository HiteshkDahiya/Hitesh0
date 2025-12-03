# 10 * 1 = 10
# n = int(input("Enter a number:"))

# for i in range(1,11):
#     print(f"{n} * {i} = {n * i}")


import csv

fields = []
rows = []

with open("csv_file.csv","r") as cv:
    csvreader = csv.reader(cv)

    fields = next(csvreader)
    for row in csvreader:
        rows.append(row)

print("Total no. of rows:%d"%(csvreader.line_num))
print("fields name are:"+",".join(fields for fields in fields))
print("\n first rows are:\n")
for row in rows[:5]:
    for col in row:
        print("%10s"%col,end="")
    print("\n")

     