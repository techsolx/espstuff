# Name of Project

ESP32 and ESP8266 firmware testing with Micropython

## Getting Started

Get an ESP chip, flash it with Micropython, using [esptool](https://docs.espressif.com/projects/esptool/en/latest/esp32/installation.html)

### Assumptions:
* You have a micropython flashed ESP32/ESP8266 style chip
* [Micropython](https://micropython.org/)

### Description

File structure layout:

```bash

├── app
│   └── 8266-Troubleshoot.py
├── esp32_firmware
│   └── ESP32_GENERIC-20260824-v1.29.0.bin
├── esp8266_firmware
│   └── ESP8266_GENERIC-20260824-v1.29.0.bin
├── esptool_commands
│   └── esptool_commands.txt
├── LICENSE
├── README.md
└── requirements.txt
```

The ESP8266 I am using are a [WEMOS D1 Mini](https://www.wemos.cc/en/latest/d1/d1_mini.html)
Flashed with [Micropython](https://micropython.org/download/?mcu=esp8266)

The ESP32 I am using are ESP WROOM 32
Flashed with [Micropython](https://micropython.org/download/ESP32_GENERIC/)

## Running the tests

Run tests to ensure that required is installed.

## Versioning

The more I look the more I am a fan of semver...

## Authors

* **John MacTavish** - *Initial work* -
[TechSolX](https://github.com/techsolx)

See also the list of
[contributors](https://github.com/techsolx/espstuff/graphs/contributors)
who participated in this project.

## License

This project is licensed under the MIT License - see the
[LICENSE](LICENSE) file for details

## Acknowledgments

* Excellent documentation from the Micropython team.
* Stack Overflow for all the other stuff I can't remember.
