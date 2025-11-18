import tile, spritesheet, random

class TileMap():
    def __init__(self, tilesheet, width, height, scale, screen_width, screen_height):
        sheet = spritesheet.SpriteSheet(tilesheet)


        #self.map = [[tile.Tile(sheet.get_image(16,16,width,height,scale, (0,0,0)),width*scale,height*scale,True,x,y) for x in range(int(screen_width/width/scale))] for y in range(int(screen_height/height/scale))]
        self.map = [[tile.Tile(sheet.get_image(16,16,width,height,scale, (0,0,0)),width*scale,height*scale,True,x,y) for x in range(80)] for y in range(20)]

        self.default_tile = tile.Tile(sheet.get_image(16,16,width,height,scale, (0,0,0)), width*scale,height*scale,False,0,0)
        # for y in range(int(screen_height/height/scale)):
        #     for x in range(int(screen_width/width/scale)):
        #         if y == 8:
        #             self.map[y][x] = (tile.Tile(sheet.get_image(0,0,width,height,scale, (0,0,0)),width*scale,height*scale,True,x,y))
        #         elif y == 9:
        #             self.map[y][x] = (tile.Tile(sheet.get_image(0,1,width,height,scale, (0,0,0)),width*scale,height*scale,True,x,y))
                
        #         elif x == 4 and y == 5 or x==6 and y==6 or x==8 and y == 7 or x==7 and y == 4 or x==9 and y==6:
        #             self.map[y][x] = (tile.Tile(sheet.get_image(0,1,width,height,scale, (0,0,0)),width*scale,height*scale,True,x,y))
        #         else:
        #             self.map[y][x] = (tile.Tile(sheet.get_image(0,11,width,height,scale, (0,0,0)),width*scale,height*scale,False,x,y))


        self.world=[
            [" "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "],
            [" "," "," "," "," "," "," "," "," ","g"," "," "," ","g"," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," ","g","g"," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," ","g","g"," "," ","g","g"," "," "," "," "," "," "," "," "," "," "," "],
            [" "," "," "," "," "," ","g"," "," "," "," "," "," "," "," "," ","g"," "," ","g"," "," "," ","g"," "," "," "," "," "," "," ","g","g"," "," "," "," "," "," "," "," ","g"," "," "," "," "," "," "," ","g","g"," "," "," ","g"," ","g"," "," ","g","g"," "," "," "," ","g"," "," "," "," ","g","g"," "," "," "," "," "," "," "," "],
            [" "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," ","g"," "," "," ","g","g"," "," "," "," "," "," "," ","g","g"," "," "," "," "," "," "," ","g"," "," ","g","g"," "," "," "," ","g"," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," ","g","g"," "," "," "," "," "],
            [" "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," ","g"," "," "," "," "," "," "," "," "," "," ","g","g"," "," "," ","g"," "," "," "," "," "," "," "," "," "," ","g","g"," "," "," "," "," "," "," "," ","g","g","g"," "," "," "," ","g","u","u","g","g","g","g","g"],
            [" "," "," "," "," "," "," "," "," ","g","g","g"," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," ","g","g","g"," "," ","g","u","u","g"," "," "," "," "," "," "," "," "," "," "," ","g","g","u","u","g"," "," "," "," "," ","g","g","u","u","u","g"," "," ","g","u","u","u","u","u","u","u","u"],
            [" "," "," "," "," "," ","g","g","g","u","u","u","g"," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," "," ","g","g","u","u","u","g","g","u","u","u","u","g","g"," "," "," "," "," ","g","g","g","g","u","u","u","u","u","g","g","g","g","g","u","u","u","u","u","u","g","g","u","u","u","u","u","u","u","u","u"],
            [" "," "," "," "," ","g","u","u","u","u","u","u","u","g"," "," "," "," "," "," "," "," ","g","g"," "," "," "," "," "," ","g","u","u","u","u","u","u","u","u","u","u","u","u","u","g"," "," "," ","g","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u"],
            ["g","g","g","g","g","u","u","u","u","u","u","u","u","u","g","g","g","g","g","g","g","g","u","u","g","g"," "," "," ","g","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","g","g","g","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u"],
            ["u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","g","g","g","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u","u"]
        ]

        for y in range(len(self.map)):
            for x in range(len(self.world[0])):
                if y < len(self.world) and x < len(self.world[0]):
                    if self.world[y][x] == " ":
                        self.map[y][x] = (tile.Tile(sheet.get_image(0,11,width,height,scale, (0,0,0)),width*scale,height*scale,False,x,y))
                    elif self.world[y][x] == "u":
                        self.map[y][x] = (tile.Tile(sheet.get_image(0,1,width,height,scale, (0,0,0)),width*scale,height*scale,True,x,y))
                    elif self.world[y][x] == "g":
                        self.map[y][x] = (tile.Tile(sheet.get_image(0,0,width,height,scale, (0,0,0)),width*scale,height*scale,True,x,y))

