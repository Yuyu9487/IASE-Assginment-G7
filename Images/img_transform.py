import arcade
from PIL import Image

def loadImage(imagePath):
    return Image.open(imagePath)

def createTexture(image, textureName):
    image = image.convert("RGBA")
    return arcade.Texture(name=textureName, image=image)

def scaleImage(currentScale, scaleFactor):
    return currentScale * scaleFactor

def rotateImage( currentAngle,rotationAmount):
    newAngle = currentAngle + rotationAmount
    return newAngle % 360

def flipHorizontal(imageSprite):
    imageSprite.scale_x *= -1

def flipVertical(imageSprite):
    imageSprite.scale_y *= -1

def resizeImage(imagePath, newWidth,newHeight):
    image = loadImage(imagePath)
    resizedImage = image.resize((newWidth, newHeight), Image.Resampling.LANCZOS)
    return createTexture( resizedImage, "resizedImage")

def cropImage(imagePath):
    image = loadImage(imagePath)
    croppedImage = image.crop((50, 50, 250, 250))
    return createTexture(croppedImage, "croppedImage")