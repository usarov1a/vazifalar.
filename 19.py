# 19. Uch xonalik son berilgan. Uning raqamlari bir xil emasligni aniglang.


a = int(input("a raqam  kirit"))

x = a // 100
y = a // 10 % 10
z = a % 10

if x == y and y == z and a >= 100 and a <= 999:
    print("shartga mos keladi")
else:
    print("mos emas")