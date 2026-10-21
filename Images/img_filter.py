from PIL import ImageFilter
from PIL import ImageOps

import img_transform

def applyBlur(image):
    blurredImage = image.filter(ImageFilter.GaussianBlur(radius=5))

    return img_transform.createTexture(blurredImage, "blurredImage")

def sharpenImage(image):
    sharpenedImage = image.filter(ImageFilter.SHARPEN)

    return img_transform.createTexture(sharpenedImage, "sharpenedImage")

def findEdges(image):
    edgeImage = image.filter(ImageFilter.FIND_EDGES)

    return img_transform.createTexture(edgeImage, "edgeImage")

def invertImage(image):
    rgbImage = image.convert("RGB")
    invertedImage = ImageOps.invert(rgbImage)

    return img_transform.createTexture(invertedImage,"invertedImage")