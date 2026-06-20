"""Geländeeffekte und Zufallsereignisse für die Expedition."""

import random

# Begrenzt einen Wert auf einen erlaubten Bereich.
def clamp(value, low, high):
    return max(low, min(high, value))


def handle_world_element(rover, element):
    # Wendet den Effekt eines Weltelements auf den Rover an.
    if element is None:
        return "Kein besonderes Weltelement."

    name = element["type"]
    rover.visited_elements.append(name)

    if name == "Krater":
        rover.energy -= 12
        rover.damage += 1
        return "Krater: Der Rover rutscht ab. -12 Energie, +1 Schaden."
    
    # Solarfelder können pro Expedition nur einmal Energie liefern.
    if name == "Solarfeld":
        zone_id = element.get("id", f"solar_{element['x']}_{element['y']}")
        if zone_id in rover.activated_solar_zones:
            return "Solarfeld: Dieses Solarfeld wurde bereits genutzt. Kein weiterer Energiegewinn."
        rover.activated_solar_zones.add(zone_id)
        rover.energy += 18
        return "Solarfeld: Die Solarzellen laden sich auf. +18 Energie."

    if name == "Eisfund":
        rover.samples += 1
        rover.energy -= 3
        return "Eisfund: Eisprobe gesammelt. +1 Probe, -3 Energie."

    if name == "Sandsturmzone":
        rover.energy -= 10
        rover.turn(random.choice([-45, 45, 90]))
        return "Sandsturmzone: Sicht schlecht. Richtung verändert, -10 Energie."

    if name == "Forschungsstation":
        rover.samples += 2
        return "Forschungsstation: Wichtige Messdaten gefunden. +2 Proben."

    if name == "Geröllfeld":
        rover.energy -= 8
        rover.damage += 1
        return "Geröllfeld: Schwieriges Gelände. -8 Energie, +1 Schaden."

    if name == "Tiefe Spalte":
        rover.energy -= 15
        rover.turn(180)
        return "Tiefe Spalte: Umkehrmanöver nötig. -15 Energie, Richtung um 180° gedreht."

    return "Unbekanntes Element. Keine Auswirkung."


def random_event(rover, difficulty):
    # Wahrscheinlichkeit steigt mit der Schwierigkeit.
    chance = 0.22 + difficulty * 0.06
    if random.random() > chance:
        return "Kein Zufallsereignis."
    
    # Zufällige Auswahl eines Ereignistyps.
    event = random.choice([
        "Staub auf Solarpanelen",
        "Günstige Sonneneinstrahlung",
        "Kleiner Technikfehler",
        "Bodenanalyse erfolgreich",
        "Navigationsfehler",
    ])

    if event == "Staub auf Solarpanelen":
        rover.energy -= 7
        return "Zufallsereignis: Staub auf Solarpanelen. -7 Energie."

    if event == "Günstige Sonneneinstrahlung":
        rover.energy += 6
        return "Zufallsereignis: Günstige Sonneneinstrahlung. +6 Energie."

    if event == "Kleiner Technikfehler":
        rover.damage += 1
        rover.energy -= 5
        return "Zufallsereignis: Kleiner Technikfehler. +1 Schaden, -5 Energie."

    if event == "Bodenanalyse erfolgreich":
        rover.samples += 1
        return "Zufallsereignis: Bodenanalyse erfolgreich. +1 Probe."

    if event == "Navigationsfehler":
        rover.turn(random.choice([-30, 30, 60, -60]))
        return "Zufallsereignis: Navigationsfehler. Richtung wurde verändert."

    return "Kein Zufallsereignis."
