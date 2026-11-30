# 8. A va B sonlari berilgan (float tipida). Ularning qaysi birida qo’ldiq qismi kichik

a = float(input("a raqam kirit"))
b = float(input("b raqam kirit"))

a1 = a % 1
b1 = b % 1

if a1 < b1:
    print("1 ci raqamniki kicik")
else:
    print("2 ci raqamniki kicik")