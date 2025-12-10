import random
import pygame
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += (self.velocity * dt)

    def split(self):
        # Grab the old values of position, velocity and radius BEFORE nuking the old asteroid
        old_position = self.position
        old_velocity = self.velocity
        old_radius = self.radius

        self.kill() # Nuke the old Asteroid

        # The asteroid's radius is large enough to be split
        if old_radius > ASTEROID_MIN_RADIUS:
            log_event("asteroid_split")
            rand_angle = random.uniform(20,50)
            new_asteroid_vector_1 = old_velocity.rotate(rand_angle)
            new_asteroid_vector_2 = old_velocity.rotate(-rand_angle)
            new_asteroid_radius = old_radius - ASTEROID_MIN_RADIUS

            new_asteroid_object_1 = Asteroid(old_position.x, old_position.y, new_asteroid_radius)
            new_asteroid_object_2 = Asteroid(old_position.x, old_position.y, new_asteroid_radius)

            new_asteroid_object_1.velocity = new_asteroid_vector_1 * 1.2
            new_asteroid_object_2.velocity = new_asteroid_vector_2 * 1.2
