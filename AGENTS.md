# Growcube integration for Home Assistant

HACS custom integration for the Elecrow GrowCube plant watering device. It connects over the local network with the `growcube-client` library, whose source is in the `Python-growcube-client` repo.

## Commands

- Build: none
- Test everything: `.venv/bin/python -m pytest`
- Test one file: `.venv/bin/python -m pytest tests/test_services.py`
- Lint: none set up

Use `.venv`. The `venv` folder has no Home Assistant or pytest in it.

GitHub Actions only runs HACS validation and hassfest, not the tests, so run them before finishing.

## Gotchas

- A GrowCube serves one TCP client at a time. A leaked connection blocks every later attempt, so each failed or cancelled connect must close its socket, and only one reconnect task may run. The phone app and a second Home Assistant also take the slot.
- Protocol changes belong in `growcube-client`. Release it to PyPI first, then raise the pin in `manifest.json` and the version installed in `.venv`.
- For `WateringMode.Scheduled`, `WateringModeCommand` takes the duration in seconds first, then the interval in hours.
- Entity unique IDs start with `growcube_<device id in hex>`. Changing that orphans users' entities.
- Change `strings.json` and `translations/en.json` together. Home Assistant only reads `en.json` for a custom integration, so it needs the literal text where `strings.json` has a `[%key:...%]` reference.
- The release version is `version` in `manifest.json`.
- `copy.sh` copies to a Home Assistant core folder that no longer exists.

## Documentation

- Protocol: https://github.com/jonnybergdahl/Hacking_GrowCube
