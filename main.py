from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.clock import Clock
import random


class DashboardApp(App):

    def build(self):

        self.layout = BoxLayout(
            orientation='vertical',
            padding=20,
            spacing=20
        )

        # Speed Label
        self.speed_label = Label(
            text="Speed: 0 km/h",
            font_size=28
        )

        # Fuel Label
        self.fuel_label = Label(
            text="Fuel Level: 100%",
            font_size=24
        )

        # Battery Label
        self.battery_label = Label(
            text="Battery Status: 100%",
            font_size=24
        )

        # Update Button
        update_button = Button(
            text="Update Vehicle Data",
            size_hint=(1, 0.2),
            font_size=22
        )

        update_button.bind(on_press=self.update_data)

        # Add Widgets
        self.layout.add_widget(self.speed_label)
        self.layout.add_widget(self.fuel_label)
        self.layout.add_widget(self.battery_label)
        self.layout.add_widget(update_button)

        # Automatic Timer Update Every 3 Seconds
        Clock.schedule_interval(self.auto_update, 3)

        return self.layout

    # Button Click Update
    def update_data(self, instance):

        speed = random.randint(0, 180)
        fuel = random.randint(10, 100)
        battery = random.randint(20, 100)

        self.speed_label.text = f"Speed: {speed} km/h"
        self.fuel_label.text = f"Fuel Level: {fuel}%"
        self.battery_label.text = f"Battery Status: {battery}%"

    # Timer Update
    def auto_update(self, dt):
        self.update_data(None)


if __name__ == "__main__":
    DashboardApp().run()
