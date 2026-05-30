def countion(grades:list[int], passing:int)->int:
    count = 0 
    for i in grades:
        if i>=passing:
            count+=1
    print(count)

countion([45,60,75,30,90],60)

