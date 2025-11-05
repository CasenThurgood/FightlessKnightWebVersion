import spritesheet
class playerAnimController():
    
    
    def __init__(self,imageSheet, width = 32, height = 32, scale = 3, anim_speed = 0.005, current_frame = 0):
        self.sprite_sheet = spritesheet.SpriteSheet(imageSheet)
        self.width = width
        self.height = height
        self.scale = scale
        self.anim = 0
        self.anim_speed = anim_speed
        

        self.IDLE = 0
        self.RUN = 2
        self.ROLL = 5
        self.HURT = 6
        self.DEATH = 7

        self.BLACK = (0,0,0)

        self.frame = current_frame
    
    def animChange(self, anim, reset = True):
        if reset:
            self.frame = 0
        self.anim = anim


    def nextFrame(self):

        #Idle Animation
        if self.anim == self.IDLE:
            self.frame += self.anim_speed
            if self.frame > 4:
                self.frame = 0
            current_frame = self.sprite_sheet.get_image(int(self.frame), self.IDLE, self.width, self.height, self.scale, self.BLACK)

        #Run Animation
        elif self.anim == self.RUN:
            self.frame += self.anim_speed
            if self.frame <= 8:
                current_frame = self.sprite_sheet.get_image(int(self.frame), self.RUN, self.width, self.height, self.scale, self.BLACK)
            elif self.frame <= 16:
                current_frame = self.sprite_sheet.get_image(int(self.frame)-8, self.RUN+1, self.width, self.height, self.scale, self.BLACK)
            else:
                self.frame = 0
                current_frame = self.sprite_sheet.get_image(int(self.frame), self.RUN, self.width, self.height, self.scale, self.BLACK)
        
        #Roll Animation
        elif self.anim == self.ROLL:
            self.frame += self.anim_speed
            
            if self.frame <= 8:
                current_frame = self.sprite_sheet.get_image(int(self.frame), self.ROLL, self.width, self.height, self.scale, self.BLACK)
            else:
                self.frame = 0
                self.animChange(self.IDLE)
                current_frame = self.sprite_sheet.get_image(int(self.frame), self.IDLE, self.width, self.height, self.scale, self.BLACK)

        #Hurt Animation
        elif self.anim == self.HURT:
            self.frame += self.anim_speed
            if self.frame > 4:
                self.frame = 0
            current_frame = self.sprite_sheet.get_image(int(self.frame), self.HURT, self.scale, self.height, self.scale, self.BLACK)
        
        #Death Animation
        elif self.anim == self.DEATH:
            if self.frame < 3:
                self.frame += self.anim_speed/2
            current_frame = self.sprite_sheet.get_image(int(self.frame), self.DEATH, self.scale, self.height, self.scale, self.BLACK)


        return current_frame


        