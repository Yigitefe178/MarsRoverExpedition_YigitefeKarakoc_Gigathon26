"""
Mars-Rover-Expedition
Projekt für Coding Giants / Gigathon 2026
Von: Yigitefe Karakoc
"""

import math
import random
import time

from rover import Rover
from world import MarsWorld
from events import clamp, handle_world_element, random_event
from visualizer import TurtleVisualizer

MOVE_DISTANCE = 15
MAX_STEPS_DEFAULT = 25
UNIT = "ME"  # Mars-Einheiten: künstliche Entfernungseinheit der Karte


def ask_text(prompt, default):
    value = input(f"{prompt} [{default}]: ").strip()
    return value if value else default


def ask_int(prompt, default, min_value=None, max_value=None): # Fragt eine ganze Zahl ab und prüft dabei Mindest- und Höchstwerte.
    while True:
        text = input(f"{prompt} [{default}]: ").strip()
        if text == "":
            return default
        try:
            value = int(text)
            if min_value is not None and value < min_value:
                print(f"Bitte mindestens {min_value} eingeben.")
                continue
            if max_value is not None and value > max_value:
                print(f"Bitte höchstens {max_value} eingeben.")
                continue
            return value
        except ValueError:
            print("Das war keine ganze Zahl. Bitte noch einmal eingeben.")


def ask_direction(default_angle):
    # Erlaubt sowohl Winkel als auch Himmelsrichtungen wie N, O, S und W.
    directions = {
        "n": 90, "nord": 90,
        "o": 0, "ost": 0,
        "s": 270, "sued": 270, "süd": 270,
        "w": 180, "west": 180,
        "no": 45, "nw": 135, "sw": 225, "so": 315,
    }
    text = input(f"Startrichtung als Winkel 0-359 oder N/O/S/W [{default_angle}]: ").strip().lower()
    if text == "":
        return default_angle
    if text in directions:
        return directions[text]
    try:
        return int(text) % 360
    except ValueError:
        print("Unbekannte Richtung. Standardwert wird benutzt.")
        return default_angle


def angle_difference(target, current):
    """Berechnet den kleinsten Unterschied zwischen zwei Winkeln."""
    return (target - current + 180) % 360 - 180


def predicted_position(rover, distance):
    """Berechnet, wo der Rover landen würde, ohne ihn wirklich zu bewegen."""
    radians = math.radians(rover.angle)
    next_x = rover.x + math.cos(radians) * distance
    next_y = rover.y + math.sin(radians) * distance
    return next_x, next_y


def angle_to_point(rover, target_x, target_y):
    """Berechnet den Winkel vom Rover zu einem Zielpunkt."""
    dx = target_x - rover.x
    dy = target_y - rover.y
    return math.degrees(math.atan2(dy, dx)) % 360


def turn_towards_angle(rover, target_angle):
    """Entscheidet, ob der Rover links oder rechts drehen sollte."""
    diff = angle_difference(target_angle, rover.angle)
    if abs(diff) <= 25:
        return "fahren"
    if diff > 0:
        return "links"
    return "rechts"


def choose_action(rover, world, automatic_mode):
    if automatic_mode:
        # Verbesserte, aber noch einfache Automatik:
        # 1. Nicht aus der Karte fahren.
        # 2. Wenn es sicher ist, grob Richtung Ziel fahren.
        # 3. Bei gefährlichen Zonen lieber herausfahren, statt im Feld zu drehen.
        next_x, next_y = predicted_position(rover, MOVE_DISTANCE)

        if not world.is_inside(next_x, next_y):
            # Wenn der nächste Schritt aus der Karte führen würde,
            # dreht sich der Rover erst wieder Richtung Kartenmitte.
            center_angle = angle_to_point(rover, 0, 0)
            return turn_towards_angle(rover, center_angle)

        current_element = world.element_at_position(rover)
        if current_element is not None and current_element["type"] in ["Krater", "Geröllfeld", "Sandsturmzone", "Tiefe Spalte"]:
            # Auf riskanten Feldern soll die Automatik nicht unnötig stehen bleiben.
            return "fahren"

        goal_x, goal_y = world.goal
        target_angle = angle_to_point(rover, goal_x, goal_y)
        return turn_towards_angle(rover, target_angle)

    print("\nAktionen: [F]ahren, [L]inks drehen, [R]echts drehen, [S]can, [A]utomatik")
    action = input("Deine Aktion: ").strip().lower()

    if action in ["", "f", "fahren"]:
        return "fahren"
    if action in ["l", "links"]:
        return "links"
    if action in ["r", "rechts"]:
        return "rechts"
    if action in ["s", "scan"]:
        return "scan"
    if action in ["a", "auto", "automatik"]:
        return "auto"

    print("Unbekannte Aktion. Der Rover fährt vorsichtig vorwärts.")
    return "fahren"


