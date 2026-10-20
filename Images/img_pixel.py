import arcade
import img_transform

def getPixelValue( imagePath, xPosition, yPosition):
    image = img_transform.loadImage(imagePath)
    rgbImage = image.convert( "RGB")
    return rgbImage.getpixel((xPosition, yPosition) )

def invertPixel(pixelValue):
    redValue = pixelValue[0]
    greenValue = pixelValue[1]
    blueValue = pixelValue[2]

    return ( 255 - redValue,255 - greenValue,255 - blueValue)