# Firmware notes

One firmware per AC protocol, built for the ESP32-C3 SuperMini, XIAO ESP32-C6 and XIAO ESP32-S3. The web
flasher detects the chip and installs the right one.

## Publish the flasher

1. This folder is `docs/` in the repo. Move `build.yml` to `.github/workflows/` at the
   top of the repo, the only place GitHub looks for it. Push to a public GitHub repo named `Home-Assistant-AC-Remote`, on `main`. If you
   use another name, change `repo` and `pages_url` in `common/core.yaml`.
2. Settings > Pages > Source: **Deploy from a branch**, then `main` and `/docs`.
3. Actions > **Build firmware** > Run workflow, and enter a version such as `1.0.0`.
   Pushing a tag such as `v1.0.0` does the same thing.

The workflow compiles `main`, commits the result to `docs/firmware/`, and republishes the
page. Run `git pull` afterwards. Each new version shows up as a firmware update in
Home Assistant.

The page is at `https://deathraymind.github.io/Home-Assistant-AC-Remote`. The Install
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
The IR pin is GPIO5 on the C3 and GPIO23 on the C6, from the original working configs.
The S3 build uses GPIO6 and is untested.

The web flasher can only tell chips apart, not boards. A XIAO C6 and a SuperMini
C6 look identical to it, so different pins need a separate flasher page.

## Add an AC

Copy `ac/eolia.yaml`, change the climate platform, and add `<ac>-<board>.yaml`
files. The build makes a separate manifest for each AC. Add an install button for
it in `index.html`.

## Build locally

From this folder: `tools/build.py eolia-c6`, or `esphome run eolia-c6.yaml` to flash over USB.

