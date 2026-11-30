# 20. -999 dan 999 oraligida son berilgan. Uni musbat yoki manfiyligni va nechi xonaligini

a = int(input("raqam kirit"))

if a > 0:
    print("musbat")
if a < 0:
    print("manfiy")


if a >= -9 and a <= 9:
    print("1 xonali")
elif a >= -99 and a <= 99:
    print("2 xonali")
elif a >= -999 and a <= 999:
    print("3 xonali")