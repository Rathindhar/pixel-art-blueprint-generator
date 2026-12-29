from PIL import Image, ImageFilter

img = Image.open(r"Images\sampleImage.jpg")

#  Blur Image
# blur_img = img.filter(ImageFilter.BLUR)

# blur_img = img.filter(ImageFilter.GaussianBlur(radius=15))

# blur_img.show()
# blur_img.save(r"outputs\blurImage.png")

# Image Sharpening
# sharp_img = img.filter(ImageFilter.SHARPEN)
# sharp_img.show()

# Edge enhancement
# ee_img = img.filter(ImageFilter.EDGE_ENHANCE)
# ee_img = img.filter(ImageFilter.EDGE_ENHANCE_MORE)
# ee_img.show()

# Find Edges
# ee_img = img.filter(ImageFilter.FIND_EDGES)
# ee_img.show()

# Contour
ee_img = img.filter(ImageFilter.CONTOUR)
ee_img.show()


