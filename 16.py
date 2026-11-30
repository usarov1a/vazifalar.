# 16. A, B va C sonlari berilgan. A, B va C sonlarini musbatmi shuni aniqlang.

a = int(input("a raqamni kiriting"))
b = int (input("b ramni kirting"))
c = int(input("c raqmni kirting"))

son = 0

if a > 0:
    son+=1
    print(f"a son musbat")
if b > 0:
    son+=1
    print(f"b son musbat")
if c > 0:
    son+=1
    print(f"c son musbat")

print(f"{son} ta musbat")
    