# 1
f = open("matn.txt", "r")
sozlar = f.read().split()
f.close()

f = open("natija.txt", "w")
for soz in sozlar:
    if len(soz) > 5:
        f.write(soz + "\n")
f.close()

# 2
f = open("talabalar.txt", "r")
yuqori = open("yuqori.txt", "w")
past = open("past.txt", "w")

max_ball = 0
max_ism = ""

for qator in f:
    ism, ball = qator.split()
    ball = int(ball)

    if ball >= 80:
        yuqori.write(ism + " " + str(ball) + "\n")
    else:
        past.write(ism + " " + str(ball) + "\n")

    if ball > max_ball:
        max_ball = ball
        max_ism = ism

print("Eng yuqori:", max_ism, max_ball)

f.close()
yuqori.close()
past.close()

# 3
f = open("matn.txt", "r")
sozlar = f.read().split()
f.close()

takror = []

for soz in sozlar:
    if sozlar.count(soz) > 1 and soz not in takror:
        takror.append(soz)

f = open("takrorlar.txt", "w")
for soz in takror:
    f.write(soz + "\n")
f.close()

# 4
f = open("kitoblar.txt", "r")
kitoblar = f.readlines()
f.close()

nom = input("Kitob nomini kiriting: ")
topildi = False

for i in range(len(kitoblar)):
    if kitoblar[i].strip() == nom:
        print("Qator:", i + 1)
        topildi = True

if not topildi:
    print("Kitob topilmadi")

# 5
f = open("matn.txt", "r")
matn = f.read()
f.close()

matn = matn.upper()
matn = matn.replace("PYTHON", "DASTURLASH")

f = open("yangi_matn.txt", "w")
f.write(matn)
f.close()