"""Security camera device."""

from smart_device import SmartDevice


class SecurityCamera(SmartDevice):
    """A camera that can record video while it is powered on."""

    def __init__(self, name, device_id, recording_status=False):
        # super() initialises the attributes inherited from SmartDevice.
        super().__init__(name, device_id)
        self.recording_status = recording_status

    def start_recording(self):
        """Begin recording, provided the camera is switched on."""
        if not self.power_status:
            print(f"{self.name} is off. Turn it on before recording.")
        elif self.recording_status:
            print(f"{self.name} is already recording.")
        else:
            self.recording_status = True
            print(f"{self.name} has started recording.")

    def stop_recording(self):
        """Stop an ongoing recording."""
        if not self.recording_status:
            print(f"{self.name} is not recording.")
        else:
            self.recording_status = False
            print(f"{self.name} has stopped recording.")

    def display_info(self):
        """Show the shared details plus the recording state."""
        super().display_info()
        state = "Recording" if self.recording_status else "Not recording"
        print(f"Camera State  : {state}")
