# Firmware notes

One firmware per AC protocol, built for XIAO ESP32-C3, C6 and S3. The web
flasher detects the chip and installs the right one.

## Publish the flasher

1. This folder is `docs/` in the repo. Move `build.yml` to `.github/workflows/` at the
   top of the repo, the only place GitHub looks for it. Push to a public GitHub repo named `esphome-ac-remote`, on `main`. If you
   use another name, change `repo` and `pages_url` in `common/core.yaml`.
2. Settings > Pages > Source: **Deploy from a branch**, then `main` and `/docs`.
3. Actions > **Build firmware** > Run workflow, and enter a version such as `1.0.0`.
   Pushing a tag such as `v1.0.0` does the same thing.

The workflow compiles `main`, commits the result to `docs/firmware/`, and republishes the
page. Run `git pull` afterwards. Each new version shows up as a firmware update in
Home Assistant.

The page is at `https://deathraymind.github.io/esphome-ac-remote`. The Install
button works once the first build has finished.

## Encryption key

- There is no key in the binary. Home Assistant (2025.9 or later) generates one
  per device on first connect, and the device saves it to flash.
- Use Home Assistant 2026.11 or later if you can. It sends the key over an
  encrypted session; older versions send it once in plaintext on the LAN.
- Until it is claimed, any client on the same LAN could claim the device first.
  Setup closes after 30 minutes; replugging reopens it.
- Five quick power cycles erase the key and the Wi-Fi details.
- Keyless units still accept unauthenticated local OTA. ESPHome only allows
  mandatory OTA encryption when the key is in the YAML. Adopting the device in
  Device Builder lets the owner add that.

## Add a board

Copy a file in `boards/`, set `ir_pin`, and add a matching `eolia-<board>.yaml`.
Pad D5 on the XIAO boards: C3 = GPIO7, C6 = GPIO23, S3 = GPIO6.

The web flasher can only tell chips apart, not boards. A XIAO C6 and a SuperMini
C6 look identical to it, so different pins need a separate flasher page.

The C3 SuperMini breadboard version uses GPIO5, not the XIAO C3's GPIO7.

## Add an AC

Copy `ac/eolia.yaml`, change the climate platform, and add `<ac>-<board>.yaml`
files. The build makes a separate manifest for each AC. Add an install button for
it in `index.html`.

## Build locally

From this folder: `tools/build.py eolia-c6`, or `esphome run eolia-c6.yaml` to flash over USB.

