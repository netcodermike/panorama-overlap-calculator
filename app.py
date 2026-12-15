from fractions import Fraction
from math import ceil, isfinite


def number(value):
    if type(value) not in (int, float) or not isfinite(value):
        raise ValueError("Angles and overlap must be finite numbers")
    return Fraction(str(value))


def display_angles(angles, *, bearings=False):
    rounded = [round(float(angle), 6) for angle in angles]
    if bearings:
        rounded = [angle % 360 for angle in rounded]
    if len(set(rounded)) != len(angles):
        return [float(angle) % 360 if bearings else float(angle) for angle in angles]
    return rounded


def analyze(data):
    fov, arc, overlap = (number(data[field]) for field in ("fieldOfViewDeg", "arcDeg", "minOverlap"))
    if not 0 < fov < 180 or not 0 < arc <= 360 or not 0 <= overlap < 1:
        raise ValueError("Use a field of view below 180 degrees, an arc up to 360, and overlap below 1")
    if arc <= fov:
        angles = [arc / 2]
        result = {"frames": 1, "centerAnglesDeg": display_angles(angles), "actualOverlap": None}
    else:
        loop = arc == 360
        covered = arc if loop else arc - fov
        intervals = ceil(covered / (fov * (1 - overlap)))
        frames = intervals if loop else intervals + 1
        if frames > 10_000:
            raise ValueError("This configuration calls for more than 10,000 frames")
        step = covered / intervals
        start = 0 if loop else fov / 2
        angles = [start + index * step for index in range(frames)]
        result = {
            "frames": frames,
            "centerAnglesDeg": display_angles(angles),
            "actualOverlap": round(float(1 - step / fov), 6),
            "stepDeg": round(float(step), 6) or float(step),
        }
    if "startBearingDeg" in data:
        bearing = number(data["startBearingDeg"])
        result["centerBearingsDeg"] = display_angles([(bearing + angle) % 360 for angle in angles], bearings=True)
    return result


if __name__ == "__main__":
    import json
    from pathlib import Path
    import sys
    try:
        path, = sys.argv[1:]
        result = analyze(json.loads(Path(path).read_text(encoding="utf-8-sig")))
        print(json.dumps(result, ensure_ascii=True, allow_nan=False))
    except (OSError, ValueError, TypeError, KeyError, AttributeError, OverflowError) as error:
        print(f"Invalid input: {error}", file=sys.stderr)
        sys.exit(2)
