products = {"phone": 500, "laptop": 1200, "tablet": 300, "watch": 150, "keyboard": 100}
arzon_nom = None
arzon_narx = None
for nom, narx in products.items():
    if arzon_narx is None or narx < arzon_narx:
        arzon_nom = nom
        arzon_narx = narx
print("Eng arzon mahsulot:", arzon_nom, "-", arzon_narx)
