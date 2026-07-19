"""Base class for every device managed by the smart home system."""


class SmartDevice:
    """A generic smart home device.

    The device ID and the power status are private attributes. They can only be
    read or changed through the properties defined below, which apply
    validation before accepting a new value.
    """

    def __init__(self, name, device_id):
        # Public attribute: free to read and change.
        self.name = name

        # Private attributes: name-mangled so they cannot be reached directly
        # from outside the class (device.__device_id raises AttributeError).
        self.__device_id = None
        self.__power_status = False

        # Assign through the property so the validation rules also run here.
        self.device_id = device_id

    # ---------------------------------------------------------------- device_id

    @property
    def device_id(self):
        """Return the device ID."""
        return self.__device_id

    @device_id.setter
    def device_id(self, new_id):
        """Set the device ID after checking that it is not empty."""
        if not isinstance(new_id, str) or new_id.strip() == "":
            raise ValueError("Device ID cannot be empty.")
        self.__device_id = new_id.strip()

    # ------------------------------------------------------------- power_status

    @property
    def power_status(self):
        """Return True when the device is on, False when it is off."""
        return self.__power_status

    @power_status.setter
    def power_status(self, is_on):
        """Set the power status, accepting boolean values only."""
        if not isinstance(is_on, bool):
            raise ValueError("Power status must be True or False.")
        self.__power_status = is_on

    # ------------------------------------------------------------------ methods

    def turn_on(self):
        """Switch the device on."""
        if self.power_status:
            print(f"{self.name} is already on.")
        else:
            self.power_status = True
            print(f"{self.name} has been turned on.")

    def turn_off(self):
        """Switch the device off."""
        if not self.power_status:
            print(f"{self.name} is already off.")
        else:
            self.power_status = False
            print(f"{self.name} has been turned off.")

    def display_info(self):
        """Print the details shared by every device."""
        status = "ON" if self.power_status else "OFF"
        print(f"Device Name   : {self.name}")
        print(f"Device ID     : {self.device_id}")
        print(f"Power Status  : {status}")
