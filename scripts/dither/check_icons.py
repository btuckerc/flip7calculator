"""Compare optional Blood icon operations with Pillow without writing assets."""

import argparse
import ctypes as c
from pathlib import Path
import random
import runpy
import statistics
import time
import unittest

from PIL import Image

icons = runpy.run_path(str(Path(__file__).resolve().parents[2] / "icon/generate_icon_variants.py"))


class IconChecks(unittest.TestCase):
    def check_images(self, expected, actual):
        self.assertEqual(len(expected), len(actual))
        for a, b in zip(expected, actual):
            self.assertEqual((a.mode, a.size), (b.mode, b.size))
            self.assertTrue(a.tobytes() == b.tobytes(), f"Pixel mismatch at {a.size}")

    def test_fixtures(self):
        rng = random.Random(30)
        for i in range(50):
            w, h = i + 2, i + 1
            image = Image.frombytes("RGB", (w, h), rng.randbytes(w * h * 3))
            if i % 2 == 0:
                image.paste("white", (0, 0, w, h))
            if i % 3 == 0:
                image.paste("black", (0, i, w, h))
            with self.subTest(size=image.size):
                for sat, lum in [(0.07, 220.0), (17 / 255, 120.0), (1, 0)]:
                    self.assertEqual(icons["_tile_bounds"](image, sat, lum), blood.bounds(image, sat, lum))
                crop = icons["crop_to_gradient_tile_square"]
                self.check_images([crop(image)], [crop(image, blood=blood)])
                source = image.convert(["RGBA", "L", "RGB"][i % 3])
                self.check_images(icons["create_icon_pair"](source), blood.variants(source))

    def test_thresholds(self):
        colors = [(v, v, v) for v in range(256)]
        colors += [(r, g, b) for r in (170, 171, 219, 220, 242, 243, 255)
                   for g in (80, 81, 242, 243, 255) for b in (90, 91, 139, 140)]
        image = Image.new("RGB", (len(colors), 1))
        image.putdata(colors)
        self.check_images(icons["create_icon_pair"](image), blood.variants(image))

    def test_rejected_buffers(self):
        src = bytes(6)
        dark = (c.c_uint8 * 6)(*range(6))
        tint = (c.c_uint8 * 6)(*range(6))
        for n, d, t in [(5, 5, 5), (6, 5, 6), (6, 6, 5)]:
            self.assertEqual(blood._call(blood.lib.variant_pair, src, n, dark, d, tint, t), 0)
            self.assertEqual(bytes(dark), bytes(range(6)))
            self.assertEqual(bytes(tint), bytes(range(6)))
        out = (c.c_uint64 * 4)(1, 2, 3, 4)
        for n, width, length in [(6, 0, 4), (5, 1, 4), (6, 3, 4), (6, 2, 3)]:
            self.assertEqual(blood._call(blood.lib.tile_bounds, src, n, width, .07, 220, out, length), 0)
            self.assertEqual(tuple(out), (1, 2, 3, 4))
        with self.assertRaises(ValueError):
            blood.bounds(Image.new("RGBA", (3, 2)), .07, 220)

    def test_artwork(self):
        with Image.open(icons["ORIGINAL_SOURCE"]) as original:
            original.load()
            light = icons["create_light_icon"](original)
            self.check_images([light], [icons["create_light_icon"](original, blood=blood)])
            for name, operation in [
                ("crop", lambda b: [icons["crop_to_gradient_tile_square"](original, blood=b)]),
                ("pair", lambda b: icons["create_icon_pair"](light, blood=b)),
            ]:
                expected = operation(None)
                self.check_images(expected, operation(blood))
                if benchmark:
                    for backend in (None, blood):
                        samples = []
                        for _ in range(5):
                            start = time.process_time_ns()
                            result = operation(backend)
                            samples.append((time.process_time_ns() - start) / 1e6)
                            self.check_images(expected, result)
                        print(name, "Blood" if backend else "Pillow", round(statistics.median(samples), 2), "CPU ms")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--blood-dither", type=Path, required=True)
    parser.add_argument("--benchmark", action="store_true")
    args = parser.parse_args()
    blood = icons["BloodIcons"](args.blood_dither)
    benchmark = args.benchmark
    unittest.main(argv=[__file__])
