import pygame
import constants
import player
import asteroid
from logger import log_state
from logger import log_event
from asteroidfield import AsteroidField
import sys
import shot

def main():
    pygame.init()
    screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {constants.SCREEN_WIDTH}")
    print(f"Screen height: {constants.SCREEN_HEIGHT}")
    clock =  pygame.time.Clock()
    shots = pygame.sprite.Group()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shot.Shot.containers = (shots, updatable, drawable)
    AsteroidField.containers = (updatable)
    asteroid.Asteroid.containers = (asteroids, updatable, drawable)
    player.Player.containers = (updatable, drawable)
    plr = player.Player(constants.SCREEN_WIDTH / 2, constants.SCREEN_HEIGHT / 2)
    astField = AsteroidField()
    dt = 0
    
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        updatable.update(dt)
        for ast in asteroids:
            if ast.collides_with(plr):
                log_event("player_hit")
                print("Game over!")
                sys.exit()

        for ast in asteroids:
            for sh in shots:
                if ast.collides_with(sh):
                    log_event("asteroid_shot")
                    ast.split()
                    sh.kill()


        for dr in drawable:
            dr.draw(screen)
        pygame.display.flip()
        dtCurrent = clock.tick(60)
        dt = dtCurrent / 1000




if __name__ == "__main__":
    main()
