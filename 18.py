# 18. A soni berilgan. Uni toq va 3 xonlik son ekanligini aniqlang.

a = int(input("a raqam  kirit"))

if a >= 100 and a <= 999 and a % 2 == 1:
    print("shartga mos")
else:
    print("mos emas")