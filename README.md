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

Provide an optional startBearingDeg to get compass bearings, with 0° north and values increasing clockwise. The centerBearingsDeg output wraps through 0° when crossing north. Relative centerAnglesDeg are still measured from the start of the panorama.

## Verify

Run `python check.py` with Python 3.11 or newer after the build step when applicable. The check exercises the bundled scenario and boundary cases through the command-line interface.
