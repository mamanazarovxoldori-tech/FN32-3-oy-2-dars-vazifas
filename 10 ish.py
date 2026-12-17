students = {"Ali": 75, "Vali": 90, "Sami": 45, "Hasan": 85, "Olim": 55, "Karim": 95}

soni = 0
umumiy = 0
for ball in students.values():
    soni += 1
    umumiy += ball
print("O'quvchilar soni:", soni)
print("Umumiy ball:", umumiy)
print("O'rtacha ball:", umumiy / soni)

otganlar = {}
for ism, ball in students.items():
    if ball >= 60:
        otganlar[ism] = ball
print("60 va undan yuqori:", otganlar)

eng_yaxshi = None
max_ball = 0
for ism, ball in students.items():
    if ball > max_ball:
        max_ball = ball
        eng_yaxshi = ism
print("Eng yuqori ball:", eng_yaxshi, "-", max_ball)