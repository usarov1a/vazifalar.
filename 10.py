# 10. A, B va C sonlari berilgan. B soni, A va C ni o’rtasidami yoki yoq aniqlang.
 
a = int(input("a raqamni kiriting"))
b = int (input("b ramni kirting"))
c = int(input("c raqmni kirting"))

if a > b and  b > c:
    print("togri b raqam ikkala son ortasida")
else:
    print("togri kelmaydi")