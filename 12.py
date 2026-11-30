# 12. A, B va C sonlari berilgan. Ulardan ikki eng katta sonlarni yig’indisini aniqlang.

a = int(input("a raqamni kiriting"))
b = int (input("b ramni kirting"))
c = int(input("c raqmni kirting"))

if a >= b and a >= c:
    print(a + max(a, c))
elif a >= a and b >= c:
    print(b + max(a, c))
else:
    print(c + max(a, b))