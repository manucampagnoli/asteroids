import pygame
from player import Player
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state
from asteroid import Asteroid
from asteroidfield import AsteroidField


def main():
    pygame.init()

    clock = pygame.time.Clock()
    dt = 0

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()

    Asteroid.containers = (asteroids, updatable, drawable)
    Player.containers = (updatable, drawable)
    AsteroidField.containers = (updatable)

    asteroid_field = AsteroidField()
    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)


    while(True):
      log_state()
      for event in pygame.event.get():
          if event.type == pygame.QUIT:
            return

      screen.fill("black")

      for obj in updatable:
          obj.update(dt)
      for obj in drawable:
          obj.draw(screen)

      pygame.display.flip()
      dt = clock.tick(60) / 1000

if __name__ == "__main__":
    main()
