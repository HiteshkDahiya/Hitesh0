Marks = {
    "student1":{
        'subjects':{
            'math':99,
            'physics':95,
            'chemistry':90
        },
        'plays':{
            "khokho":78,
            "kabbadi":92,
        },
    },
    "student2":{
        'subjects':{
            'math':90,
            'physics':85,
            'chemistry':70
        },
        'plays':{
            "khokho":98,
            "kabbadi":96,
        },
    },
}

print(Marks['student1']['subjects']['math'])

for x,y in Marks.items():
    print(f"{x}:")
    for a,b in y.items():
        print("\t\t",end="")
        print(f"{a}:")
        for c,d in b.items():
            print("\t\t\t\t",end="")
            print(f"{c}:{d}")
    print(f'{ "_" * 30}')