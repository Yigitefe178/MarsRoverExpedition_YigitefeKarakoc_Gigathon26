"""Turtle-Visualisierung für die Mars-Rover-Expedition."""


class TurtleVisualizer:
    # Zeichnet Marskarte, Zonen, Route, Rover und Statusanzeige.

    def __init__(self, world, rover):
        self.available = False
        self.turtle = None
        self.screen = None
        self.rover_pen = None
        self.status_pen = None
        self.drawer = None

        try:
            import turtle
            # Wichtig für mehrere Expeditionen in einem Programmlauf:
            # Wenn ein Turtle-Fenster geschlossen wurde, setzt turtle intern
            # manchmal _RUNNING auf False. Dadurch kann beim nächsten Start
            # turtle.Terminator entstehen. Diese Zeile erlaubt einen Neustart.
            turtle.TurtleScreen._RUNNING = True
            self.turtle = turtle
            self.available = True
        except Exception as error:
            print("\nTurtle konnte nicht geladen werden.")
            print("Die Simulation läuft trotzdem im Terminal weiter.")
            print("Fehler:", error)
            return

        try:
            self.setup_screen()
            self.draw_map(world, rover)
        except Exception as error:
            self.available = False
            print("\nDie Turtle-Visualisierung konnte nicht gestartet werden.")
            print("Die Simulation läuft trotzdem im Terminal weiter.")
            print("Fehler:", error)

    def setup_screen(self):
        turtle = self.turtle
        self.screen = turtle.Screen()
        self.screen.title("Mars-Rover-Expedition - 2D Visualisierung")
        self.screen.setup(width=860, height=860)
        self.screen.bgcolor("#b8613b")
        self.screen.tracer(0) # Bildschirmaktualisierung manuell gesteuert für flüssigere Darstellung

        self.drawer = turtle.Turtle()
        self.drawer.hideturtle()
        self.drawer.speed(0)
        self.drawer.penup()

        self.status_pen = turtle.Turtle()
        self.status_pen.hideturtle()
        self.status_pen.penup()

        self.rover_pen = turtle.Turtle()
        self.rover_pen.shape("turtle")
        self.rover_pen.color("black")
        self.rover_pen.pensize(2)
        self.rover_pen.speed(2)

    def draw_map(self, world, rover): # Zeichnet komplette Marskarte vor Start der Expedition
        self.draw_border(world)
        self.draw_axes(world)
        self.draw_goal(world)
        self.draw_elements(world)
        self.draw_start(rover)
        self.draw_legend()

        self.rover_pen.penup()
        self.rover_pen.goto(rover.x, rover.y)
        self.rover_pen.setheading(rover.angle)
        self.rover_pen.pendown()

        self.update_status(rover, world)
        self.screen.update()

    def draw_border(self, world):
        d = self.drawer
        d.color("black")
        d.pensize(3)
        d.goto(world.min, world.min)
        d.pendown()
        for _ in range(4):
            d.forward(world.max - world.min)
            d.left(90)
        d.penup()

    def draw_axes(self, world):
        d = self.drawer
        d.color("#5b3020")
        d.pensize(1)
        d.goto(world.min, 0)
        d.pendown()
        d.goto(world.max, 0)
        d.penup()
        d.goto(0, world.min)
        d.pendown()
        d.goto(0, world.max)
        d.penup()
        d.goto(world.max + 5, 0)
        d.write("x", font=("Arial", 10, "normal"))
        d.goto(3, world.max + 5)
        d.write("y", font=("Arial", 10, "normal"))

    def draw_start(self, rover):
        d = self.drawer
        d.color("green")
        d.goto(rover.x, rover.y)
        d.dot(14)
        d.goto(rover.x, rover.y - 18)
        d.write("Start", align="center", font=("Arial", 9, "bold"))

    def draw_goal(self, world):
        d = self.drawer
        gx, gy = world.goal
        d.color("blue")
        d.goto(gx, gy)
        d.dot(18)
        d.goto(gx, gy + 10)
        d.write("Ziel", align="center", font=("Arial", 10, "bold"))
        d.goto(gx + 8, gy)
        d.color("black")
        d.write("⚑", align="left", font=("Arial", 14, "bold"))

    def draw_elements(self, world):
        # Farben der verschiedenen Weltelemente.
        colors = {
            "Krater": "darkred",
            "Solarfeld": "gold",
            "Eisfund": "lightblue",
            "Sandsturmzone": "orange",
            "Forschungsstation": "purple",
            "Geröllfeld": "gray",
            "Tiefe Spalte": "black",
        }
        d = self.drawer
        for element in world.elements:
            name = element["type"]
            x = element["x"]
            y = element["y"]
            radius = element["radius"]
            d.color(colors.get(name, "white"))
            d.goto(x, y - radius)
            d.pendown()
            d.circle(radius)
            d.penup()
            d.goto(x, y)
            d.dot(9)
            d.goto(x, y + radius + 2)
            d.write(name, align="center", font=("Arial", 8, "normal"))

    def draw_legend(self):
        d = self.drawer
        d.color("black")
        d.goto(145, 340)
        d.write("Legende:", font=("Arial", 10, "bold"))

        entries = [
            ("green", "Start"),
            ("blue", "Ziel"),
            ("gold", "Solarfeld: Energie einmalig"),
            ("lightblue", "Eisfund: Probe"),
            ("purple", "Forschungsstation: Proben"),
            ("darkred", "Krater: Schaden"),
            ("gray", "Geröllfeld: Schaden"),
            ("orange", "Sandsturmzone: Richtung"),
            ("black", "Tiefe Spalte: Umkehr"),
        ]

        y = 322
        for color, text in entries:
            d.goto(145, y)
            d.color(color)
            d.dot(8)
            d.color("black")
            d.goto(157, y - 5)
            d.write(text, font=("Arial", 7, "normal"))
            y -= 15


    def update_rover(self, rover, world):
        if not self.available:
            return
        try:
            # Bewegt den Rover auf die neue Position und aktualisiert die Anzeige.
            self.rover_pen.setheading(rover.angle)
            self.rover_pen.goto(rover.x, rover.y)
            self.update_status(rover, world)
            self.screen.update()
        except Exception:
            self.available = False
            print("\nTurtle-Fenster wurde geschlossen. Die Simulation läuft im Terminal weiter.")
    
    # Aktualisiert Statusanzeige im oberen Bereich des Fensters.
    def update_status(self, rover, world):
        self.status_pen.clear()
        self.status_pen.color("black")
        self.status_pen.goto(-360, 382)
        text = (
            f"{rover.name} | Schritt: {rover.steps} | Energie: {rover.energy} | "
            f"Proben: {rover.samples} | Schaden: {rover.damage} | "
            f"Ziel: {world.distance_to_goal(rover):.1f} ME"
        )
        self.status_pen.write(text, font=("Arial", 11, "bold"))

    def finish(self, rover, reason):
        if not self.available:
            return
        try:
            self.rover_pen.write("  Ende: " + reason, font=("Arial", 10, "bold"))
            self.screen.update()
            print("\nTurtle-Fenster bleibt offen. Schließe es, wenn du fertig bist.")
            print("Danach kannst du im Terminal eine neue Expedition starten.")
            self.screen.exitonclick()
        except Exception:
            self.available = False
        finally:
            try:
                self.turtle.TurtleScreen._RUNNING = True
            except Exception:
                pass
