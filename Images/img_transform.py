import arcade
from PIL import Image

def loadImage(imagePath):
    image = Image.open(imagePath)
    image.load()
    return image.convert("RGBA")

def createTexture(image, textureName):
    image = image.convert("RGBA")
    return arcade.Texture(name=textureName, image=image)

def scaleImage(currentScale, scaleFactor):
    return currentScale * scaleFactor

def rotateImage(currentAngle,rotationAmount):
    newAngle = currentAngle + rotationAmount
    return newAngle % 360

def flipHorizontal(imageSprite, value):
    imageSprite.scale_x *= value

def flipVertical(imageSprite, value):
    imageSprite.scale_y *= value

def resizeImage(image, newWidth, newHeight):
    resizedImage = image.resize((newWidth, newHeight), Image.Resampling.LANCZOS)
    return resizedImage

def cropImage(image):
    croppedImage = image.crop((50, 50, 250, 250))
    return croppedImage