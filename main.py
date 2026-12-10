import random
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label

EQUIPES = {
    "PSG": (90, ["Mbappe", "Dembele", "Vitinha"]),
    "Real Madrid": (91, ["Vinicius", "Bellingham", "Rodrygo"]),
    "Barca": (89, ["Yamal", "Lewandowski", "Pedri"]),
    "Man City": (90, ["Haaland", "Foden", "De Bruyne"]),
    "Liverpool": (88, ["Salah", "Gakpo", "Szoboszlai"]),
    "Bayern": (89, ["Kane", "Musiala", "Olise"]),
    "Arsenal": (87, ["Saka", "Odegaard", "Havertz"]),
    "Inter": (86, ["Lautaro", "Thuram", "Barella"]),
    "Dortmund": (84, ["Guirassy", "Adeyemi", "Brandt"]),
    "Atletico": (85, ["Griezmann", "Alvarez", "Sorloth"]),
    "Chelsea": (84, ["Palmer", "Jackson", "Neto"]),
    "Juventus": (83, ["Vlahovic", "Yildiz", "Conceicao"]),
}

class Jeu(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", **kwargs)
        self.texte = Label(text="", font_size=22, halign="center")
        self.zone = BoxLayout(orientation="vertical")
        self.add_widget(self.texte)
        self.add_widget(self.zone)
        self.menu()

    def boutons(self, liste):
        self.zone.clear_widgets()
        for titre, action in liste:
            b = Button(text=titre, font_size=20)
            b.bind(on_press=lambda x, a=action: a())
            self.zone.add_widget(b)

    def menu(self):
        self.texte.text = "CHOISIS TON EQUIPE"
        self.boutons([(nom, lambda n=nom: self.choisir(n)) for nom in EQUIPES])

    def choisir(self, nom):
        self.moi = nom
        self.points = {e: 0 for e in EQUIPES}
        self.buteurs = {}
        self.adversaires = [e for e in EQUIPES if e != nom]
        random.shuffle(self.adversaires)
        self.journee = 0
        self.phase = "championnat"
        self.adversaire_c1 = None
        self.afficher(f"Tu diriges : {nom}\nChampionnat : 11 journees\nTop 4 = Ligue des Champions !")
    def afficher(self, message):
        if self.phase == "championnat" and self.journee >= 11:
            tri = sorted(self.points.items(), key=lambda x: -x[1])
            classement = "\n".join(f"{i+1}. {n} - {p} pts" for i, (n, p) in enumerate(tri[:4]))
            if self.moi in [n for n, p in tri[:4]]:
                self.phase = "demi"
                self.adversaire_c1 = [n for n, p in tri[:4] if n != self.moi][0]
                message += "\n\nCLASSEMENT FINAL\n" + classement
                message += f"\n\nLIGUE DES CHAMPIONS !\nDemi-finale contre {self.adversaire_c1}"
            else:
                self.phase = "fin"
                message += "\n\nCLASSEMENT FINAL\n" + classement
                message += "\n\nPas de Ligue des Champions..."
        if self.phase == "fin":
            top = sorted(self.buteurs.items(), key=lambda x: -x[1])[:3]
            buteurs = "\n".join(f"{n} : {g} but(s)" for n, g in top) or "Aucun"
            self.texte.text = message + "\n\nTes meilleurs buteurs :\n" + buteurs
            self.boutons([("NOUVELLE CARRIERE", self.menu)])
            return
        self.texte.text = message
        if self.phase == "championnat":
            titre = f"JOUER LA JOURNEE {self.journee + 1}"
        elif self.phase == "demi":
            titre = "JOUER LA DEMI-FINALE"
        else:
            titre = "JOUER LA FINALE"
        self.boutons([(titre, self.jouer)])

    def marquer(self, equipe, nombre):
        noms = []
        for _ in range(nombre):
            joueur = random.choice(EQUIPES[equipe][1])
            noms.append(joueur)
            if equipe == self.moi:
                self.buteurs[joueur] = self.buteurs.get(joueur, 0) + 1
        return noms

    def jouer(self):
        if self.phase == "championnat":
            adv = self.adversaires[self.journee]
            self.journee += 1
        else:
            adv = self.adversaire_c1
        force_moi = EQUIPES[self.moi][0]
        force_adv = EQUIPES[adv][0]
        buts_moi = random.randint(0, 3)
        buts_adv = random.randint(0, 3)
        if force_moi > force_adv and random.random() < 0.4:
            buts_moi += 1
        if force_adv > force_moi and random.random() < 0.4:
            buts_adv += 1
        if self.phase != "championnat" and buts_moi == buts_adv:
            buts_moi += 1
        noms_moi = self.marquer(self.moi, buts_moi)
        noms_adv = self.marquer(adv, buts_adv)
        message = f"{self.moi} {buts_moi} - {buts_adv} {adv}\n"
        if noms_moi:
            message += "Buts : " + ", ".join(noms_moi) + "\n"
        if noms_adv:
            message += "Buts adverses : " + ", ".join(noms_adv) + "\n"
        if self.phase == "championnat":
            if buts_moi > buts_adv:
                self.points[self.moi] += 3
                message += "VICTOIRE ! +3 points"
            elif buts_moi == buts_adv:
                self.points[self.moi] += 1
                self.points[adv] += 1
                message += "Match nul. +1 point"
            else:
                self.points[adv] += 3
                message += "Defaite..."
            for autre in EQUIPES:
                if autre not in (self.moi, adv):
                    if random.random() < 0.5:
                        self.points[autre] += random.choice([0, 1, 3])
            self.afficher(message)
        elif self.phase == "demi":
            if buts_moi > buts_adv:
                self.phase = "finale"
                tri = sorted(self.points.items(), key=lambda x: -x[1])
                self.adversaire_c1 = tri[2][0]
                if self.adversaire_c1 == self.moi:
                    self.adversaire_c1 = tri[3][0]
                self.afficher(message + "TU ES EN FINALE !")
            else:
                self.phase = "fin"
                self.afficher(message + "Elimine en demi-finale.")
        else:
            self.phase = "fin"
            if buts_moi > buts_adv:
                self.afficher(message + "CHAMPION D'EUROPE !")
            else:
                self.afficher(message + "Finale perdue...")

class FootApp(App):
    def build(self):
        return Jeu()

if __name__ == "__main__":
    FootApp().run()
