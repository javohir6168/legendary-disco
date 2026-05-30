def kerak(names:list[str])->list[str]:
    new = []
    for i in names:
        a = i.strip().capitalize()
        new.append(a)
    new = sorted(set(new))
    return new

names = ["  ali", "Vali ", "  sardor", "ALI", "Sardor", "odil", " Odil "]
natija = kerak(names)
print(natija)

