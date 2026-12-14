from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.core.window import Window
from kivy.graphics import Color, Rectangle

Window.clearcolor = (0.035, 0.035, 0.09, 1)


class NexoraApp(App):

    def build(self):
        root = BoxLayout(
            orientation="vertical",
            padding=25,
            spacing=18
        )

        with root.canvas.before:
            Color(0.035, 0.035, 0.09, 1)
            self.rect = Rectangle(
                pos=root.pos,
                size=root.size
            )

        root.bind(
            pos=self.update_rect,
            size=self.update_rect
        )

        title = Label(
            text="[b]NEXORA[/b]",
            markup=True,
            font_size="42sp",
            color=(0.65, 0.45, 1, 1),
            size_hint=(1, 0.23)
        )

        subtitle = Label(
            text="Learn. Think. Evolve.",
            font_size="17sp",
            color=(0.65, 0.7, 0.85, 1),
            size_hint=(1, 0.1)
        )

        root.add_widget(title)
        root.add_widget(subtitle)

        buttons = [
            "AI Mentor",
            "Learning Hub",
            "My Progress",
            "Daily Missions",
            "Achievements"
        ]

        for item in buttons:
            btn = Button(
                text=item,
                font_size="18sp",
                bold=True,
                background_normal="",
                background_color=(0.27, 0.16, 0.55, 1),
                color=(1, 1, 1, 1),
                size_hint=(1, 0.12)
            )
            root.add_widget(btn)

        return root

    def update_rect(self, instance, value):
        self.rect.pos = instance.pos
        self.rect.size = instance.size


if __name__ == "__main__":
    NexoraApp().run()

