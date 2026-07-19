"""Temperature sensor device."""

import random

from smart_device import SmartDevice


class TemperatureSensor(SmartDevice):
    """A sensor that reports the temperature of the room it is placed in."""

    def __init__(self, name, device_id, temperature=25.0):
        super().__init__(name, device_id)
        self.temperature = temperature

    def read_temperature(self):
        """Take a new reading and return it, or None when the sensor is off."""
        if not self.power_status:
            print(f"{self.name} is off. Turn it on before taking a reading.")
            return None

        # A real sensor would query its hardware. Here the reading is simulated
        # by moving the last value slightly up or down.
        self.temperature = round(self.temperature + random.uniform(-1.5, 1.5), 1)
        print(f"{self.name} reads {self.temperature} degrees Celsius.")
        return self.temperature

    def display_info(self):
        """Show the shared details plus the last temperature reading."""
        super().display_info()
        print(f"Temperature   : {self.temperature} degrees Celsius")
