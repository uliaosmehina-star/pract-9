from PIL import Image

img = Image.open('Shrek.png')

small = img.resize((img.width//3, img.height // 3))
small.save("smallSHREK.png")

mirror_h = img.transpose(Image.FLIP_LEFT_RIGHT).transpose(Image.FLIP_TOP_BOTTOM)
mirror_h.save("Mirror_hv_shreck.png")
