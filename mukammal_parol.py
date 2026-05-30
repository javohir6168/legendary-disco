while 1:
    matn = input("Matnni kkiritng: ")
    raqam,belgi,harf=False,False,False    
    for i in matn:
            if i.isdigit():
                raqam = True
            if i.isupper():
                harf = True
            if i in "@#$":
                belgi = True
    if raqam and belgi and harf and len(matn)>8:
        print("Parol ideal")
        exit()
    if not raqam:
        print("Raqam kirtishingiz kerak")
    if not belgi:
        print("Belgi kiritmagansiz")
    if not harf:
        print("Katta harf kiritmagansiz")
    if len(matn)<8:
        print("Elementlar soni kam")
        
        