def print_game_explanation():
    print("\nSo funktioniert die Expedition:")
    print("- Der Rover bewegt sich in einer 2D-Welt mit x- und y-Koordinaten.")
    print(f"- Entfernungen werden in {UNIT} angegeben. {UNIT} bedeutet Mars-Einheiten.")
    print("- Die Richtung ist ein Winkel: 0° = Osten, 90° = Norden, 180° = Westen, 270° = Süden.")
    print(f"- Eine Fahrt nach vorne bewegt den Rover ungefähr {MOVE_DISTANCE} {UNIT} weit und kostet Energie.")
    print("- Drehen kostet wenig Energie. Eine Umgebungsanalyse zeigt zusätzliche Informationen an.")
    print("- Farbzonen im Turtle-Fenster haben echte Auswirkungen:")
    print("  Grün = Start, Blau = Ziel, Gelb = Energie, Hellblau/Lila = Forschung, Rot/Schwarz/Grau/Orange = Risiko.")
    print("- Zusätzlich können Zufallsereignisse auftreten, zum Beispiel Technikfehler oder Sonneneinstrahlung.")
    print("Hinweis: Werte in eckigen Klammern sind Vorschläge. Drücke Enter, um sie zu übernehmen.")



def print_zone_legend():
    print("\nZonen-Legende der Marskarte:")
    print("- Krater: kostet 12 Energie und verursacht 1 technischen Schaden.")
    print("- Solarfeld: gibt einmalig 18 Energie zurück.")
    print("- Eisfund: bringt 1 wissenschaftliche Probe, kostet aber 3 Energie.")
    print("- Sandsturmzone: kostet 10 Energie und kann die Richtung verändern.")
    print("- Forschungsstation: bringt 2 wissenschaftliche Proben.")
    print("- Geröllfeld: kostet 8 Energie und verursacht 1 technischen Schaden (ab Schwierigkeit 2).")
    print("- Tiefe Spalte: kostet 15 Energie und dreht den Rover um 180° (ab Schwierigkeit 3).\n")

def print_start_report(rover, world, max_steps, difficulty):
    print("\n" + "=" * 64)
    print("START DER MARS-EXPEDITION")
    print("=" * 64)
    print(f"Rover: {rover.name}")
    print(f"Startposition: ({rover.x}, {rover.y}) {UNIT}")
    print(f"Startrichtung: {rover.angle}°")
    print(f"Energie: {rover.energy}")
    print(f"Zielposition: {world.goal} {UNIT}")
    print(f"Weltgrenzen: x/y von {world.min} bis {world.max} {UNIT}")
    print(f"Maximale Schritte: {max_steps}")
    print(f"Schwierigkeit: {difficulty}")
    print("Ende bei: Ziel erreicht, Energie leer, zu viel Schaden, Welt verlassen oder Schrittlimit.")
    print("=" * 64)


def print_step_report(step, action, before, after, energy_before, energy_after, element_text, event_text, rover, world):
    print(f"\nSchritt {step}")
    print("-" * 64)
    print(f"Aktion: {action}")
    print(f"Position: {before} -> {after}")
    print(f"Richtung: {rover.angle}°")
    print(f"Energie: {energy_before} -> {energy_after}")
    print(f"Wissenschaftliche Proben: {rover.samples} | Technischer Schaden: {rover.damage}")
    print(f"Entfernung zum Ziel: {world.distance_to_goal(rover):.1f} {UNIT}")
    print("Weltelement:", element_text)
    print("Ereignis:", event_text)


def check_end(rover, world, max_steps): # Prüft nach jedem Schritt, ob eine Endbedingung der Expedition erreicht wurde.
    if world.distance_to_goal(rover) <= 12:
        return True, "Ziel erreicht"
    if rover.energy <= 0:
        return True, "Keine Energie mehr"
    if rover.damage >= 4:
        return True, "Zu viel Schaden"
    if not world.is_inside(rover.x, rover.y):
        return True, "Welt verlassen"
    if rover.steps >= max_steps:
        return True, "Schrittlimit erreicht"
    return False, "Expedition läuft weiter"


def final_result(reason, rover): # Mission erfolgreich, teilweise erfolgreich oder gescheitert basierend auf der Endbedingung und gesammelten Proben.
    if reason == "Ziel erreicht" and rover.samples >= 2:
        return "Erfolg: Ziel erreicht und genug Proben gesammelt."
    if reason == "Ziel erreicht":
        return "Teilerfolg: Ziel erreicht, aber es wurden nur wenige Proben gesammelt."
    if rover.samples >= 3 and rover.energy > 0:
        return "Teilerfolg: Ziel nicht erreicht, aber viele Forschungsdaten gesammelt."
    return "Misserfolg: Die Hauptmission wurde nicht erfüllt."


