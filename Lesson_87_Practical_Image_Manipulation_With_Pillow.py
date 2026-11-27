# -------------------------------------------------
# -- Practical => Image Manipulation With Pillow --
# -------------------------------------------------

from PIL import Image

myimage = Image.open(r"D:\diaa.webp")

myimage.show()

mybox = (0, 200, 500, 845)

mynewimage = myimage.crop(mybox)

# mynewimage.show()

myconverted = myimage.convert("L")

myconverted.show()