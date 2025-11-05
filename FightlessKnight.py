#--Libraries and Classes--#
import pygame,sys, AnimController, spritesheet, tile, tilemap

pygame.init()

#Window
SCREEN_WIDTH, SCREEN_HEIGHT = 960, 480
window = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.RESIZABLE)
pygame.display.set_caption("SpriteSheets")

#FPS limit
clock = pygame.time.Clock()
FPS = 60

#Spritesheets
knight_sprite_sheet = pygame.image.load("knight.png").convert_alpha()
world_tileset_sheet = pygame.image.load("world_tileset.png").convert_alpha()

#Colors
BG = (50,50,50)
BLACK = (0,0,0)
RED = (255,0,0)
#sprite_sheet = spritesheet.SpriteSheet(knight_sprite_sheet)

#current_frame = sprite_sheet.get_image(frame, 6, 32, 32, 3, BLACK)

#--Player Variables--#
playerx = 0
playery = 0
player_tile_x = 0
player_tile_y = 0
buffer_tile_x = 0


player_hit_box = pygame.Rect(0,0,0,0)
player_scale = 3
player_width = 12 * player_scale
facingRight = True
grounded = False

#Player Y Variables
GRAVITY = (0.8/3) * player_scale
player_velocity_y = 0
jump_strength = 5*player_scale


#Player Animation Controller Class
frame = 0
anim_speed = 0.15
playerAnimController = AnimController.playerAnimController(knight_sprite_sheet, 32, 32, player_scale, anim_speed)
sheet = spritesheet.SpriteSheet(world_tileset_sheet)
#Each frame of the knight is 32x32

#Testing

map = tilemap.TileMap(world_tileset_sheet, 16, 16, player_scale, SCREEN_WIDTH, SCREEN_HEIGHT)

#Collision Checking Tiles, defaulted to 0,0 on the map (top left corner)
DEFAULT_TILE = map.map[0][0]


aboveTile = DEFAULT_TILE
bufferAboveTile = DEFAULT_TILE

belowTile = DEFAULT_TILE
bufferBelowTile = DEFAULT_TILE

leftTile = DEFAULT_TILE
rightTile = DEFAULT_TILE



#tile = tile.Tile(sheet.get_image(0,0,16,16,player_scale, BLACK),16,16,True)

#--Game Loop--#
while True:
    #update background
    window.fill(BG)
    current_frame = playerAnimController.nextFrame()
    #Show frame iamge

    current_frame = pygame.transform.flip(current_frame, not facingRight, False)
    player_hit_box = pygame.Rect(playerx+(10*player_scale), playery + 32/3 * player_scale, player_width, 18*player_scale)
    
    for i in range(len(map.map)):
        for j in range(len(map.map[0])):
            window.blit(map.map[i][j].image, (map.map[i][j].x, map.map[i][j].y))
   
    #Draw images to screen
    pygame.draw.rect(window, (RED), player_hit_box,2)
    window.blit(current_frame, (playerx,playery))

    #Event Handler
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        
        keys = pygame.key.get_pressed()

        #Swap Animations on keypress
        if keys[pygame.K_DOWN]:
            playerAnimController.animChange(playerAnimController.ROLL)
        if keys[pygame.K_UP]:
            playerAnimController.animChange(playerAnimController.IDLE)
        if keys[pygame.K_RIGHT] and not keys[pygame.K_LEFT]:
            facingRight = True
            playerAnimController.animChange(playerAnimController.RUN, False)
        if keys[pygame.K_LEFT] and not keys[pygame.K_RIGHT]:
            facingRight = False
            playerAnimController.animChange(playerAnimController.RUN, False)
        if keys[pygame.K_LEFT] and keys[pygame.K_RIGHT]:
            playerAnimController.animChange(playerAnimController.IDLE)
        #Resets to idle anim after you stop running
        if not keys[pygame.K_RIGHT] and not keys[pygame.K_LEFT] and playerAnimController.anim == playerAnimController.RUN:
            playerAnimController.animChange(playerAnimController.IDLE, False)

    keys = pygame.key.get_pressed()

    player_tile_x = round(player_hit_box.x/16/player_scale)
    player_tile_y = round(player_hit_box.y/16/player_scale)

    buffer_tile_x = int(player_hit_box.x/16/player_scale)
    buffer_tile_y = int(player_hit_box.y/16/player_scale)

    # buffer_tile_x checks the tile on the right if the player is stood between 2 tiles
    # player_tile_x checks the tile on the left if the player is stood between 2 tiles

    #However if your colliding with a wall that means the player is not between 2 tiles, so default o player_tile_x

    #aboveTile is the tile directly about the player's head (tile on right if between 2 tiles)
    #bufferAboveTile is the tile on the left if the player is between 2 tiles
    aboveTile = map.map[player_tile_y-1][player_tile_x]
    bufferAboveTile = map.map[player_tile_y-1][buffer_tile_x]

    if player_tile_x > 0:
        leftTile = map.map[player_tile_y][player_tile_x-1]
    else:
        leftTile = DEFAULT_TILE
    
    if player_tile_x < len(map.map[0]):
        rightTile = map.map[player_tile_y][player_tile_x+1]
    else:
        rightTile = DEFAULT_TILE

    #Player Movement
    if keys[pygame.K_RIGHT] and player_hit_box.right < window.width:
        if not(rightTile.has_collision and player_hit_box.x + player_width>= rightTile.x):
            playerx+=1.5*player_scale
    if keys[pygame.K_LEFT] and player_hit_box.x > 0:
        if not(leftTile.has_collision and player_hit_box.x <= leftTile.x + leftTile.width):
            playerx-=1.5*player_scale

    if keys[pygame.K_UP] and not aboveTile.has_collision and not bufferAboveTile.has_collision:
        if grounded:
            player_velocity_y -= jump_strength
            grounded = False




    #Keeps the player in the window bounds
    if playerx + 22*player_scale > window.width:
        playerx = window.width - 22*player_scale

    #Gravity
    if (aboveTile.has_collision or bufferAboveTile.has_collision) and (playery < aboveTile.y + aboveTile.height/2 or playery < bufferAboveTile.y + bufferAboveTile.height/2) and player_velocity_y < 0:
        player_velocity_y = 0

    player_velocity_y += GRAVITY
    playery += player_velocity_y
    
    #Prevents you from falling below the floor
       
    if player_tile_x < len(map.map[0]) and player_tile_y < len(map.map):
        belowTile = map.map[player_tile_y+1][player_tile_x]
        bufferBelowTile = map.map[player_tile_y+1][buffer_tile_x]
        
        if belowTile.has_collision:
            if playery + (28*player_scale) >= belowTile.y:
                playery = belowTile.y - (28*player_scale)
                player_velocity_y = 0
                grounded = True
        
        elif bufferBelowTile.has_collision:
            if playery + (28*player_scale) >= bufferBelowTile.y:
                playery = bufferBelowTile.y - (28*player_scale)
                player_velocity_y = 0
                grounded = True
        else:
            if playery + (28*player_scale) >= window.height:
                playery = window.height - (28*player_scale)
                player_velocity_y = 0
                grounded = True
    else:
        if playery + (28*player_scale) >= window.height:
            playery = window.height - (28*player_scale)
            player_velocity_y = 0
            grounded = True


    pygame.display.flip()
    clock.tick(FPS)
