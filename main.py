from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button


class Counter(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical",
                         padding=20, spacing=15, **kwargs)
        self.count = 0
        self.label = Label(text="0", font_size=100)
        plus = Button(text="+1", font_size=40)
        reset = Button(text="Reset", font_size=30)
        plus.bind(on_press=self.inc)
        reset.bind(on_press=self.clear)
        self.add_widget(self.label)
        self.add_widget(plus)
        self.add_widget(reset)

    def inc(self, *args):
        self.count += 1
        self.label.text = str(self.count)

    def clear(self, *args):
        self.count = 0
        self.label.text = "0"


class CounterApp(App):
    def build(self):
        return Counter()


CounterApp().run()
