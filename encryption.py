message=input("enter the message ")
base=int(input("enter the base  "))
character=[]
for i in message:
    character.append(ord(i))
def base_coverter(number,base) :

    remainder=[]
    while number>0:
        remainder.insert(0,number%base)
        number=number//base
    return remainder

encrypted_message=[]
for j in character:
    remainder=base_coverter(j,base)
    print("".join(str(a) for a in remainder),end="")
