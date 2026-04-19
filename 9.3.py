from PIL import Image, ImageFilter
files = ["1.jpg", "2.jpg", "3.jpg", "4.jpg", "5.jpg"]


for filename in files:
    img = Image.open(filename)

    filt = img.filter(ImageFilter.CONTOUR)

    ready = f'filtered_{filename}'
    filt.save(ready)




