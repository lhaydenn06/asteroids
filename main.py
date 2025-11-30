import pygame
import sys

from constants import *
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot


def main():
    pygame.init()
    dt = 0
    # create a grouping system to make updating an drawing stuff easier
    clock = pygame.time.Clock()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    
    # define which groups each class fall under
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, updatable, drawable)

    # create important objects to be referenced later
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroidfield = AsteroidField()

    # game loop
    while (True) :
        # start logging events for debugging
        log_state()

        # create the fps in miliseconds. ie. 60 ms
        dt = clock.tick(60) / 1000


        # HANDLE EVENTS

        # terminate program when "X" is clicked
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        

        # UPDATE PHASE

        # updates everything in the updatable group
        updatable.update(dt)


        # RENDER PHASE
        screen.fill("black") # create the screen

        # loop through each asteroid and 1: check player collision, 2: check bullet collision
        for asteroid in asteroids:
            # check player collision
            if player.collides_with(asteroid):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            # check bullet collision
            for shot in shots:
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    shot.kill()
                    asteroid.split()

        # draws everything in the drawable group to the screen
        for obj in drawable:
            obj.draw(screen)
        
        # updates the entire screen 
        # (pygame.display.update can be used to update only portions of the screen)
        pygame.display.flip()

    # console display
    print(f"Starting Asteroids with pygame version {pygame.version.ver}")
    print(f"\nScreen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")


if __name__ == "__main__":
    main()
