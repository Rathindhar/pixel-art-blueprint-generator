from PIL import Image

img = Image.open(r"Images\sampleImage.jpg")

b_img = img.convert("1")

# we can also manually convert using threshold

# gray_img = img.convert("L")

# bw_img = gray_img.point(
#     lambda p: 255 if p >= 128 else 0
# )

# bw_img.save(r"outputs\blackWhiteImage.png")

# b_img.show()
b_img.save(r"outputs\bwImage.jpg")