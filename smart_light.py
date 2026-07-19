"""Smart light device."""

from smart_device import SmartDevice


class SmartLight(SmartDevice):
    """A dimmable light whose brightness is restricted to the range 0 to 100."""

    MIN_BRIGHTNESS = 0
    MAX_BRIGHTNESS = 100

    def __init__(self, name, device_id, brightness=50):
        super().__init__(name, device_id)
        self.__brightness = self.MIN_BRIGHTNESS
        # Assign through the property so the range check runs.
        self.brightness = brightness

    @property
    def brightness(self):
        """Return the current brightness level."""
        return self.__brightness

    @brightness.setter
    def brightness(self, level):
        """Set the brightness, rejecting values outside 0 to 100."""
        if not isinstance(level, int):
            raise ValueError("Brightness must be a whole number.")
        if level < self.MIN_BRIGHTNESS or level > self.MAX_BRIGHTNESS:
            raise ValueError(
                f"Brightness must be between {self.MIN_BRIGHTNESS} "
                f"and {self.MAX_BRIGHTNESS}."
            )
        self.__brightness = level

    def increase_brightness(self, step=10):
        """Raise the brightness, stopping at the maximum allowed level."""
        if not self.power_status:
            print(f"{self.name} is off. Turn it on before adjusting brightness.")
            return

        if self.brightness == self.MAX_BRIGHTNESS:
            print(f"{self.name} is already at maximum brightness.")
            return

        # min() keeps the new value inside the valid range.
        self.brightness = min(self.brightness + step, self.MAX_BRIGHTNESS)
        print(f"{self.name} brightness increased to {self.brightness}.")

    def decrease_brightness(self, step=10):
        """Lower the brightness, stopping at the minimum allowed level."""
        if not self.power_status:
            print(f"{self.name} is off. Turn it on before adjusting brightness.")
            return

        if self.brightness == self.MIN_BRIGHTNESS:
            print(f"{self.name} is already at minimum brightness.")
            return

        self.brightness = max(self.brightness - step, self.MIN_BRIGHTNESS)
        print(f"{self.name} brightness decreased to {self.brightness}.")

    def display_info(self):
        """Show the shared details plus the brightness level."""
        super().display_info()
        print(f"Brightness    : {self.brightness}")
