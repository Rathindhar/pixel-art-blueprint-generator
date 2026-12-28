from PIL import Image

img = Image.open(r"Images\sampleImage.jpg")

angle = 90

r_img = img.rotate(angle, expand=True)
r_img.show()

#  TO save
# r_img.save(r"outputs\rotatedImage.jpg")