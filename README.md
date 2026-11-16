# Panorama Overlap Calculator

Choose an evenly spaced sequence of camera directions for partial or full panoramas.

![Sample run from Panorama Overlap Calculator](docs/demo.webp)

## Run

Install Python 3.11 or newer. Run these commands from the repository root.

```sh
python app.py sample.json
```

Replace `sample.json` with a JSON file following the same structure. The app prints a JSON report to standard output.

Provide horizontal field of view, desired arc, and a fractional minimum overlap below 1. Directions are measured clockwise from the beginning of the target arc. A 360-degree sequence also accounts for overlap across the closing seam.

## Verify

Run `python check.py` with Python 3.11 or newer after the build step when applicable. The check verifies the bundled scenario and confirms that an invalid input returns an error.
