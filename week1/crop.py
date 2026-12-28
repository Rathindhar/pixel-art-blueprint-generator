from PIL import Image
img = Image.open(r"Images\sampleImage.jpg")

r_img = img.crop((100, 50, 400, 300))

# r_img.show()

#  TO save
# r_img.save(r"outputs\CroppedImage.jpg")


#  Crop center of a image
w, h = img.size

cropped_img = img.crop((
    w // 4,
    h // 4,
    3 * w // 4,
    3 * h // 4
))

cropped_img.show()