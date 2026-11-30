# 4. A va B sonlari berilgan. A va B ni , yani ikkalasi ham toq sonlar ekanligini

# aniqlang

a = int(input("a raqamni kirit"))
b = int(input("b raqmni kirit"))

son = 0

if a % 2 == 1:
    son+=1
if b % 2 == 1:
    son+=1

print(f"{son} ta toq son bor")
