from PIL import Image

img = Image.open(r"Images\sampleImage.jpg")

img = img.convert("RGB")

pixel = img.getpixel((120,140))

print(pixel)

r,g,b  = img.getpixel((120,140))

print("R:",r)
print("G:",g)
print("B:",b)

# putpixel

# img.putpixel((10, 20), (255, 0, 0))
# img.putpixel((15, 25), (0, 255, 0))
# img.putpixel((20, 30), (0, 0, 255))

# img.save(r"outputs\changedImage.jpg")

# for x in range(50):
#     for y in range(50):
#         img.putpixel((x, y), (255, 0, 0))

# img.save(r"outputs\redSquare.png")


# Apect ratio

w,h = img.size

g = gcd(w,h)

print("Aspect ratio", w//g ,":", h//g)