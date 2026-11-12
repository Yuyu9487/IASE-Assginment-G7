
import arcade
from Objects.Sound import Sound
from SoundManager import SoundManager

class samWalk:
    def __init__(self, x, y, scale=1.0,speed = 175):
        self.x = x
        self.y = y
        self.scale = scale

        self.speed = speed #moving speed
        self.movingLeft = False
        self.movingRight = False
        self.facingRight = False

        self.walkPlayDelay = 2
        self.frameIndex = 0
        self.frameTimer = 0
        self.frameSpeed = 0.2 #frame changing speed, smaller is faster

        self.isKicking = False
        self.kickFrameIndex = 0
        self.kickTimer = 0
        self.kickFrameSpeed = 0.12

        self.idleTexture = arcade.load_texture(r"Assets\characters\sam\idle.png")

        self.walkTextures = [
            arcade.load_texture(r"Assets\characters\sam\walk2.png"),
            arcade.load_texture(r"Assets\characters\sam\walk3.png"),
            arcade.load_texture(r"Assets\characters\sam\walk4.png"),
            arcade.load_texture(r"Assets\characters\sam\walk6.png"),
            arcade.load_texture(r"Assets\characters\sam\walk7.png")
        ]

        self.kickTextures = [
            arcade.load_texture(r"Assets\characters\sam\kick1.png"),
            arcade.load_texture(r"Assets\characters\sam\kick2.png"),
            arcade.load_texture(r"Assets\characters\sam\kick3.png"),
            arcade.load_texture(r"Assets\characters\sam\kick2.png"),
            arcade.load_texture(r"Assets\characters\sam\kick1.png"),
            arcade.load_texture(r"Assets\characters\sam\idle.png") #so less strange
        ]

        #right textures
        self.idleTextureRight = self.idleTexture.flip_left_right()
        self.walkTexturesRight = []
        for texture in self.walkTextures:
            self.walkTexturesRight.append(texture.flip_left_right())

        self.kickTexturesRight = []
        for texture in self.kickTextures:
            self.kickTexturesRight.append(texture.flip_left_right())

        #initialize
        self.currentTexture = self.idleTexture

    def on_key_press(self, key):
        if key == arcade.key.A:
            self.movingLeft = True

        elif key == arcade.key.D:
            self.movingRight = True

    def on_key_release(self, key):
        if key == arcade.key.A:
            self.movingLeft = False

        elif key == arcade.key.D:
            self.movingRight = False

    def kick(self, targetX):
        if self.isKicking: #skip if already kicking
            return

        if targetX >= self.x: 
            self.facingRight = True
        else:
            self.facingRight = False
        self.isKicking = True
        self.kickFrameIndex = 0
        self.kickTimer = 0
        self.currentTexture = self.kickTextures[0]

    def update(self, delta_time):
        if self.isKicking:
            self.kickTimer += delta_time

            while self.kickTimer >= self.kickFrameSpeed:
                self.kickTimer -= self.kickFrameSpeed
                self.kickFrameIndex += 1

                if self.kickFrameIndex >= len(self.kickTextures): #reset
                    self.isKicking = False
                    self.frameIndex = 0
                    self.frameTimer = 0
                    self.currentTexture = self.idleTexture
                    break

            if self.isKicking:
                self.currentTexture = self.kickTextures[self.kickFrameIndex]
            return

        direction = 0 #idle

        if self.movingLeft:
            direction -= 1

        if self.movingRight:
            direction += 1

        if direction == 0:
            self.currentTexture = self.idleTexture
            self.frameIndex = 0
            self.frameTimer = 0
            return

        #walk
        self.x += direction * self.speed * delta_time
        self.facingRight = direction > 0
        
        #animation
        self.frameTimer += delta_time
        

        if self.frameTimer >= self.frameSpeed:
            self.walkPlayDelay -= 1
            if self.walkPlayDelay <= 0:
                Sound.play(SoundManager.walk)
                self.walkPlayDelay = 2
            self.frameTimer -= self.frameSpeed
            self.frameIndex = (self.frameIndex + 1) % len(self.walkTextures) #wraps around like circular queue
            

        self.currentTexture = self.walkTextures[self.frameIndex]

    def draw(self):
        #Shadow beneath Sam
        arcade.draw_ellipse_filled(
            self.x,
            self.y - (200 * self.scale),
            150 * self.scale,
            30 * self.scale,
            (0, 0, 0, 70)
        )

        #check kicking or not
        if self.isKicking:
            if self.facingRight:
                textures = self.kickTexturesRight
            else:
                textures = self.kickTextures
            texture = textures[self.kickFrameIndex]

        #not kicking
        elif self.facingRight:
            if self.currentTexture == self.idleTexture: #if idle and left, turn right idle
                texture = self.idleTextureRight
            else:
                texture = self.walkTexturesRight[self.frameIndex] #if moving and right, play frame from right
        else:
            texture = self.currentTexture #left idle

        arcade.draw_texture_rect(
            texture,
            arcade.XYWH(
                self.x,
                self.y,
                texture.width * self.scale,
                texture.height * self.scale
            )
        )
