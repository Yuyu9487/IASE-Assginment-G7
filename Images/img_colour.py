from PIL import Image
from PIL import ImageEnhance

import img_transform

def convertToRGB(image):
    rgbImage = image.convert("RGB")
    return img_transform.createTexture(rgbImage,"rgbImage")

def convertToRGBA(image):
    rgbaImage = image.convert("RGBA")
    return img_transform.createTexture(rgbaImage,"rgbaImage")

def convertToGrayscale(image):
    grayImage = image.convert("L")
    return img_transform.createTexture( grayImage,"grayImage")

def adjustBrightness(image, brightnessFactor):
    enhancer = ImageEnhance.Brightness(image)
    adjustedImage = enhancer.enhance( brightnessFactor)
    return img_transform.createTexture(adjustedImage, "brightnessImage")

def adjustContrast(image,contrastFactor):
    enhancer = ImageEnhance.Contrast(image)
    adjustedImage = enhancer.enhance(contrastFactor )
    return img_transform.createTexture(adjustedImage,"contrastImage")

def tintImage(image, tintColor):
    rgbaImage = image.convert("RGBA")

    tintLayer = Image.new("RGBA",rgbaImage.size,tintColor)

    tintedImage = Image.blend( rgbaImage, tintLayer, 0.35)

    return img_transform.createTexture(tintedImage,"tintedImage")