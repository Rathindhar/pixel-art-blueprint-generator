from PIL import Image

img = Image.open(r"Images\sampleImage.jpg")
r_img = img.copy()

while(1):
    print(''' 
    1. Resize
    2. Rotate
    3. Flip
    4. Crop
    5. Convert to Grayscale
    6. Save
    press anthing else to break
''')
    ch = int(input("Enter our choice:"))
    if(ch == 1):
        x = int(input("Enter x value:"))
        y = int(input("Enter y value:"))
        r_img = r_img.resize((x,y))

    elif(ch==2):
        a = int(input("Enter angle to rotate:"))
        r_img = r_img.rotate(a, expand=True)

    elif(ch == 3):
        while(1):
            print('''
            1. Flip Top to Bottom
            2. Flip Left To Right
            Enter our choice
            ''')
            c = int(input())
            if(c ==1 ):
                r_img= r_img.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
                break
            elif(c == 2):
                r_img= r_img.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
                break
            else : 
                break
    elif(ch == 4):
        a = int(input("Enter left value:"))
        b = int(input("Enter top value:"))
        c = int(input("Enter right value:"))
        d = int(input("Enter bottom value:"))
        r_img = r_img.crop((a,b,c,d))
    elif(ch == 5):
        r_img = r_img.convert("L")
    elif(ch == 6):
        r_img.save(r"outputs\final_img.jpg")
        print("Image saved successfully!!!!!")
        r_img.show()
        break
    else:
        break
