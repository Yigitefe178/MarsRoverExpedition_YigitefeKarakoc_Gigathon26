# Mars-Rover-Expedition

Projekt von **Yigitefe Karakoc** für die Coding-Giants-/Gigathon-Aufgabe 2026.  
Kategorie: **Python 16–18 Jahre, III. Etappe**

In diesem Projekt wird die Expedition eines Mars-Rovers durch eine zweidimensionale Welt simuliert. Der Rover bewegt sich auf einer Marskarte mit x- und y-Koordinaten, verbraucht Energie, sammelt wissenschaftliche Proben, kann technischen Schaden bekommen und versucht, ein Ziel auf der Karte zu erreichen.

## Idee des Projekts

Der Rover startet an einer vom Benutzer gewählten Position. Danach läuft die Expedition Schritt für Schritt ab. In jedem Schritt kann der Rover fahren, sich drehen, die Umgebung analysieren oder automatisch fahren. Die Marswelt enthält verschiedene Zonen und Weltelemente, die den Verlauf der Expedition verändern.

Dadurch ist jede Expedition etwas anders: Manchmal hilft ein Solarfeld, manchmal verursacht ein Krater Schaden, und manchmal verändert ein Zufallsereignis die Situation.

## Dateien

```text
mars_rover_final/
├── main.py          # startet das Programm und steuert den Ablauf
├── rover.py         # Rover-Klasse mit Position, Energie, Schaden und Route
├── world.py         # Marswelt, Ziel, Grenzen und Weltelemente
├── events.py        # Effekte von Zonen und Zufallsereignissen
├── visualizer.py    # 2D-Visualisierung mit turtle
└── README.md        # Anleitung und Erklärung
```

## Starten

Im Terminal oder in VS Code in den Projektordner wechseln und starten:

```bash
python3 main.py
```

Falls Python 3.11 installiert ist:

```bash
python3.11 main.py
```

Das Programm verwendet nur die Python-Standardbibliothek. Für die Grafik wird `turtle` benutzt.

## Steuerung

Während der Simulation gibt es diese Aktionen:

```text
F = fahren
L = links drehen
R = rechts drehen
S = Umgebung analysieren
A = Automatik einschalten
```

Man kann am Anfang auch auswählen, dass der Rover automatisch fährt. Die Automatik ist absichtlich einfach gehalten: Sie richtet den Rover grob zum Ziel aus und achtet darauf, nicht direkt aus der Karte zu fahren. Sie ist keine perfekte KI, sondern eine einfache Navigationshilfe für die Simulation.

## Koordinaten, Einheiten und Richtung

Die Welt ist ein Koordinatensystem von `-100` bis `100` auf der x- und y-Achse.

Entfernungen werden in **ME** angegeben. **ME** bedeutet **Mars-Einheiten**. Das ist eine künstliche Einheit für diese Simulation. Eine normale Fahrt bewegt den Rover ungefähr `15 ME` weit.

Die Richtung wird als Winkel angegeben:

```text
0°   = Osten / rechts
90°  = Norden / oben
180° = Westen / links
270° = Süden / unten
```

Beim Fahren wird die Position des Rovers mit diesem Winkel berechnet. Die Route wird gespeichert und im Turtle-Fenster als Linie gezeichnet.

## Zonen und Weltelemente

In der Marswelt gibt es mehrere Arten von Zonen. Sie sind nicht nur Dekoration, sondern verändern wirklich Werte des Rovers.

```text
Solarfeld          -> gibt einmalig 18 Energie zurück
Eisfund            -> bringt 1 wissenschaftliche Probe und kostet 3 Energie
Forschungsstation  -> bringt 2 wissenschaftliche Proben
Krater             -> kostet 12 Energie und verursacht 1 technischen Schaden
Geröllfeld         -> kostet 8 Energie und verursacht 1 technischen Schaden
Sandsturmzone      -> kostet 10 Energie und verändert die Richtung
Tiefe Spalte       -> kostet 15 Energie und dreht den Rover um 180°
```

Das Solarfeld kann pro Expedition nur einmal genutzt werden. Dadurch kann man nicht unendlich Energie sammeln, wenn der Rover im gleichen Solarfeld stehen bleibt.

Zoneneffekte werden ausgelöst, wenn der Rover in eine Zone fährt. Wenn der Rover in einer Zone nur links oder rechts dreht oder die Umgebung analysiert, wird der Effekt nicht erneut abgezogen. Das verhindert, dass man durch reines Drehen mehrfach Schaden oder Energieverlust bekommt.

Die Schwierigkeit bestimmt, ob zusätzliche gefährliche Zonen auftauchen:

```text
Schwierigkeit 1: Grundzonen
Schwierigkeit 2: zusätzlich Geröllfeld
Schwierigkeit 3: zusätzlich Tiefe Spalte
```

## Zufallsereignisse

Zusätzlich können zufällige Ereignisse auftreten, zum Beispiel:

```text
Staub auf Solarpanelen       -> weniger Energie
Günstige Sonneneinstrahlung  -> mehr Energie
Kleiner Technikfehler        -> Schaden und Energieverlust
Bodenanalyse erfolgreich     -> zusätzliche Probe
Navigationsfehler            -> Richtung ändert sich
```

Dadurch läuft die Expedition nicht immer gleich ab.

## 2D-Visualisierung

Die Visualisierung wird mit `turtle` umgesetzt. Im Fenster sieht man:

- die Marskarte mit Weltgrenzen
- die x- und y-Achse
- den Startpunkt
- das Ziel mit Fahne
- die verschiedenen Zonen
- eine kleine Legende mit allen wichtigen Zonentypen
- den Rover und seine gefahrene Route
- eine Statusanzeige mit Energie, Proben, Schaden und Entfernung zum Ziel in ME

Die Grafik passiert direkt im Turtle-Fenster.

## Ende der Expedition

Die Expedition endet, wenn eine dieser Bedingungen erfüllt ist:

- das Ziel wird erreicht
- die Energie ist leer
- der Rover hat zu viel technischen Schaden
- der Rover verlässt die Weltgrenze
- das Schrittlimit wird erreicht

Danach wird im Terminal ein Abschlussbericht ausgegeben. Dieser enthält Startwerte, Endposition, Schrittanzahl, Energie, Proben, besuchte Weltelemente, Grund für das Ende und das Endergebnis.

## Verwendete Python-Bibliotheken

Es werden nur Module aus der Standardbibliothek verwendet:

- `math`
- `random`
- `time`
- `turtle`

## Warum der Code aufgeteilt ist

Der Code ist in mehrere Dateien aufgeteilt, damit das Projekt übersichtlicher bleibt. Jede Datei hat eine klare Aufgabe. Dadurch kann man leichter verstehen, welcher Teil für Bewegung, Welt, Ereignisse oder Visualisierung zuständig ist.

## Hinweis zu turtle

`turtle` benötigt auf manchen Computern ein funktionierendes Tkinter. Falls kein Fenster erscheint, liegt es meistens an der Python-Installation und nicht am Projektcode. Die Simulation kann trotzdem im Terminal weiterlaufen.
