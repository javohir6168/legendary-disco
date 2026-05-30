import json
f = open("test.json","w")
dct = {
  "users": [
    {"name": "Aziza", "role": "user"},
    {"name": "Farrux", "role": "admin"},
    {"name": "Dilshod", "role": "admin"}
  ]
}
json.dump(dct,f,indent=4)
f.close()
f = open("test.json","r")
natija = json.load(f)
lst =[]
for i in natija:
    for j in natija[i]:
        if j["role"] == "admin":
            a = (j["name"])
            lst.append(a)
print(lst)
        
f.close()
