import pygame

class SpriteSheet():
    #ConstructorMethod
    def __init__(self, image):
        self.sheet = image
    
    #methods
    def get_image(self, frame, anim, width, height, scale, color, remove_background = True):
        
        #Get a single frame of the spritesheet
        image = pygame.Surface((width,height)).convert_alpha()
        image.blit(self.sheet, (0,0), ((frame * width), (anim*height), width, height))
        
        #Scale up the image
        image = pygame.transform.scale(image, (width*scale, height * scale))
        
        #Remove the background of the surface
        if remove_background:
            image.set_colorkey(color)

        return image
