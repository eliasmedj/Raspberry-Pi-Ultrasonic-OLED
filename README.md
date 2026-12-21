
# Raspberry Pi 2 Ultrasonic Sensor with OLED Display

A distance measurement project built with Raspberry Pi 2 Model B, HC-SR04 ultrasonic sensor, and a 0.96-inch OLED display.

## Features

- Measures distance using the HC-SR04 ultrasonic sensor.
- Displays distance in centimeters on an OLED screen.
- Updates the measurement every second.
- Prints distance readings in the terminal.

## Hardware Components

- Raspberry Pi 2 Model B
- HC-SR04 Ultrasonic Sensor
- 0.96-inch OLED Display, SH1106, 128x64, I2C
- Jumper wires
- Resistors for the ECHO voltage divider

## Wiring

### HC-SR04 Ultrasonic Sensor

| HC-SR04 | Raspberry Pi |
|---|---|
| VCC | 5V, Pin 2 |
| GND | GND, Pin 6 |
| TRIG | GPIO21, Pin 40 |
| ECHO | GPIO20, Pin 38, through a voltage divider |

Important: The HC-SR04 ECHO signal is typically 5V. Use a voltage divider to reduce the signal to 3.3V before connecting it to the Raspberry Pi GPIO.

### OLED Display

| OLED | Raspberry Pi |
|---|---|
| VCC | 3.3V, Pin 1 |
| GND | GND, Pin 9 |
| SDA | GPIO2, Pin 3 |
| SCL | GPIO3, Pin 5 |

## Software Requirements

- Raspberry Pi OS
- Python 3
- gpiozero
- lgpio
- luma.oled
- Pillow

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/Raspberry-Pi-Ultrasonic-OLED.git
cd Raspberry-Pi-Ultrasonic-OLED
```

Install the required system packages:

```bash
sudo apt update
sudo apt install python3-gpiozero python3-lgpio python3-pil python3-pip
```

Create and activate a virtual environment:

```bash
python3 -m venv --system-site-packages oled-env
source oled-env/bin/activate
```

Install the OLED library:

```bash
pip install luma.oled
```

## Run the Project

```bash
python3 main.py
```

Press `Ctrl + C` to stop the program.

## How It Works

1. The Raspberry Pi sends a trigger signal to the HC-SR04.
2. The sensor sends an ultrasonic pulse.
3. The Raspberry Pi measures the echo duration.
4. GPIO Zero calculates the distance.
5. The OLED display shows the distance in centimeters.
6. The program repeats the measurement every second.

## Project Structure

```text
Raspberry-Pi-Ultrasonic-OLED/
├── main.py
├── README.md
├── requirements.txt
└── .gitignore
```

## Author

Elias Medjdoub

GitHub: https://github.com/eliasmedj
