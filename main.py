# /// script
# dependencies = [
# "pygame-ce",
# "numpy"
# ]
#

#--Libraries and Classes--#
import pygame,sys, AnimController as AnimController, spritesheet, tile, tilemap

#Web Browser Stuff
import asyncio



pygame.init()

async def main():
    #Window
    SCREEN_WIDTH, SCREEN_HEIGHT = 960, 480
    window = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SCALED)
    pygame.display.set_caption("Fightless Knight")

    #FPS limit
    clock = pygame.time.Clock()
    fps = 60

    #Spritesheets
    knight_sprite_sheet = pygame.image.load("assets\knight.png").convert_alpha()
    world_tileset_sheet = pygame.image.load("assets\world_tileset.png").convert_alpha()

    #Colors
    BG = (50,50,50)
    BLACK = (0,0,0)
    RED = (255,0,0)
    ORANGE = (255,165,0)
    GRAY = (150,150,150)
    SKY_BLUE = (37,150,209)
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

    tile_offset_x = 0
    real_offset_x = 0

    #Player Gravity Variables
    GRAVITY = (0.8/3) * player_scale
    player_velocity_y = 0
    jump_strength = 4 * player_scale
    #jump_strength = 8 * player_scale
    fox_time = 0
    max_fox_time = 40

    tile_screen_width = 20
    tile_screen_height = 10

    tile_frame = 0
    max_tile_frame = 3



    #Player Animation Controller Class
    frame = 0
    anim_speed = 0.15
    playerAnimController = AnimController.playerAnimController(knight_sprite_sheet, 32, 32, player_scale, anim_speed)
    sheet = spritesheet.SpriteSheet(world_tileset_sheet)
    #Each frame of the knight is 32x32

    #Testing

    map = tilemap.TileMap(world_tileset_sheet, 16, 16, player_scale, SCREEN_WIDTH, SCREEN_HEIGHT)

    #Collision Checking Tiles, defaulted to 0,0 on the map (top left corner)
    DEFAULT_TILE = map.default_tile #The Default Tile is just a blank, with no collision

    aboveTile = DEFAULT_TILE
    bufferAboveTile = DEFAULT_TILE

    belowTile = DEFAULT_TILE
    bufferBelowTile = DEFAULT_TILE

    leftTile = DEFAULT_TILE
    rightTile = DEFAULT_TILE

    #The corner collision tiles
    cornerTiles = [DEFAULT_TILE, DEFAULT_TILE, DEFAULT_TILE, DEFAULT_TILE]
    TOP_LEFT = 0
    TOP_RIGHT = 1
    BOTTOM_RIGHT = 2
    BOTTOM_LEFT = 3

    debug_mode = False
    triggered = False


    toggle = False


    #--Game Loop--#
    while True:
        #update background
        window.fill(SKY_BLUE)
        
        #Get the next frame of the player animation
        current_frame = playerAnimController.nextFrame()
        current_frame = pygame.transform.flip(current_frame, not facingRight, False) #Flips the image if facing left

        #Creates the actual player hitbox since the entire image is bigger than the actual knight model
        player_hit_box = pygame.Rect(playerx+(10*player_scale), playery + 32/3 * player_scale + 3*player_scale, player_width, 15*player_scale)
        
        #Prints the entire world map to the screen
        for i in range(tile_screen_height):
            for j in range(tile_screen_width):
                window.blit(map.map[i][j + tile_screen_width * tile_frame].image, (map.map[i][j + tile_screen_width * tile_frame].x-(SCREEN_WIDTH*tile_frame), map.map[i][j + tile_screen_width * tile_frame].y))
    
        #Draw other images to screen
        window.blit(current_frame, (playerx,playery))

        #Debug mode 
        if debug_mode:    
            pygame.draw.rect(window, (RED), player_hit_box,2)

            pygame.draw.rect(window, (ORANGE), pygame.Rect(aboveTile.x-real_offset_x, aboveTile.y, aboveTile.width, aboveTile.height),2)
            pygame.draw.rect(window, (GRAY), pygame.Rect(bufferAboveTile.x-real_offset_x, bufferAboveTile.y, bufferAboveTile.width, bufferAboveTile.height),2)

            pygame.draw.rect(window, (ORANGE), pygame.Rect(belowTile.x-real_offset_x, belowTile.y, belowTile.width, belowTile.height),2)
            pygame.draw.rect(window, (GRAY), pygame.Rect(bufferBelowTile.x-real_offset_x, bufferBelowTile.y, bufferBelowTile.width, bufferBelowTile.height),2)

            pygame.draw.rect(window, (BLACK), pygame.Rect(leftTile.x-real_offset_x, leftTile.y, leftTile.width, leftTile.height),2)
            pygame.draw.rect(window, (BLACK), pygame.Rect(rightTile.x-real_offset_x, rightTile.y, rightTile.width, rightTile.height),2)

            for item in cornerTiles:
                pygame.draw.rect(window, (255,255,255), pygame.Rect(item.x-real_offset_x, item.y, item.width, item.height),2)
        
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


        #Player position update
        player_tile_x = round(player_hit_box.x/16/player_scale)
        player_tile_y = round(player_hit_box.y/16/player_scale)

        buffer_tile_x = int(player_hit_box.x/16/player_scale)
        buffer_tile_y = int(player_hit_box.y/16/player_scale)

        # buffer_tile_x checks the tile on the right if the player is stood between 2 tiles
        # player_tile_x checks the tile on the left if the player is stood between 2 tiles

        #However if your colliding with a wall that means the player is not between 2 tiles, so it is the same as player_tile_x

        #aboveTile is the tile directly about the player's head (tile on right if between 2 tiles)
        #bufferAboveTile is the tile on the left if the player is between 2 tiles
        #Collision Tiles Update

        tile_offset_x = tile_frame * tile_screen_width
        real_offset_x = tile_frame * SCREEN_WIDTH

        if player_tile_y > 0:
            aboveTile = map.map[player_tile_y-1][player_tile_x + tile_offset_x]
        else:
            aboveTile = DEFAULT_TILE
        
        if player_hit_box.x+2 < aboveTile.x and player_tile_y > 0:
            bufferAboveTile = map.map[player_tile_y-1][buffer_tile_x + tile_offset_x]
        else:
            bufferAboveTile = aboveTile

        if player_tile_y < len(map.map)-1:
            belowTile = map.map[player_tile_y+1][player_tile_x + tile_offset_x]
        else:
            belowTile = DEFAULT_TILE

        if player_hit_box.x+2 < belowTile.x:
            bufferBelowTile = map.map[player_tile_y+1][buffer_tile_x + tile_offset_x]
        else:
            bufferBelowTile = belowTile

        if player_tile_x > 0:
            if player_tile_y > 0:
                cornerTiles[TOP_LEFT] = map.map[player_tile_y-1][player_tile_x-1 + tile_frame*tile_screen_width]
            else:
                cornerTiles[TOP_LEFT] = DEFAULT_TILE
            
            if player_tile_y < len(map.map)-1:
                cornerTiles[BOTTOM_LEFT] = map.map[player_tile_y+1][player_tile_x-1 + tile_frame*tile_screen_width]
            else:
                cornerTiles[BOTTOM_LEFT] = DEFAULT_TILE
        
        if player_tile_x +tile_offset_x< len(map.map[0])-1:
            if player_tile_y > 0:
                cornerTiles[TOP_RIGHT] = map.map[player_tile_y-1][player_tile_x+1 + tile_offset_x]
            else:
                cornerTiles[TOP_RIGHT] = DEFAULT_TILE
            
            if player_tile_y < len(map.map)-1:
                cornerTiles[BOTTOM_RIGHT] = map.map[player_tile_y+1][player_tile_x+1 + tile_offset_x]
            else:
                cornerTiles[BOTTOM_RIGHT] = DEFAULT_TILE

        if player_tile_x > 0 and player_tile_y > 0:
            leftTile = map.map[player_tile_y][player_tile_x-1 + tile_offset_x]
        else:
            leftTile = DEFAULT_TILE

        if player_tile_x + tile_offset_x < len(map.map[0])-1 and player_tile_y > 0:
            rightTile = map.map[player_tile_y][player_tile_x+1 + tile_offset_x]
        else:
            rightTile = DEFAULT_TILE
        
        
        keys = pygame.key.get_pressed()
        #Player Movement
        if keys[pygame.K_RIGHT] and player_hit_box.right < window.width:
            if not(rightTile.has_collision and player_hit_box.x + player_width + real_offset_x >= rightTile.x):
                #Checks the tiles on the bottom right and top right to make sure the player doesn't phase into the
                if cornerTiles[TOP_RIGHT].has_collision:
                    if not(player_velocity_y < 0 and player_hit_box.x +player_hit_box.width +real_offset_x > cornerTiles[TOP_RIGHT].x and player_hit_box.y < cornerTiles[TOP_RIGHT].y + cornerTiles[TOP_RIGHT].height):
                        playerx+=1.5*player_scale
                elif cornerTiles[BOTTOM_RIGHT].has_collision:
                    if not(player_velocity_y != 0 and player_hit_box.x + player_hit_box.width +real_offset_x > cornerTiles[BOTTOM_RIGHT].x and player_hit_box.y + player_hit_box.height > cornerTiles[BOTTOM_RIGHT].y):
                        playerx+=1.5*player_scale
                
                #Going here means the bottom right and top right tiles don't have collision, so we won't phase into anything
                else: 
                    playerx+=1.5*player_scale

            if player_hit_box.right >= window.width-player_scale-2:
                if tile_frame < max_tile_frame:
                    tile_frame += 1
                    playerx = -(10*player_scale)

        if keys[pygame.K_LEFT] and player_hit_box.x > 0:
            if not(leftTile.has_collision and player_hit_box.x + real_offset_x <= leftTile.x + leftTile.width):
                if cornerTiles[TOP_LEFT].has_collision:
                    if not(player_velocity_y < 0 and player_hit_box.x + real_offset_x < cornerTiles[TOP_LEFT].x + cornerTiles[TOP_LEFT].width and player_hit_box.y < cornerTiles[TOP_LEFT].y + cornerTiles[TOP_LEFT].height):
                        playerx-=1.5*player_scale
                elif cornerTiles[BOTTOM_LEFT].has_collision:
                    if not(player_velocity_y != 0 and player_hit_box.x + real_offset_x < cornerTiles[BOTTOM_LEFT].x + cornerTiles[TOP_LEFT].width and player_hit_box.y + player_hit_box.height > cornerTiles[BOTTOM_LEFT].y):
                        playerx-=1.5*player_scale
                else:
                    playerx-=1.5*player_scale
        
            if player_hit_box.x <= 0 + player_scale+1:
                if tile_frame > 0:
                    tile_frame-=1
                    playerx = window.width-(10*player_scale)

        if keys[pygame.K_UP] and not aboveTile.has_collision and not bufferAboveTile.has_collision:
            if grounded:
                if fox_time > 0:
                    player_velocity_y -= (jump_strength + abs(player_velocity_y))
                    grounded = False
                else:
                    player_velocity_y -= jump_strength
                    grounded = False

        #Debug mode keys 
        if keys[pygame.K_d] and not triggered:
            debug_mode = not debug_mode
            triggered = True
        if not keys[pygame.K_d]:
            triggered = False

        if keys[pygame.K_f] and not toggle:
            toggle = True
            fps += 10
            if fps > 60:
                fps = 10   
        if not keys[pygame.K_f]:
            toggle = False

        #Keeps the player in the window bounds
        if playerx + 22*player_scale > window.width:
            playerx = window.width - 22*player_scale

        #Bonks your head when you attempt to jump underneath a tile
        if (aboveTile.has_collision or bufferAboveTile.has_collision) and (player_hit_box.y < aboveTile.y + aboveTile.height or player_hit_box.y < bufferAboveTile.y + bufferAboveTile.height) and player_velocity_y < 0:
            player_velocity_y = 0
        
        #Gravity
        player_velocity_y += GRAVITY
        playery += player_velocity_y
        

        #Prevents you from falling through the floor         
        if player_tile_x + tile_offset_x < len(map.map[0]) and player_tile_y < len(map.map):
            if belowTile.has_collision:
                if playery + (28*player_scale) >= belowTile.y:
                    if player_hit_box.x + player_hit_box.width + real_offset_x >= belowTile.x and player_hit_box.x + real_offset_x< belowTile.x + belowTile.width:
                        if player_hit_box.y + player_hit_box.height < belowTile.y + belowTile.height/4:
                            playery = belowTile.y - (28*player_scale)
                            player_velocity_y = 0
                            grounded = True
            
            elif bufferBelowTile.has_collision:
                if playery + (28*player_scale) >= bufferBelowTile.y:
                    if player_hit_box.x + player_hit_box.width + real_offset_x >= bufferBelowTile.x and player_hit_box.x + real_offset_x < bufferBelowTile.x + bufferBelowTile.width:
                        if player_hit_box.y + player_hit_box.height < bufferBelowTile.y + bufferBelowTile.height/4:
                            playery = bufferBelowTile.y - (28*player_scale)
                            player_velocity_y = 0
                            grounded = True
            
            else:
                if playery + (28*player_scale) >= window.height:
                    playery = 0#window.height - (28*player_scale)
                    player_velocity_y = 0
                    grounded = True
                else:
                    if fox_time >= max_fox_time:
                        grounded = False
                        fox_time = 0
                    else:
                        fox_time += 1
        else:
            if playery + (28*player_scale) >= window.height:
                playery = window.height - (28*player_scale)
                player_velocity_y = 0
                grounded = True

        pygame.display.flip()
        clock.tick(fps)

        await asyncio.sleep(0)

asyncio.run( main() )