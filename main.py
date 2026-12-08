from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
import random

class Jeu(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", padding=30, spacing=20, **kwargs)
        self.nombre_secret = random.randint(1, 100)
        self.essais = 0

        self.titre = Label(text="Devine le Nombre", font_size=32, size_hint=(1, 0.2))
        self.message = Label(text="Je pense a un nombre entre 1 et 100.\nA toi de deviner !", font_size=20, halign="center", size_hint=(1, 0.3))

        self.saisie = TextInput(hint_text="Ecris ton nombre ici", multiline=False, input_filter="int", font_size=24, halign="center", size_hint=(1, 0.15))

        self.bouton = Button(text="DEVINER", font_size=24, size_hint=(1, 0.15))
        self.bouton.bind(on_press=self.verifier)

        self.bouton_rejouer = Button(text="REJOUER", font_size=20, size_hint=(1, 0.15))
        self.bouton_rejouer.bind(on_press=self.rejouer)

        self.add_widget(self.titre)
        self.add_widget(self.message)
        self.add_widget(self.saisie)
        self.add_widget(self.bouton)
        self.add_widget(self.bouton_rejouer)

    def verifier(self, instance):
        texte = self.saisie.text.strip()
        if texte == "":
            self.message.text = "Ecris d'abord un nombre !"
            return

        nombre = int(texte)
        self.essais += 1
        self.saisie.text = ""

        if nombre < self.nombre_secret:
            self.message.text = f"C'est plus grand que {nombre} !\nEssais : {self.essais}"
        elif nombre > self.nombre_secret:
            self.message.text = f"C'est plus petit que {nombre} !\nEssais : {self.essais}"
        else:
            self.message.text = f"BRAVO ! C'etait {self.nombre_secret} !\nTu as trouve en {self.essais} essais."

    def rejouer(self, instance):
        self.nombre_secret = random.randint(1, 100)
        self.essais = 0
        self.saisie.text = ""
        self.message.text = "Nouvelle partie !\nJe pense a un nombre entre 1 et 100."

class JeuApp(App):
    def build(self):
        return Jeu()

if __name__ == "__main__":
    JeuApp().run()
