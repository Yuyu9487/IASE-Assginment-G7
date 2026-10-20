from PIL import Image
from PIL import ImageEnhance

import img_transform

def convertToRGB(imagePath):
    image = img_transform.loadImage(imagePath)
    rgbImage = image.convert("RGB")
    return img_transform.createTexture(rgbImage,"rgbImage")

def convertToRGBA(imagePath):
    image = img_transform.loadImage(imagePath)
    rgbaImage = image.convert("RGBA")
    return img_transform.createTexture(rgbaImage,"rgbaImage")

def convertToGrayscale(imagePath):
    image = img_transform.loadImage(imagePath)
    grayImage = image.convert("L")
    return img_transform.createTexture( grayImage,"grayImage")

def adjustBrightness(imagePath, brightnessFactor):
    image = img_transform.loadImage(imagePath)
    enhancer = ImageEnhance.Brightness(image)
    adjustedImage = enhancer.enhance( brightnessFactor)
    return img_transform.createTexture(adjustedImage, "brightnessImage")

def adjustContrast(imagePath,contrastFactor):
    image = img_transform.loadImage(imagePath)
    enhancer = ImageEnhance.Contrast(image)
    adjustedImage = enhancer.enhance(contrastFactor )
    return img_transform.createTexture(adjustedImage,"contrastImage")

def tintImage(imagePath, tintColor):
    image = img_transform.loadImage(imagePath)
    rgbaImage = image.convert("RGBA")

    tintLayer = Image.new("RGBA",rgbaImage.size,tintColor)

    tintedImage = Image.blend( rgbaImage, tintLayer, 0.35)

    return img_transform.createTexture(tintedImage,"tintedImage")