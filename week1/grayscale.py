from PIL import Image

img = Image.open(r"Images\sampleImage.jpg")

# print(img.mode)
img = img.convert("L")
img.show()
img.save(r"outputs\grayscaleImage.png")