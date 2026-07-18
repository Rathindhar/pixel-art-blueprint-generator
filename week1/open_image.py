from PIL import Image
img = Image.open("week1\sampleImage.jpg")
#img = img.resize((800, 600))
#img.save("resized.jpg")

#To get the mode of the image
print(img.mode)

#To get the size of the image
print(img.size)

#To get the format of the image
print(img.format)

#Rotating an image using rotate
angle = 90
r_mg = img.rotate(angle)
r_mg.save("new.jpg")