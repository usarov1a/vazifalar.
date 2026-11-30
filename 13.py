# 13. A soni berilgan. A ni tub son ekanligni aniqlang.(While)

a = int(input("raqam kirit"))

i = 2

while i < a:
    if a % i == 0:
        print("tub sonmas")
        break
    i += 1

if i == a:
    print("tub son")