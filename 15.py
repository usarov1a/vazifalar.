# 15. A va B sonlari berilgan. A yoki B ni toq son ekanligini aniqlang.


a = int(input("a raqamni kirit"))
b = int(input("b raqmni kirit"))

son = 0

if a % 2 == 1:
    son+=1
    print(f"a toq son ")
if b % 2 == 1:
    son+=1
    print(f"b toq son ")

