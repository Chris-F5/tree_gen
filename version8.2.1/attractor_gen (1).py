from space_colonization import Attractor
import random

class AttractorGen:
    def generate_attractors(self) -> [Attractor]:
        return []

class CircleAttractorGen(AttractorGen):
    def __init__(self, attractor_count: int, center_x: int, center_y: int, radius: int):
        self.attractor_count = attractor_count
        self.center_x = center_x
        self.center_y = center_y
        self.radius = radius
    def random_attractor(self) -> Attractor:
        x = (random.random() - 0.5) * 2
        y = (random.random() - 0.5) * 2
        while x**2 + y**2 > 1:
            x = (random.random() - 0.5) * 2
            y = (random.random() - 0.5) * 2
        x *= self.radius
        y *= self.radius
        x += self.center_x
        y += self.center_y
        return Attractor(int(x), int(y))
    def generate_attractors(self, seed: int) -> [Attractor]:
        random.seed(seed)
        attractors = []
        for i in range(self.attractor_count):
            attractors.append(self.random_attractor())
        return attractors
        