def print_final_report(rover, world, max_steps, reason):
    print("\n" + "=" * 64)
    print("ABSCHLUSSBERICHT")
    print("=" * 64)
    print(f"Rover: {rover.name}")
    print(f"Startposition: {rover.route[0]} {UNIT} | Startrichtung: {rover.start_angle}°")
    print(f"Endposition: ({rover.x}, {rover.y}) {UNIT}")
    print(f"Zielposition: {world.goal} {UNIT}")
    print(f"Ausgeführte Schritte: {rover.steps} von {max_steps}")
    print(f"Verbleibende Energie: {rover.energy}")
    print(f"Gesammelte wissenschaftliche Proben: {rover.samples}")
    print(f"Technischer Schaden: {rover.damage}")
    print("Besuchte Weltelemente:", ", ".join(rover.visited_elements) if rover.visited_elements else "keine")
    print(f"Grund für das Ende: {reason}")
    print(f"Endergebnis: {final_result(reason, rover)}")
    print("\nLetzte Ereignisse:")
    for line in rover.event_log[-10:]:
        print("- " + line)
    print("=" * 64)


def run_simulation():
    print("Willkommen zur Mars-Rover-Expedition!")
    print("Du steuerst einen Rover durch eine 2D-Marswelt mit Energie, Proben und Zufallsereignissen.")
    print_game_explanation()
    print_zone_legend()

    name = ask_text("Name des Rovers", "Ares-Scout")
    start_x = ask_int("Startposition x (-90 bis 90)", 0, -90, 90)
    start_y = ask_int("Startposition y (-90 bis 90)", 0, -90, 90)
    angle = ask_direction(45)
    energy = ask_int("Anfangsenergie", 100, 30, 200)
    max_steps = ask_int("Maximale Anzahl Schritte", MAX_STEPS_DEFAULT, 5, 100)
    difficulty = ask_int("Schwierigkeit 1=leicht, 2=mittel, 3=schwer", 2, 1, 3)
    auto_answer = input("Soll der Rover automatisch fahren? (j/n) [n]: ").strip().lower()
    automatic_mode = auto_answer == "j"

    rover = Rover(name, start_x, start_y, angle, energy)
    world = MarsWorld(difficulty)
    visualizer = TurtleVisualizer(world, rover)

    print_start_report(rover, world, max_steps, difficulty)

    ended = False
    reason = "Unbekannt"

    while not ended:
        rover.steps += 1
        energy_before = rover.energy
        before_position = (rover.x, rover.y)

        action = choose_action(rover, world, automatic_mode)
        if action == "auto":
            automatic_mode = True
            action = "Automatik aktiviert"

        if action == "fahren":
            before_position, after_position = rover.move_forward(MOVE_DISTANCE)
            rover.energy -= 5 + difficulty
        elif action == "links":
            rover.turn_left(45)
            rover.energy -= 2
            after_position = (rover.x, rover.y)
        elif action == "rechts":
            rover.turn_right(45)
            rover.energy -= 2
            after_position = (rover.x, rover.y)
        elif action == "scan":
            rover.energy -= 4
            after_position = (rover.x, rover.y)
            print(f"Umgebungsanalyse: Das Ziel ist {world.distance_to_goal(rover):.1f} {UNIT} entfernt.")
            print("Umgebungsanalyse: Die Weltelemente sind im Turtle-Fenster markiert.")
            print("Analyse-Hilfe: Gelb hilft Energie, Hellblau/Lila hilft bei Proben, Rot/Grau/Schwarz/Orange ist riskant.")
        else:
            rover.energy -= 1
            after_position = (rover.x, rover.y)

        if not world.is_inside(rover.x, rover.y):
            element_text = "Grenze überschritten: Der Rover hat die erlaubte Marskarte verlassen."
            event_text = "Kein weiteres Zufallsereignis, weil eine Endbedingung erfüllt ist."
        else:
            element = world.element_at_position(rover)
            if action == "fahren":
                element_text = handle_world_element(rover, element)
            elif element is not None:
                element_text = f"{element['type']}: Der Rover befindet sich in dieser Zone, aber beim Drehen/Analysieren wird der Zoneneffekt nicht erneut ausgelöst."
            else:
                element_text = "Kein besonderes Weltelement."
            event_text = random_event(rover, difficulty)

        rover.energy = clamp(rover.energy, -50, 250)
        energy_after = rover.energy

        log_text = f"Schritt {rover.steps}: {action}; {element_text}; {event_text}"
        rover.add_log(log_text)

        print_step_report(
            rover.steps,
            action,
            before_position,
            after_position,
            energy_before,
            energy_after,
            element_text,
            event_text,
            rover,
            world,
        )

        visualizer.update_rover(rover, world)
        time.sleep(0.25)

        ended, reason = check_end(rover, world, max_steps)

    print_final_report(rover, world, max_steps, reason)
    visualizer.finish(rover, reason)


def main():
    while True:
        run_simulation()
        again = input("\nMöchtest du eine neue Expedition starten? (j/n): ").strip().lower()
        if again != "j":
            print("Programm beendet. Vielen Dank fürs Navigieren auf dem Mars!")
            break


if __name__ == "__main__":
    main()
