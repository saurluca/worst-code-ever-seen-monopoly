from algoviz import AlgoViz
from algoviz.system.devices import MouseState
from algoviz.svg import SVGView, Rect, Circle, Text
from random import seed, randrange, uniform


class Spielfeld:

    def __init__(self, Variante):
        self.variante = Variante

        if self.variante == 1:

            self.Figuren = []

            self.Liste_Parkplätze = [[(500 / 12), 0], [2 * (500 / 12), 0], [3 * (500 / 12), 0], [4 * (500 / 12), 0], [5 * (500 / 12), 0],
                                     [6 * (500 / 12), 0], [7 * (500 / 12), 0], [8 * (500 / 12), 0], [9 * (500 / 12), 0], [10 * (500 / 12), 0],
                                     [23 * (500 / 24), 0], [23 * (500 / 24), 2 * (500 / 12)], [23 * (500 / 24), 3 * (500 / 12)],
                                     [23 * (500 / 24), 4 * (500 / 12)],
                                     [23 * (500 / 24), 5 * (500 / 12)], [23 * (500 / 24), 6 * (500 / 12)], [23 * (500 / 24), 7 * (500 / 12)],
                                     [23 * (500 / 24), 8 * (500 / 12)], [23 * (500 / 24), 9 * (500 / 12)], [23 * (500 / 24), 10 * (500 / 12)],
                                     [23 * (500 / 24), 23 * (500 / 24)], [10 * (500 / 12), 23 * (500 / 24)],
                                     [9 * (500 / 12), 23 * (500 / 24)], [8 * (500 / 12), 23 * (500 / 24)], [7 * (500 / 12), 23 * (500 / 24)],
                                     [6 * (500 / 12), 23 * (500 / 24)], [5 * (500 / 12), 23 * (500 / 24)], [4 * (500 / 12), 23 * (500 / 24)],
                                     [3 * (500 / 12), 23 * (500 / 24)], [2 * (500 / 12), 23 * (500 / 24)], [0, 23 * (500 / 24)],
                                     [0, 10 * (500 / 12)], [0, 9 * (500 / 12)], [0, 8 * (500 / 12)], [0, 7 * (500 / 12)],
                                     [0, 6 * (500 / 12)], [0, 5 * (500 / 12)], [0, 4 * (500 / 12)], [0, 3 * (500 / 12)], [0, 2 * (500 / 12)]]

            self.Liste_Namen = ["LOS", " Johannisstraße", "Gemeinschaftsfeld", "Theodor-Heuß Platz ", "Einkommensteuer",
                                "Osnabrück-Altstadt Bahnhof", "Natruper Straße", "Ereignisfeld", "Caprivistraße", "Schlosswall",
                                "Mathe Fakultät", "Am Vogelsang", "Elektrizitätswerk", "Jahnstraße", "Katharinenstraße",
                                "Osnabrück-Stutthausen Bahnhof", "Redlingerstraße", "Gemeinschaftsfeld", "Martinistraße",
                                "Borsigstraße", "Frei Mensen ", "Heger-Tor-Wall", "Ereignisfeld", "An der Marienkirche",
                                "Am Salzmarkt", "ZOB Osnabrück", "Große Straße", "Lotter Straße", "Wasserwerk", "Neumarkt",
                                "Gehen zur Mathe Fakultät", "Gustav Grün", "Grüne Gans", "Gemeinschaftsfeld", "Grüner Jäger",
                                "Hauptbahnhof Osnabrück", "Ereignisfeld", "Campus Westerberg", "Semestergebühren", "Schlosscampus"]

            self.Liste_Ereignisse = ["LOS", "Gemeinschaftsfeld", "Einkommensteuer",
                                     "Ereignisfeld", "Mathe Fakultät", "Gemeinschaftsfeld",
                                     "Gehen zur Mathe Fakultät", "Ereignisfeld", "Semestergebühren"]

            self.Liste_Werte = [0, 60, 0, 60, 0, 200, 100, 0, 100, 120, 0, 140, 150, 140, 160, 200,
                                180, 0, 180, 200, 0, 220, 0, 220, 240, 200, 260, 260, 150, 280, 0,
                                300, 300, 0, 320, 200, 0, 350, 0, 400]

            self.Liste_Miete = [0, [2, 4, 10, 30, 90, 160, 250, 50], 0, [4, 8, 20, 60, 180, 360, 450, 50], 0,
                                [25, 50, 100, 200], [6, 12, 30, 90, 270, 400, 550, 50], 0, [6, 12, 30, 90, 270, 400, 550, 50],
                                [8, 16, 40, 100, 300, 450, 600, 50], 0, [10, 20, 50, 150, 450, 625, 750, 100], 150,
                                [10, 20, 50, 150, 450, 625, 750, 100], [12, 24, 60, 180, 500, 700, 900, 100], [25, 50, 100, 200],
                                [14, 28, 70, 200, 550, 750, 950, 100], 0, [14, 28, 70, 200, 550, 750, 950, 100],
                                [16, 32, 80, 220, 600, 800, 1000, 100], 0, [18, 36, 90, 250, 700, 875, 1050, 150], 0,
                                [18, 36, 90, 250, 700, 875, 1050, 150], [20, 40, 100, 300, 750, 925, 1100, 150], [25, 50, 100, 200],
                                [22, 44, 110, 330, 800, 975, 1150, 150], [22, 44, 110, 330, 800, 975, 1150, 150], 150,
                                [24, 48, 120, 600, 850, 1025, 1200, 150], 0, [26, 52, 130, 390, 900, 1100, 1275, 200],
                                [26, 52, 130, 390, 900, 1100, 1275, 200], 0, [28, 56, 150, 450, 1000, 1200, 1400, 200],
                                [25, 50, 100, 200], 0, [35, 70, 175, 500, 1100, 1300, 1500, 200], 0,
                                [50, 100, 200, 600, 1400, 1700, 2000, 200]]

            self.spielfeld = []

            for i in range(0, len(self.Liste_Namen)):
                # Feld = [Position, Name, Besitz, Wert, Häuser, Miete, Farbe, Hypothek]

                Feld = [i, self.Liste_Namen[i], 0, self.Liste_Werte[i], 0, self.Liste_Miete[i]]

                if self.Liste_Werte[i] > 0:
                    if i % 5 == 0:
                        Feld.append("Bahnhof")

                    elif i == 12 or i == 28:
                        Feld.append("Kompanie")

                    elif i <= 3:
                        Feld.append("Braun")

                    elif i > 5 and i < 10:
                        Feld.append("hell_Blau")

                    elif i > 10 and i < 15 and i != 12:
                        Feld.append("Pink")

                    elif i > 15 and i < 20:
                        Feld.append("Orange")

                    elif i > 20 and i < 25:
                        Feld.append("Rot")

                    elif i > 25 and i < 30 and i != 28:
                        Feld.append("Gelb")

                    elif i > 30 and i < 35:
                        Feld.append("Grün")

                    elif 35 < i < 40:
                        Feld.append("dunkel_Blau")

                    Feld.append(False)

                self.spielfeld.append(Feld)

    def buy_Feld(self, Position, Spielername):
        self.spielfeld[Position][2] = Spielername

    def build_Haus(self, Position, Menge):
        self.spielfeld[Position][4] += Menge
        self.spielfeld[Position][3] += self.spielfeld[Position][5][7] * Menge

        if self.spielfeld[Position][4] >= 5:
            print("So viele Häuser kannst du nicht mehr bauen")
            self.spielfeld[Position][4] -= Menge
            self.spielfeld[Position][3] -= self.spielfeld[Position][5][7] * Menge

    def sell_Haus(self, Position, Menge):
        self.spielfeld[Position][4] -= Menge
        self.spielfeld[Position][3] += (self.spielfeld[Position][5][7] // 2) * Menge

        if self.spielfeld[Position][4] < 0:
            print("Error_sell_Haus")

    def build_Hotel(self, Position):
        self.spielfeld[Position][4] = 5
        self.spielfeld[Position][3] += self.spielfeld[Position][5][7]

    def sell_Hotel(self, Position):
        self.spielfeld[Position][4] = 4
        self.spielfeld[Position][3] -= self.spielfeld[Position][5][7]

    def set_Hypothek(self, Position, Bool):
        self.spielfeld[Position][7] = Bool

    def get_Miete(self, Position):
        Landherr = self.spielfeld[Position][2]
        Besitz = []
        Farbcounter = 0
        Miete = 0

        for i in range(0, len(self.Liste_Namen)):
            if self.spielfeld[i][2] == Landherr:
                Besitz.append(i)

        if self.spielfeld[Position][6] == "Kompanie":
            for i in range(0, len(Besitz)):
                if self.spielfeld[Besitz[i]][6] == "Kompanie":
                    Farbcounter += 1

            if Farbcounter == 1:
                seed()
                Miete = 4 * randrange(1, 7)

            if Farbcounter == 2:
                seed()
                Miete = 10 * randrange(1, 7)


        elif self.spielfeld[Position][6] == "Bahnof":
            for i in range(0, len(Besitz)):
                if self.spielfeld[Besitz[i]][6] == "Bahnhof":
                    Farbcounter += 1
            Miete = self.spielfeld[Position][5][Farbcounter - 1]

        elif self.spielfeld[Position][6] == "Braun":
            for i in range(0, len(Besitz)):
                if self.spielfeld[Besitz[i]][6] == "Braun":
                    Farbcounter += 1
            if Farbcounter == 2:
                Miete = self.spielfeld[Position][5][1 + self.spielfeld[Position][4]]

            else:
                Miete = self.spielfeld[Position][5][0]


        elif self.spielfeld[Position][6] == "dunkel_Blau":
            for i in range(0, len(Besitz)):
                if self.spielfeld[Besitz[i]][6] == "dunkel_Blau":
                    Farbcounter += 1
            if Farbcounter == 2:
                Miete = self.spielfeld[Position][5][(1 + self.spielfeld[Position][4])]

            else:
                Miete = self.spielfeld[Position][5][0]

        else:
            for i in range(0, len(Besitz)):
                if self.spielfeld[Besitz[i]][6] == self.spielfeld[Position][6]:
                    Farbcounter += 1
            if Farbcounter == 3:
                Miete = self.spielfeld[Position][5][(1 + self.spielfeld[Position][4])]

            else:
                Miete = self.spielfeld[Position][5][0]

        return Miete

    def get_Parkplatz(self, Position, Achse):
        if Achse == "x":
            x = self.Liste_Parkplätze[Position][0]
            return x
        if Achse == "y":
            y = self.Liste_Parkplätze[Position][1]
            return y

    def get_Hypothek(self, Position):
        return self.spielfeld[Position][7]

    def get_Bild(self, Position):
        # Name = self.spielfeld[Position][1]
        Pfad = "Monopoly Images/Karte_" + str(Position) + ".png"
        # Pfad = "Monopoly Images/Johannisstraße.jpg"
        return Pfad

    def get_Figur(self, Figur_Nummer):
        Pfad = "Monopoly Images/Ente.png"
        return Pfad

    def get_Wert(self, Position):
        return self.Liste_Werte[Position]

    def get_Haeuser(self, Position):
        return self.spielfeld[Position][4]

    def get_Haus_Wert(self, Position):
        return self.spielfeld[Position][5][7]

    def get_Laenge(self):
        return len(self.Liste_Namen)

    def get_Liste_Miete(self, Position):
        return self.spielfeld[Position][5]

    def get_Besitz(self, Position):
        return self.spielfeld[Position][2]

    def get_Name(self, Position):
        return self.spielfeld[Position][1]

    def get_Farbe(self, Position):
        return self.spielfeld[Position][6]

    def get_Ereignis(self, Position):
        for i in range(0, len(self.Liste_Ereignisse)):
            if self.spielfeld[Position][1] == self.Liste_Ereignisse[i]:
                return self.Liste_Ereignisse[i]


class Spieler:
    # Spieler = [Position, Figur, Name, Geld, [Karten], Gehalt, Gefängnis, NPC]

    def __init__(self, Position, Figur, Name, Geld, Karten, Gehalt, Gefängnis, NPC):
        self.geld = Geld
        self.karten = Karten
        self.position = Position
        self.gehalt = Gehalt
        self.gefängnis = False
        self.figur = Figur
        self.name = Name
        self.npc = NPC

    def get_Geld(self):
        return self.geld

    def get_Karten(self):
        return self.karten

    def get_Position(self):
        return self.position

    def get_Name(self):
        return self.name

    def get_Gehalt(self):
        return self.gehalt

    def get_Gefängnis(self):
        return self.gefängnis

    def get_NPC(self):
        return self.npc

    def get_Figur(self):
        return self.figur

    def set_Position(self, neue_Position):
        self.position = neue_Position

    def set_Geld(self, neues_Geld):
        self.geld = neues_Geld

    def imprison(self):
        self.gefängnis = True

    def release(self):
        self.gefängnis = False

    def earn(self, Betrag):
        self.geld += Betrag

    def give_Karte(self, Karte):
        self.karten.append(Karte)

    def pay(self, Betrag):
        self.geld -= Betrag

    def remove_Karte(self, Karte):
        self.karten.remove(Karte)

    def question(self, Angebot, Name_Straße, Name):
        if self.npc == True:
            seed()
            Interesse = randrange(0, 2)
            if Interesse == 0:
                Antwort = False
            else:
                Antwort = True

        else:
            Antwort = 0
            Fenster = SVGView(300, 300, ("Kaufanfrage an " + str(self.name)))
            Ja = Rect(0, 100, 150, 200, Fenster)
            Ja_text = Text(50, 225, "Ja", Fenster)
            Nein = Rect(150, 100, 150, 200, Fenster)
            Nein_text = Text(175, 225, "Nein", Fenster)
            Text_Rahmen = Rect(0, 0, 150, 100, Fenster)
            Text_text = Text(25, 25, (str(Name) + " möchte dir " + str(Name_Straße) + " abkaufen"), Fenster)
            Buttons = [Ja, Nein, Text_Rahmen]
            Texte = [Ja_text, Nein_text, Text_text]

            while Antwort == 0:
                state = Fenster.get_mouse_state()
                for j in range(0, 2):
                    AlgoViz.sleep(2)
                    if state.x() >= Buttons[j].get_x() and state.y() >= Buttons[j].get_y():
                        if state.x() <= Buttons[j].get_x() + Buttons[j].get_width() and state.y() <= Buttons[j].get_y() + Buttons[j].get_height():
                            Buttons[j].set_fill("red")
                        else:
                            Buttons[j].set_fill("white")
                    else:
                        Buttons[j].set_fill("white")

                    if state.buttons() == 0:
                        for j in range(0, 2):
                            AlgoViz.sleep(2)
                            if state.x() >= Buttons[j].get_x() and state.y() >= Buttons[j].get_y():
                                if state.x() <= Buttons[j].get_x() + Buttons[j].get_width() and state.y() <= Buttons[j].get_y() + Buttons[
                                    j].get_height():
                                    if j == 0:
                                        Antwort = True

                                    elif j == 1:
                                        Antwort = False

            Fenster.hide()
            Fenster.__del__()

        return Antwort
