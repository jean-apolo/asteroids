import pygame
from logger import log_state
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from player import Player

def main():
    print("Starting Asteroids with pygame version: %s" %  pygame.version.ver)
    print("Screen width: %s" % SCREEN_WIDTH)
    print("Screen height: %s" % SCREEN_HEIGHT)
    pygame.init()

    updatable = pygame.sprite.Group() # Hold (game) objects that can be updated
    drawable = pygame.sprite.Group() # Hold (game) objects that can be drawn

    Player.containers = (updatable, drawable)

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0

    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)

    while(1):
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        updatable.update(dt) # Update the screen

        # Draw each drawable (game) object on the screen
        for drawable_object in drawable:
            drawable_object.draw(screen)

        pygame.display.flip()
        dt = clock.tick(60)/1000

if __name__ == "__main__":
    main()
