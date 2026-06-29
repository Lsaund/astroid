from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event
import pygame
import random


class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt: float) -> None:
    
        self.position += self.velocity * dt

    def split(self):
        self.kill()

        if self.radius < ASTEROID_MIN_RADIUS:
            return

        log_event("asteroid_split")

        angle1 = random.uniform(20, 50)
        angle2 = random.uniform(20, 50)

        velocity1 = self.velocity.rotate(angle1)
        velocity2 = self.velocity.rotate(angle2 * -1)

        old_radius = self.radius
        new_radius = (old_radius - ASTEROID_MIN_RADIUS)

        asteroid1 = Asteroid(self.position, self.position, new_radius)
        asteroid2 = Asteroid(self.position, self.position, new_radius)

        asteroid1.velocity = (velocity1 * 1.2)
        asteroid2.velocity = (velocity2 * 1.2)
