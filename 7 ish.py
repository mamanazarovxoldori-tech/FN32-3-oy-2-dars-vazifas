students = {"Ali": 70, "Vali": 85, "Sami": 60, "Hasan": 95}
yaxshilar = {}
for ism, ball in students.items():
    if ball >= 80:
        yaxshilar[ism] = ball
print(yaxshilar)
