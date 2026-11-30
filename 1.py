# 1. A soni berilgan. Uni musbat yoki manfiy ekanligini aniqlang.

son = int(input("raqam kirit"))

son1 = son > 0
son2 = son < 0

if son1:
    print("musbat")
elif son2:
    print("manfiy")
else:
    print("nol bu")