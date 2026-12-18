from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.core.window import Window

Window.clearcolor = (0.03, 0.04, 0.09, 1)


class BENApp(App):

    def build(self):
        layout = BoxLayout(
            orientation="vertical",
            padding=20,
            spacing=15
        )

        title = Label(
            text="[b]BEN[/b]\nYour Personal AI Assistant",
            markup=True,
            font_size=28,
            size_hint=(1, 0.25)
        )

        self.output = Label(
            text="Hello! I am BEN.\nHow can I help you?",
            font_size=18
        )

        self.input_box = TextInput(
            hint_text="Ask BEN anything...",
            multiline=False,
            size_hint=(1, 0.15)
        )

        ask_button = Button(
            text="ASK BEN",
            size_hint=(1, 0.15)
        )

        ask_button.bind(on_press=self.ask_ben)

        layout.add_widget(title)
        layout.add_widget(self.output)
        layout.add_widget(self.input_box)
        layout.add_widget(ask_button)

        return layout

    def ask_ben(self, instance):
        question = self.input_box.text.strip()

        if question:
            self.output.text = (
                "You: " + question +
                "\n\nBEN: Your AI connection "
                "will be added next!"
            )
            self.input_box.text = ""


BENApp().run()
