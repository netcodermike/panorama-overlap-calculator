from math import ceil, isfinite


def analyze(data):
    fov, arc, overlap = (data[field] for field in ("fieldOfViewDeg", "arcDeg", "minOverlap"))
    if any(type(value) not in (int, float) or not isfinite(value) for value in (fov, arc, overlap)):
        raise ValueError("Angles and overlap must be finite numbers")
    if not 0 < fov < 180 or not 0 < arc <= 360 or not 0 <= overlap < 1:
        raise ValueError("Use a field of view below 180 degrees, an arc up to 360, and overlap below 1")
    max_step = fov * (1 - overlap)
    if arc <= fov:
        return {"frames": 1, "centerAnglesDeg": [round(arc / 2, 6)], "actualOverlap": None}
    loop = arc == 360
    covered = arc if loop else arc - fov
    intervals = ceil(covered / max_step)
    frames = intervals if loop else intervals + 1
    if frames > 10000:
        raise ValueError("This configuration calls for more than 10,000 frames")
    step = covered / intervals
    start = 0 if loop else fov / 2
    return {"frames": frames, "centerAnglesDeg": [round(start + index * step, 6) for index in range(frames)],
            "actualOverlap": round(1 - step / fov, 6), "stepDeg": round(step, 6)}

if __name__ == "__main__":
    import json
    from pathlib import Path
    import sys
    try:
        path, = sys.argv[1:]
        result = analyze(json.loads(Path(path).read_text(encoding="utf-8")))
        print(json.dumps(result, ensure_ascii=True, allow_nan=False))
    except (OSError, ValueError, TypeError, KeyError, AttributeError, OverflowError) as error:
        print(f"Invalid input: {error}", file=sys.stderr)
        sys.exit(2)
