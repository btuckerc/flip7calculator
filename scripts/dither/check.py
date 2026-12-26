"""Check generated RGB buffers against the renderer at 26dc138, optionally timing each pass."""

import argparse
import random
import runpy
import statistics
import time
from pathlib import Path

from PIL import Image

renderer = runpy.run_path(str(Path(__file__).resolve().parents[1] / "render-appstore-creative.py"))


def original(raw, seed):
    rng = random.Random(seed)
    _tile = bytes(
        128 + (rng.choice((-1, 1)) if rng.random() < 0.35 else 0)
        for _ in range(128 * 128)
    )
    offsets = [rng.choice((-1, 0, 1)) for _ in range(257)]
    for i in range(0, len(raw), 3):
        d = offsets[(i * 7 + (i // 3) * 13) % 257]
        if d:
            for c in range(3):
                v = raw[i + c] + d
                if 0 <= v <= 255:
                    raw[i + c] = v


def check_case(paths, source, seed, runs):
    samples = {name: [] for name in paths}
    expected = None
    for run in range(runs):
        for name, adjust in paths.items():
            raw = bytearray(source)
            start = time.process_time_ns()
            if adjust is None:
                original(raw, seed)
            else:
                adjust(raw, renderer["dither_shifts"](seed))
            samples[name].append((time.process_time_ns() - start) / 1e6)
            if expected is None:
                expected = raw
            elif raw != expected:
                raise AssertionError(f"{name}: {len(source)} bytes, seed {seed}, run {run}")
    if runs > 1:
        for name, times in samples.items():
            print(len(source) // 3, name, round(statistics.median(times), 3), "CPU ms", flush=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--blood-dither", type=Path)
    parser.add_argument("--benchmark", action="store_true", help="Take three production samples")
    args = parser.parse_args()
    paths = {"original": None, "translate": renderer["translate_rgb"]}
    if args.blood_dither:
        paths["blood"] = renderer["load_blood_dither"](args.blood_dither)
        print("Library bytes", args.blood_dither.stat().st_size)

    for count, seed in [(0, 7), (1, 1), (256, 17), (257, 29), (258, 22), (515, -3)]:
        check_case(paths, random.Random(2).randbytes(3 * count), seed, 1)

    # Exercise both clipping boundaries at every position, including the period seam.
    image = Image.frombytes("RGBA", (258, 2), bytes([0, 254, 255, 42, 255, 1, 0, 0]) * 258)
    expected = bytearray(image.convert("RGB").tobytes())
    original(expected, 7)
    for name, adjust in paths.items():
        if adjust is None:
            continue
        result = renderer["add_subtle_dither"](image, dither=adjust)
        if result != Image.frombytes("RGB", image.size, bytes(expected)).convert("RGBA"):
            raise AssertionError(f"{name}: image mismatch")
        for length in (1, 2, 772, 773):
            try:
                adjust(bytearray(length), renderer["dither_shifts"](7))
            except ValueError:
                continue
            raise AssertionError(f"{name}: accepted incomplete pixel")

    for height, seed in [(1646, 17), (2560, 29)]:
        source = random.Random(2).randbytes(3 * 3840 * height)
        check_case(paths, source, seed, 3 if args.benchmark else 1)
    print("All buffers matched:", ", ".join(paths))


if __name__ == "__main__":
    main()
