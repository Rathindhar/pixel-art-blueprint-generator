from PIL import Image
img = Image.open(r"Images\sampleImage.jpg")

# To open the image
# img.show()

#img = img.resize((800, 600))
#img.save("resized.jpg")
#To get the mode of the image
print("Image mode:",img.mode)

#To get the size of the image
print("Image size:",img.size)
print("Image Width:",img.width)
print("Image Heigth:",img.height)

#To get the format of the image
print("Image format:",img.format)



# #Rotating an image using rotate
# angle = 90
# r_mg = img.rotate(angle)
# r_mg.save("new.jpg")s