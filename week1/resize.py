from PIL import Image
img = Image.open(r"Images\sampleImage.jpg")

r_img = img.resize((2140,2140))

r_img.show()

#  TO save
# r_img.save(r"outputs\ResizedImage.jpg")