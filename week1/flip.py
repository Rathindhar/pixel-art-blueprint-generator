from PIL import Image

img = Image.open(r"Images\sampleImage.jpg")

# Horizontal Flip

h_img = img.transpose(Image.Transpose.FLIP_LEFT_RIGHT)

# h_img.show()

#  TO save
# h_img.save(r"outputs\HflipImage.jpg")

# Vertical Flip

v_img = img.transpose(Image.Transpose.FLIP_TOP_BOTTOM)

v_img.show()

#  TO save
# v_img.save(r"outputs\VflipImage.jpg")