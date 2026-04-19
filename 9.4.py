from PIL import Image



water = Image.open('water.png')

files = ["1.jpg", "2.jpg", "3.jpg", "4.jpg", "5.jpg"]

water_small = water.resize((water.width//4, water.height//4))

for filename in files:
    img = Image.open(filename)
    x = img.width - water_small.width - 20
    y = img.height - water_small.height - 20
    img.paste(water_small, (x, y), water_small)
    ready = f'water_{filename}'
    img.save(ready)


