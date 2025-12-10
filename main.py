import pygame
import sys
from logger import log_state, log_event
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from player import Player
from asteroidfield import AsteroidField
from asteroid import Asteroid
from shot import Shot

def main():
    print("Starting Asteroids with pygame version: %s" %  pygame.version.ver)
    print("Screen width: %s" % SCREEN_WIDTH)
    print("Screen height: %s" % SCREEN_HEIGHT)
    pygame.init()

    updatable = pygame.sprite.Group() # Hold (game) objects that can be updated
    drawable = pygame.sprite.Group() # Hold (game) objects that can be drawn
    asteroids = pygame.sprite.Group() # Hold asteroid (game) objects that can be drawn
    shots = pygame.sprite.Group() # Hold (player) shot (game) objects that can be drawn

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable) # Add asteroid sprite (game) object to asteroids, updatable, & drawable group
    AsteroidField.containers = (updatable,) # Add asteroidfield sprite spawner (game) object to updatable group only
    Shot.containers = (shots, updatable, drawable) # Add Shot class to shots group for spawing shots to destroy asteroids

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0

    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
    asteroid_field = AsteroidField() # Create the asteroid field object

    while(1):
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        updatable.update(dt) # Update the screen

        # If the player collides with an asteroid, they lose the game.
        for asteroid in asteroids:
            if asteroid.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()

            for shot in shots:
                if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    shot.kill()
                    asteroid.split()

        # Draw each drawable (game) object on the screen
        for drawable_object in drawable:
            drawable_object.draw(screen)

        pygame.display.flip()
        dt = clock.tick(60)/1000

if __name__ == "__main__":
    main()
