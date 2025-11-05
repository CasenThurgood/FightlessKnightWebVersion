class Tile():
    def __init__(self, image, width, height, has_collision, x,y):
        self.image = image
        self.width = width
        self.height = height
        self.has_collision = has_collision
        self.x = x * width
        self.y = y * height