from kivy.app import App 
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.core.window import Window


Window.size = (300,500)

class Macalcula(BoxLayout) :
    def __init__(self, **kwargs):
        super().__init__(orientation='vertical', **kwargs)
         # Build 0ut the App

        self.result = TextInput(
            font_size=30,
            size_hint_y=0.2,
            readonly=True,
            halign='right',
            background_color = [0.2,0.2,0.2,1],
            foreground_color = [1,1,1,1],
            #multline=False,
        )

        self.add_widget(self.result)

        buttons = [
            ['Del', '+/-', '%', '/'],
            ['7', '8', '9', '*'],
            ['4', '5', '6', '-'],
            ['1', '2', '3', '+'],
            ['0', '00', '.', '=']
        ]

        grid = GridLayout(cols=4, spacing=5 , padding=10)
        for row in buttons:
            for item in row:
                button = Button(
                    text = item,
                    font_size = 32,
                    background_color = self.set_btn_color(item),
                    on_press=self.button_click


                )

                grid.add_widget(button)

        self.add_widget(grid)


    def set_btn_color(self, label):
        if label in { 'Del', '+/-', '%'}:
            return[0.6,0.6,0.6,1]
        
        elif label in  { '/', '*', '-', '+', '='}:
            return [1,0.65,0,1]

        return[0.3,0.3,0.3,1]


    def button_click(self, instance):
        text = instance.text
        if text == "Del":
            self.result.text = ""

        elif text == "=":
            self.calculate()

        elif text == "+/-":
            self.togge_neg()

        elif text == "%":
            self.convert_perc()

        else:
            self.result.text += text

    def calculate(self):
        try:
            self.result.text = str(eval(self.result.text))

        except Exception:
            self.result.text = "Error !"


    def togge_neg(self):
        if self.result.text:
            self.result.text = self.result.text[1:] if self.result.text[0] == "-" else "-" + self.result.text


    def convert_perc(self):
        try:
            self.result.text = str(float(self.result.text)/100)
        
        except ValueError:
            self.result.text = "Error !!!"

class irakoze_idris(App) :
    icon = "logo.png"
    def build(self):
        return Macalcula()
    


if __name__ == "__main__":
    irakoze_idris().run()
