import pygame
import constants
import levels
from player import Player
import sys

# iniciamos el mixer y música al principio (global)
pygame.init()
pygame.mixer.init()
menu_music = None
music_playing = False
click_sonido = None
#****************************************************************************************************************
#cargar sonido de click de los botones.
def cargar_sonido():
    global click_sonido
    click_sonido = pygame.mixer.Sound("spritesheet_example\sound_retro_click.mp3")
#********************************************************************************************************************
def init_menu_music():
    global menu_music, music_playing
    if not music_playing:
        menu_music = pygame.mixer.Sound("spritesheet_example\cancion del menu inicio.mp3")
        menu_music.play(loops=-1)  # -1 para que se repita infinitamente la cancion del menu
        music_playing = True
#**************************************************************************************************************************
def stop_menu_music():
    global music_playing
    if menu_music:
        menu_music.stop()
    music_playing = False
#*****************************************************************************************************************************
def show_finish_screen():
    """Muestra la pantalla de juego terminado"""
    finish_screen = pygame.display.set_mode((800, 600))
    finish_img = pygame.image.load("spritesheet_example\\finishhhhh.png")
    running = True
    
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                pygame.quit()
                return
            if event.type == pygame.MOUSEBUTTONDOWN:
                click_sonido.play()
                running = False
                return True  # Para volver al menú
        
        finish_screen.blit(finish_img, (0, 0))
        pygame.display.flip()
#***********************************************************************************************************************************
def Boton_Info():
    ventana = pygame.display.set_mode((800, 600))
    Img_Informacion = pygame.image.load("spritesheet_example\informacion del juego..png")
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                pygame.quit()
                return
            
            if event.type == pygame.MOUSEBUTTONDOWN:
                x, y = pygame.mouse.get_pos()
                if 603 <= x <= 738 and 36 <= y <= 87:
                    click_sonido.play()
                    return  # Solo retornamos, no llamamos a Boton_Menu() de nuevo para que no se superponga la cancion del menu de incio

        ventana.blit(Img_Informacion, (0, 0))
        pygame.display.flip()
#****************************************************************************************************************************************
def Boton_Menu():
    pygame.init()
    Tamano = (800, 600)
    ventana = pygame.display.set_mode(Tamano)
    ImgMenu = pygame.image.load("spritesheet_example\menu principal.png")
    
    init_menu_music()  # Iniciamos la música solo si no está sonando
    
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                stop_menu_music()
                pygame.quit()
                return
            
            if event.type == pygame.MOUSEBUTTONDOWN:
                x, y = pygame.mouse.get_pos()
                if 77 <= x <= 206 and 302 <= y <= 349:
                    click_sonido.play()
                    stop_menu_music()
                    main()
                elif 77 <= x <= 206 and 398 <= y <= 445:
                    click_sonido.play()
                    Boton_Info()  # Solo llamamos a la función, no usamos return
                elif 77 <= x <= 206 and 493 <= y <= 541:
                    click_sonido.play()
                    stop_menu_music()
                    pygame.quit()
                    sys.exit()
                    
        
        ventana.blit(ImgMenu, (0, 0))
        pygame.display.flip()
#**********************************************************************************************************************************************
def main():
    """ Main Program """
    pygame.init()
    pygame.mixer.init()

    soundtrack = pygame.mixer.Sound("spritesheet_example\soundtrack.mp3")

    soundtrack.play()
    

    # Set the height and width of the screen
    size = [constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT]
    screen = pygame.display.set_mode(size)

    pygame.display.set_caption("Paco's Adventure")

    # Create the player
    player = Player()

    # Create all the levels
    level_list = []
    level_list.append(levels.Level_01(player))
    level_list.append(levels.Level_02(player))

    # Set the current level
    current_level_no = 0
    current_level = level_list[current_level_no]

    active_sprite_list = pygame.sprite.Group()
    player.level = current_level

    player.rect.x = 340
    player.rect.y = constants.SCREEN_HEIGHT - player.rect.height
    active_sprite_list.add(player)

    #Loop until the user clicks the close button.
    done = False

    # Used to manage how fast the screen updates
    clock = pygame.time.Clock()

    # -------- Main Program Loop -----------
    while not done:
        for event in pygame.event.get(): # User did something
            if event.type == pygame.QUIT: # If user clicked close
                done = True # Flag that we are done so we exit this loop

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    player.go_left()
                if event.key == pygame.K_RIGHT:
                    player.go_right()
                if event.key == pygame.K_UP:
                    player.jump()

            if event.type == pygame.KEYUP:
                if event.key == pygame.K_LEFT and player.change_x < 0:
                    player.stop()
                if event.key == pygame.K_RIGHT and player.change_x > 0:
                    player.stop()

        # Update the player.
        active_sprite_list.update()

        # Update items in the level
        current_level.update()

        # If the player gets near the right side, shift the world left (-x)
        if player.rect.x >= 500:
            diff = player.rect.x - 500
            player.rect.x = 500
            current_level.shift_world(-diff)

        # If the player gets near the left side, shift the world right (+x)
        if player.rect.x <= 120:
            diff = 120 - player.rect.x
            player.rect.x = 120
            current_level.shift_world(diff)

        # If the player gets to the end of the level, go to the next level
        current_position = player.rect.x + current_level.world_shift
        if current_position < current_level.level_limit:
            player.rect.x = 120
            if current_level_no < len(level_list)-1:
                current_level_no += 1
                current_level = level_list[current_level_no]
                player.level = current_level

            else:
                # Si no hay más niveles, mostrar pantalla de fin
                soundtrack.stop()  # Detener la música
                show_finish_screen()
                done = True
                break

        current_level.draw(screen)
        active_sprite_list.draw(screen)
        clock.tick(60)
        pygame.display.flip()

    pygame.quit()

#*******************************************************************************************************************************        
if __name__ == "__main__":
    pygame.init()
    pygame.mixer.init()
    cargar_sonido()
    Boton_Menu()
    main()
    
