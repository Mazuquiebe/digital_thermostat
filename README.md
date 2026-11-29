# Digital Thermostat - Work in Progress | VERSION: 1.00

Experimental MicroPython firmware for a temperature controller based on the Raspberry Pi Pico. The project reads a thermistor, displays the reading on a four-digit TM1637 display, and controls an output for a compressor.

## Hardware

| Component | GPIO |
| --- | ---: |
| TM1637 display - CLK | 0 |
| TM1637 display - DIO | 1 |
| Compressor control output | 2 |
| Main thermistor (ADC) | 26 |
| Defrost sensor (ADC) | 27 |
| +, -, mode, and set buttons | 6, 7, 8, and 9 |

The thermistor should be connected in a voltage divider compatible with the Pico's ADC inputs. The conversion in [thermistor.py](./thermistor.py) uses a 3.3 V supply, a 10 kΩ reference resistor, and specific Steinhart-Hart constants; adjust these constants if you use a different sensor.

**Safety:** Never connect a compressor directly to a Pico GPIO pin. Use a properly rated, isolated driver, and take appropriate precautions when working with mains voltage.

## Setup

1. Install the appropriate MicroPython firmware on the Raspberry Pi Pico.
2. Copy the project's `.py` files to the device, keeping them in the same folder. `tm1637.py` is included.
3. Run `main.py` on the device. If it is placed in the root of the Pico's filesystem, MicroPython may also run it at startup.

There are no third-party dependencies beyond MicroPython. The project uses MicroPython modules such as `machine`, `utime`, and `asyncio` (where provided by the firmware).

## Current behavior

The main program initializes the display, compressor, menu, settings, and temperature controller. It reads the main thermistor on GPIO 26 and converts its ADC value to Celsius.

The controller turns the compressor on through GPIO 2 when the temperature exceeds `target_temperature + hysteresis`. The compressor implementation uses active-low output: `turn_on()` drives GPIO 2 low, while `turn_off()` drives it high. Compressor state is tracked through the `status` property.

The loop prints controller status and scrolls the temperature and status message across the TM1637 display. The display string includes the measured temperature and an on/off compressor indicator.

### Settings

[settings.py](./settings.py) defines these controller parameters:

| Parameter | Purpose |
| --- | --- |
| `password` | Menu access/configuration password |
| `target_temperature` | Desired temperature |
| `maximum_permitted_temperature` | Upper temperature limit |
| `minimum_permitted_temperature` | Lower temperature limit |
| `hysteresis` | Temperature band used to avoid rapid compressor switching |
| `defrost_interval` | Time between defrost cycles |
| `defrost_duration` | Length of a defrost cycle |

Creating a `Settings` object writes its current parameters to [settings.json](./settings.json). The main program loads the target temperature and hysteresis from that JSON file. The menu currently provides a basic button and display interface, but does not yet implement the complete settings workflow.

### Prototype limitations

- The measured temperature is read once before the loop rather than refreshed continuously.
- The current loop has no complete hysteresis shutdown condition; it does not call `turn_off()` for temperatures below the threshold.
- The defrost sensor and defrost interval/duration settings are not yet used by the control cycle.
- The menu and settings button logic are incomplete.
- The compressor hardware must include appropriate isolation and electrical protection.

## Project structure

- `main.py` - initializes the components and runs the main loop.
- `temperatureController.py` - reads the sensors and converts readings to Celsius.
- `thermistor.py` - calculates temperature from the divider voltage.
- `compressor.py` - controls the compressor GPIO output and tracks its status.
- `display.py` and `tm1637.py` - display interface and driver.
- `menu.py` - initial implementation of the button and menu interface.
- `settings.py` and `settings.json` - controller settings.
