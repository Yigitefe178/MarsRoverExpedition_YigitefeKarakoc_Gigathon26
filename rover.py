"""Rover-Klasse für die Mars-Rover-Expedition."""

import math

class Rover:
    # Speichert Zustand und Bewegungen des Mars-Rovers.
    def __init__(self, name, x, y, angle, energy):
        self.name = name
        self.x = x
        self.y = y
        self.start_angle = angle
        self.angle = angle
        self.energy = energy
        self.steps = 0
        self.samples = 0
        self.damage = 0
        self.route = [(x, y)] # Speichert alle besuchten Positionen für den Abschlussbericht und die Visualisierung.
        self.visited_elements = []
        self.activated_solar_zones = set() # Merkt sich bereits genutzte Solarfelder.
        self.event_log = [] # Speichert wichtige Ereignisse für den Abschlussbericht.

    def move_forward(self, distance):
        # Bewegt den Rover in seiner aktuellen Richtung nach vorne.
        old_position = (self.x, self.y)
        radians = math.radians(self.angle)

        self.x = round(self.x + math.cos(radians) * distance, 2)
        self.y = round(self.y + math.sin(radians) * distance, 2)

        self.route.append((self.x, self.y))
        return old_position, (self.x, self.y)

    def turn_left(self, degrees=45):
        self.angle = (self.angle + degrees) % 360

    def turn_right(self, degrees=45):
        self.angle = (self.angle - degrees) % 360

    def turn(self, degrees):
        self.angle = (self.angle + degrees) % 360

    def distance_to(self, x, y):
        return math.hypot(self.x - x, self.y - y)

    def add_log(self, text):
        self.event_log.append(text)
