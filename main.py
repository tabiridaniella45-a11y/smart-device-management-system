"""Smart Device Management System.

Entry point of the program. It creates one device of each type, runs a short
demonstration of every method, and then hands control over to a menu-driven
interface.
"""

from security_camera import SecurityCamera
from smart_light import SmartLight
from temperature_sensor import TemperatureSensor


def create_devices():
    """Create and return the devices managed by the system."""
    sensor = TemperatureSensor("Living Room Sensor", "TS-001", 24.0)
    light = SmartLight("Kitchen Light", "SL-002", 40)
    camera = SecurityCamera("Front Door Camera", "SC-003")
    return [sensor, light, camera]


def print_heading(title):
    """Print a title surrounded by separator lines."""
    print("\n" + "-" * 45)
    print(title)
    print("-" * 45)


def run_demonstration(devices):
    """Call every method once so the whole system is exercised at startup."""
    sensor, light, camera = devices

    print_heading("DEMONSTRATION: TEMPERATURE SENSOR")
    sensor.display_info()
    sensor.read_temperature()      # refused while the sensor is off
    sensor.turn_on()
    sensor.read_temperature()
    sensor.turn_off()

    print_heading("DEMONSTRATION: SMART LIGHT")
    light.display_info()
    light.turn_on()
    light.increase_brightness()
    light.decrease_brightness()
    light.turn_off()

    print_heading("DEMONSTRATION: SECURITY CAMERA")
    camera.display_info()
    camera.turn_on()
    camera.start_recording()
    camera.stop_recording()
    camera.turn_off()

    print_heading("DEMONSTRATION: ENCAPSULATION")
    # The private attributes are not reachable from outside the class.
    try:
        print(light.__device_id)
    except AttributeError:
        print("Direct access to __device_id is blocked by encapsulation.")

    # Invalid values are rejected by the property setters.
    try:
        light.brightness = 150
    except ValueError as error:
        print(f"Rejected brightness of 150: {error}")

    try:
        camera.device_id = "   "
    except ValueError as error:
        print(f"Rejected empty device ID: {error}")

    # Valid changes still go through normally.
    light.brightness = 75
    print(f"Brightness set through the property: {light.brightness}")


def select_device(devices):
    """Ask the user to pick a device and return it, or None if cancelled."""
    print("\nAvailable devices:")
    for position, device in enumerate(devices, start=1):
        print(f"  {position}. {device.name} ({device.device_id})")
    print(f"  {len(devices) + 1}. Cancel")

    choice = input("Select a device: ").strip()
    if not choice.isdigit():
        print("Please enter a number.")
        return None

    index = int(choice)
    if 1 <= index <= len(devices):
        return devices[index - 1]

    if index == len(devices) + 1:
        return None

    print("That device does not exist.")
    return None


def find_device(devices, device_type):
    """Return the first device of the given class, or None when absent."""
    for device in devices:
        if isinstance(device, device_type):
            return device
    return None


def handle_display_info(devices):
    """Menu option 1: show the details of a chosen device."""
    device = select_device(devices)
    if device is not None:
        print()
        device.display_info()


def handle_turn_on(devices):
    """Menu option 2: switch a chosen device on."""
    device = select_device(devices)
    if device is not None:
        device.turn_on()


def handle_turn_off(devices):
    """Menu option 3: switch a chosen device off."""
    device = select_device(devices)
    if device is not None:
        device.turn_off()


def handle_read_temperature(devices):
    """Menu option 4: take a reading from the temperature sensor."""
    sensor = find_device(devices, TemperatureSensor)
    if sensor is None:
        print("No temperature sensor is registered.")
    else:
        sensor.read_temperature()


def handle_adjust_brightness(devices):
    """Menu option 5: raise or lower the brightness of the smart light."""
    light = find_device(devices, SmartLight)
    if light is None:
        print("No smart light is registered.")
        return

    print("\n  1. Increase brightness")
    print("  2. Decrease brightness")
    choice = input("Select an action: ").strip()

    if choice == "1":
        light.increase_brightness()
    elif choice == "2":
        light.decrease_brightness()
    else:
        print("Invalid action.")


def handle_recording(devices):
    """Menu option 6: start or stop recording on the security camera."""
    camera = find_device(devices, SecurityCamera)
    if camera is None:
        print("No security camera is registered.")
        return

    print("\n  1. Start recording")
    print("  2. Stop recording")
    choice = input("Select an action: ").strip()

    if choice == "1":
        camera.start_recording()
    elif choice == "2":
        camera.stop_recording()
    else:
        print("Invalid action.")


def show_menu():
    """Print the main menu."""
    print_heading("SMART DEVICE MANAGEMENT SYSTEM")
    print("1. Display Device Information")
    print("2. Turn Device On")
    print("3. Turn Device Off")
    print("4. Read Temperature")
    print("5. Adjust Brightness")
    print("6. Start Recording")
    print("7. Exit")


def run_menu(devices):
    """Loop over the menu until the user chooses to exit."""
    # Each menu number is linked to the function that handles it.
    actions = {
        "1": handle_display_info,
        "2": handle_turn_on,
        "3": handle_turn_off,
        "4": handle_read_temperature,
        "5": handle_adjust_brightness,
        "6": handle_recording,
    }

    while True:
        show_menu()
        choice = input("Enter your choice (1-7): ").strip()

        if choice == "7":
            print("\nExiting the Smart Device Management System. Goodbye.")
            break

        if choice in actions:
            actions[choice](devices)
        else:
            print("Invalid choice. Please enter a number from 1 to 7.")


def main():
    """Set up the devices and start the program."""
    devices = create_devices()
    run_demonstration(devices)
    run_menu(devices)


if __name__ == "__main__":
    main()
