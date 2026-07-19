# Smart Device Management System

An object oriented Python program that manages the devices of a smart home,
written for the EL 162 / 234 Object Oriented Programming mini project.

## About the Project

Every device in the home shares the same core information (a name, a device ID
and a power status), but each type adds its own capability: a camera records
video, a light dims up and down, and a sensor reports the room temperature.

The device ID and the power status are kept private and can only be changed
through validated properties, so the system cannot be put into an invalid state.

## Concepts Demonstrated

Classes and objects, constructors, methods, inheritance with `super()`,
encapsulation with private attributes and the `@property` decorator, plus
loops, conditionals and functions in the menu interface.

## Class Structure

`SmartDevice` is the parent class. It holds the public `name` attribute, the
private `__device_id` and `__power_status` attributes, and the `turn_on()`,
`turn_off()` and `display_info()` methods.

Three child classes inherit from it and call `super().__init__()` to set up the
inherited attributes:

| Class | Adds | Methods |
| --- | --- | --- |
| `SecurityCamera` | `recording_status` | `start_recording()`, `stop_recording()` |
| `SmartLight` | `brightness` | `increase_brightness()`, `decrease_brightness()` |
| `TemperatureSensor` | `temperature` | `read_temperature()` |

## Encapsulation

The private attributes cannot be reached from outside their class, so
`light.__device_id` raises an `AttributeError`. All access goes through
properties that reject invalid values with a `ValueError`:

- A device ID cannot be empty.
- The power status must be a boolean value.
- Brightness must be a whole number between 0 and 100.

## Files

- `smart_device.py` - the `SmartDevice` parent class
- `security_camera.py`, `smart_light.py`, `temperature_sensor.py` - the child classes
- `main.py` - creates the devices, runs a demonstration and drives the menu

## How to Run

Python 3.6 or later is required. No external libraries are needed.

Open a terminal in the project folder and run:

```
python main.py
```

The program first demonstrates every method on one temperature sensor, one
smart light and one security camera, then shows a menu:

```
1. Display Device Information
2. Turn Device On
3. Turn Device Off
4. Read Temperature
5. Adjust Brightness
6. Start Recording
7. Exit
```

Enter a number and press Enter. Options 1 to 3 ask which device to act on, and
options 5 and 6 ask which action to take. A device must be turned on before it
can take a reading, change brightness or record.
