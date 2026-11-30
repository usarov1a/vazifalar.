# 22. To’rt xonalik son berilgan. Uning raqamlari chapga ham o’ngga ham bir xil o’qilishini aniqlang.

a = int(input("raqam kirit"))

x = a // 1000
y = a // 100 % 10
z = a // 10 % 10
t = a % 10

if x == t and y == z:
    print("yani bu palidrom")
else:
    print("malades palindrom emas")