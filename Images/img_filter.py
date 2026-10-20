from PIL import ImageFilter
from PIL import ImageOps

import img_transform

def applyBlur(imagePath):
    image = img_transform.loadImage(imagePath)
    blurredImage = image.filter( 
        ImageFilter.GaussianBlur( radius=5) )

    return img_transform.createTexture( blurredImage, "blurredImage")

def sharpenImage(imagePath):
    image = img_transform.loadImage(imagePath)
    sharpenedImage = image.filter( ImageFilter.SHARPEN )

    return img_transform.createTexture( sharpenedImage,  "sharpenedImage" )

def findEdges(imagePath):
    image = img_transform.loadImage(imagePath)
    edgeImage = image.filter( ImageFilter.FIND_EDGES )

    return img_transform.createTexture( edgeImage, "edgeImage"  )

def invertImage(imagePath):
    image = img_transform.loadImage(imagePath)
    rgbImage = image.convert("RGB")
    invertedImage = ImageOps.invert(rgbImage)

    return img_transform.createTexture( invertedImage,"invertedImage" )