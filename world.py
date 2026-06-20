"""Mars-Welt mit Koordinatensystem, Ziel und Weltelementen."""

import math
import random


class MarsWorld: # Erzeugt eine einfache 2D-Marskarte
    
    # Feste Weltgrenzen der Marskarte.
    def __init__(self, difficulty):
        self.min = -100
        self.max = 100
        self.difficulty = difficulty
        self.goal = self.create_goal()
        self.elements = self.create_elements()

    def create_goal(self):
        # Das Ziel liegt zufällig in einer Ecke, aber nicht ganz am Rand.
        return (random.choice([-75, 75]), random.choice([-75, 75]))

    def create_elements(self):
        # Mindestens drei verschiedene Weltelemente mit Auswirkungen.
        elements = [
            {"id": "krater_1", "type": "Krater", "x": -45, "y": 35, "radius": 17},
            {"id": "solar_1", "type": "Solarfeld", "x": 35, "y": -20, "radius": 16},
            {"id": "eis_1", "type": "Eisfund", "x": 55, "y": 45, "radius": 14},
            {"id": "sturm_1", "type": "Sandsturmzone", "x": -20, "y": -55, "radius": 20},
            {"id": "forschung_1", "type": "Forschungsstation", "x": 5, "y": 60, "radius": 13},
        ]
        
        # Höhere Schwierigkeiten fügen zusätzliche Gefahrenzonen hinzu.
        if self.difficulty >= 2:
            elements.append({"id": "geroell_1", "type": "Geröllfeld", "x": -70, "y": -10, "radius": 15})
        if self.difficulty >= 3:
            elements.append({"id": "spalte_1", "type": "Tiefe Spalte", "x": 70, "y": -65, "radius": 14})

        return elements

    def is_inside(self, x, y):
        return self.min <= x <= self.max and self.min <= y <= self.max

    def distance_to_goal(self, rover):
        gx, gy = self.goal
        return math.hypot(rover.x - gx, rover.y - gy)
    
    # Prüft, ob der Rover gerade innerhalb einer Zone steht.
    def element_at_position(self, rover):
        for element in self.elements:
            distance = math.hypot(rover.x - element["x"], rover.y - element["y"])
            if distance <= element["radius"]:
                return element
        return None
