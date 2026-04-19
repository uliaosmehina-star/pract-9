from PIL import Image

img = Image.open('Shrek.png')

print(f"Размер: {img.size}")
print(f"Формат: {img.format}")
print(f"Цветовая модель: {img.mode}")

img.show()


