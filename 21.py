# 21. Uch xonalik son berilgan. Uning raqamlari o’sish yoki kamayish tartibidami

# aniqlang.

a = int(input("a raqam  kirit"))

x = a // 100
y = a // 10 % 10
z = a % 10

if x < y and y < z:
    print("osish tartibida")
elif x > y and y > z:
    print("kamayish tartibida")
else:
    print("bardak coy")