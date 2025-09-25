import pygame

import constants
import platforms

class Level():
    """ This is a generic super-class used to define a level.
        Create a child class for each level with level-specific
        info. """

    # Lists of sprites used in all levels. Add or remove
    # lists as needed for your game. """
    platform_list = None
    enemy_list = None

    # Background image
    background = None

    # How far this world has been scrolled left/right
    world_shift = 0
    level_limit = -1000

    def __init__(self, player):
        """ Constructor. Pass in a handle to player. Needed for when moving platforms
            collide with the player. """
        self.platform_list = pygame.sprite.Group()
        self.enemy_list = pygame.sprite.Group()
        self.player = player

    # Update everythign on this level
    def update(self):
        """ Update everything in this level."""
        self.platform_list.update()
        self.enemy_list.update()

    def draw(self, screen):
        """ Draw everything on this level. """

        # Draw the background
        # We don't shift the background as much as the sprites are shifted
        # to give a feeling of depth.
        screen.fill(constants.BLUE)
        screen.blit(self.background,(self.world_shift // 3,0))

        # Draw all the sprite lists that we have
        self.platform_list.draw(screen)
        self.enemy_list.draw(screen)

    def shift_world(self, shift_x):
        """ When the user moves left/right and we need to scroll everything: """

        # Keep track of the shift amount
        self.world_shift += shift_x

        # Go through all the sprite lists and shift
        for platform in self.platform_list:
            platform.rect.x += shift_x

        for enemy in self.enemy_list:
            enemy.rect.x += shift_x

# Create platforms for the level
class Level_01(Level):
    """ Definition for level 1. """

    def __init__(self, player):
        """ Create level 1. """

        # Call the parent constructor
        Level.__init__(self, player)

        self.background = pygame.image.load("spritesheet_example\prueba fondo 5.png").convert()
        self.background.set_colorkey(constants.WHITE)
        self.level_limit = -1600  #-1600

        # Array with type of platform, and x, y location of the platform.
        level = [ [platforms.GRASS_LEFT, 500, 500],
                  [platforms.GRASS_MIDDLE, 570, 500],
                  [platforms.GRASS_RIGHT, 640, 500],
                  [platforms.GRASS_LEFT, 800, 400],
                  [platforms.GRASS_MIDDLE, 870, 400],
                  [platforms.GRASS_RIGHT, 940, 400],

                  
                  [platforms.STONE_PLATFORM_LEFT, 1120, 280],
                  [platforms.STONE_PLATFORM_MIDDLE, 1190, 280],
                  [platforms.STONE_PLATFORM_RIGHT, 1260, 280],

                  [platforms.HIGH_GRASS,1280,450],

                  [platforms.GRASS_LEFT, 1400, 500],
                  [platforms.GRASS_MIDDLE, 1470, 500],
                  [platforms.GRASS_RIGHT, 1540, 500],

                 
#editando
                [platforms.GRASS_LEFT, 1650, 400],
                  [platforms.GRASS_MIDDLE, 1720, 400],
                  [platforms.GRASS_RIGHT, 1790, 400],

#-------------- 
                  [platforms.GRASS_LEFT, 1800, 200],
                  [platforms.GRASS_MIDDLE, 1870, 200],
                  [platforms.GRASS_RIGHT, 1940, 200],

                  [platforms.HIGH_GRASS,2000,450],

                [platforms.GRASS_LEFT, 2100, 400],
                [platforms.GRASS_MIDDLE, 2170, 400],
                [platforms.GRASS_RIGHT, 2240, 400],

                [platforms.EXIT_SIGN, 2700, 530]

                  ]


        # Go through the array above and add platforms
        for platform in level:
            block = platforms.Platform(platform[0])
            block.rect.x = platform[1]
            block.rect.y = platform[2]
            block.player = self.player
            self.platform_list.add(block)

        # Add a custom moving platform
        block = platforms.MovingPlatform(platforms.STONE_PLATFORM_MIDDLE)
        block.rect.x = 1350
        block.rect.y = 280
        block.boundary_left = 1350
        block.boundary_right = 1600
        block.change_x = 1
        block.player = self.player
        block.level = self
        self.platform_list.add(block)


# Create platforms for the level
class Level_02(Level):
    """ Definition for level 2. """

    def __init__(self, player):
        """ Create level 1. """

        # Call the parent constructor
        Level.__init__(self, player)

        self.background = pygame.image.load("spritesheet_example\\nivel 2.png").convert()
        self.background.set_colorkey(constants.WHITE)
        self.level_limit = -1600

        # Array with type of platform, and x, y location of the platform.
        level = [ [platforms.STONE_PLATFORM_LEFT, 500, 500],
                  [platforms.STONE_PLATFORM_MIDDLE, 570, 500],
                  [platforms.STONE_PLATFORM_RIGHT, 640, 500],

                  [platforms.HIGH_GRASS,10,450],


                  [platforms.GRASS_LEFT, 800, 400],
                  [platforms.GRASS_MIDDLE, 870, 400],
                  [platforms.GRASS_RIGHT, 940, 400],

                [platforms.HIGH_GRASS,1280,450],

                  #[platforms.STONE_PLATFORM_LEFT, 1120, 280],
                  [platforms.STONE_PLATFORM_MIDDLE, 1190, 280],
                  #[platforms.STONE_PLATFORM_RIGHT, 1260, 280],

                  #[platforms.HIGH_GRASS,1600,450],

                  [platforms.GRASS_LEFT, 1850, 400],
                  [platforms.GRASS_MIDDLE, 1920, 400],
                  [platforms.GRASS_RIGHT, 1990, 400],

                  [platforms.HIGH_GRASS,2050,450],

                  [platforms.GRASS_LEFT, 2100, 300],
                  [platforms.GRASS_MIDDLE, 2170, 300],
                  [platforms.GRASS_RIGHT, 2240, 300],
                  
                    [platforms.STONE_PLATFORM_LEFT, 2420, 450],
                  [platforms.STONE_PLATFORM_MIDDLE, 2490, 450],
                  [platforms.STONE_PLATFORM_RIGHT, 2560, 450],

                  [platforms.EXIT_SIGN, 2700, 530]
                  ]


        # Go through the array above and add platforms
        for platform in level:
            block = platforms.Platform(platform[0])
            block.rect.x = platform[1]
            block.rect.y = platform[2]
            block.player = self.player
            self.platform_list.add(block)

        # Add a custom moving platform
        block = platforms.MovingPlatform(platforms.STONE_PLATFORM_MIDDLE)
        block.rect.x = 1500
        block.rect.y = 300
        block.boundary_top = 100
        block.boundary_bottom = 550
        block.change_y = -1
        block.player = self.player
        block.level = self
        self.platform_list.add(block)
