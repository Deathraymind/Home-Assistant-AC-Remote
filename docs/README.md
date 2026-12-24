# AC Remote

An infrared remote for Panasonic Eolia air conditioners, controlled from Home
Assistant. It runs ESPHome on a small ESP32 board.

**[Install the firmware from your browser](https://deathraymind.github.io/Home-Assistant-AC-Remote)**

![The finished remote](images/finished.jpg)

<!-- TODO: one or two sentences on why you built it. -->

## Parts

| Qty | Part | Notes |
| --- | --- | --- |
| 1 | Seeed XIAO ESP32-C6 or ESP32-C3 SuperMini | A XIAO ESP32-S3 build exists but is untested |
| 1 | Custom PCB | [`ki-cad-files`](https://github.com/deathraymind/Home-Assistant-AC-Remote/tree/main/ki-cad-files) |
| 1 | 940 nm IR LED, 5 mm | |
| 1 | 2N3904 NPN transistor | Drives the LED |
| 1 | 1 kΩ resistor | Transistor base |
| 1 | 47 Ω resistor | IR LED |
| 1 | Printed enclosure | [`3D-print-files`](https://github.com/deathraymind/Home-Assistant-AC-Remote/tree/main/3D-print-files) |
| 1 | USB-C data cable | Charge-only cables won't flash |

<!-- TODO: add screws, headers and anything else you used. -->

## PCB

| Front | Back |
| --- | --- |
| ![PCB front](images/pcb-front.jpg) | ![PCB back](images/pcb-back.jpg) |

Designed in KiCad. The files are in [`ki-cad-files`](https://github.com/deathraymind/Home-Assistant-AC-Remote/tree/main/ki-cad-files).

The IR pin (GPIO23 on the C6, GPIO5 on the C3) switches the 2N3904 through the 1 kΩ resistor. The transistor
switches the IR LED, which runs from 5 V through the 47 Ω resistor.

<!-- TODO: board size, thickness, and where you ordered it. -->

## Enclosure

![Enclosure in FreeCAD](images/enclosure.jpg)

Designed in FreeCAD. The files are in [`freecad-files`](https://github.com/deathraymind/Home-Assistant-AC-Remote/tree/main/freecad-files), and the printable parts in [`3D-print-files`](https://github.com/deathraymind/Home-Assistant-AC-Remote/tree/main/3D-print-files).

| Setting | Value |
| --- | --- |
| Material | TODO |
| Layer height | TODO |
| Infill | TODO |
| Supports | TODO |

## Build it

### 1. Solder the board

![Soldering the board](images/build-1-solder.jpg)

1. Solder the two resistors.
2. Solder the 2N3904, matching its flat side to the outline on the board.
3. Solder the IR LED. The long leg is positive.
4. Solder the ESP32 board, with its USB port facing the edge of the board.

<!-- TODO: check these steps against your PCB, especially part directions. -->

### 2. Flash and test it

![Flashing and testing](images/build-2-flash.jpg)

1. Plug the board into a computer with a USB data cable.
2. Open the [setup page](https://deathraymind.github.io/Home-Assistant-AC-Remote) in
   Chrome or Edge and click **Install firmware**.
3. Enter your Wi-Fi details when asked.
4. Add it to Home Assistant (next section), then press **IR LED test** on the
   device page. Look at the LED through a phone camera: it should flicker for
   about a second. Some cameras filter out infrared, so try the front one too.

### 3. Close the case

![Fitting the case](images/build-3-case.jpg)

<!-- TODO: how the board sits in the case and how the case closes. -->

## Add it to Home Assistant

1. In Home Assistant, open **Settings > Devices & services**.
2. Add the discovered **AC Remote** within 30 minutes of plugging it in. If setup
   has closed, unplug it and plug it back in.

Home Assistant 2025.9 or later creates the encryption key for you.

You don't need to install anything else to use the remote. To change its
configuration, install ESPHome Device Builder:

- [Install ESPHome in Home Assistant](https://esphome.io/install/)
- [Getting started with ESPHome](https://esphome.io/guides/getting_started_hassio/)
- [Home Assistant's ESPHome integration](https://www.home-assistant.io/integrations/esphome)

## Troubleshooting

- **The computer doesn't see the board:** try another cable. Many only charge.
- **The LED never flickers:** check the LED and transistor directions.
- **The LED flickers but the AC ignores it:** point it at the indoor unit and move
  closer. Other AC models may use a different protocol.
- **Start over:** plug and unplug it five times, leaving it on for a couple of
  seconds each time. This erases its Wi-Fi details and encryption key.

Publishing, encryption details, and adding boards or ACs are covered in
[firmware-notes.md](firmware-notes.md).

## Credits

- [ESPHome](https://esphome.io): the firmware, and the documentation this
  configuration is based on
- [ESP Web Tools](https://github.com/esphome/esp-web-tools): the browser installer
- [HeatpumpIR](https://github.com/ToniA/arduino-heatpumpir) by Toni Arte: AC IR codes
- [ESP-IDF](https://github.com/espressif/esp-idf) by Espressif

UI designed by Claude.
