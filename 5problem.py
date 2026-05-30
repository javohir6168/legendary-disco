def kerak(contacts: dict[str,str], qidir:str) -> str:
    natija = {}
    for key,value in contacts.items():
        if key == qidir.title():
            natija[key]= value
      
    if natija:
        return natija
    else:
        return "topilmadi"
    
contacts = { 
    "Ali": "+998901112233", 
    "Vali": "+998909998877", 
    "Hasan": "+998938889900" 
}
qidir = input("Ism kiriting: ")
a = kerak(contacts,qidir)
print(a)