"""Every address the site has published keeps working.

Pull requests in other people's projects, search engines and readers' bookmarks point at these pages. An address may
be added to tests/data/published_addresses.txt; none may be taken out."""
import hashlib
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
LIST = ROOT / "tests" / "data" / "published_addresses.txt"
# The first 276 addresses, online on 2026-12-25, as one fingerprint: none may be taken out or renamed.
FIRST_COUNT = 276
FIRST_SHA256 = "8a404231a0a535c61456614b1450a8ad8172651a9a97734b9cdc6579c49af91c"
ADDED_LATER = ("/specials/", "/es-mx/specials/",
               "/essays/capillary-wicking-kelvin-hysteresis-sieve/", "/es-mx/essays/capillary-wicking-kelvin-hysteresis-sieve/",
               "/essays/humid-air-cools-wet-cloth/", "/es-mx/essays/humid-air-cools-wet-cloth/",
               "/space/", "/es-mx/space/",
               "/space/radiation-collapse-spiral-ladder/", "/es-mx/space/radiation-collapse-spiral-ladder/",
               "/space/lunar-base-oxygen-vaults-mobility/", "/es-mx/space/lunar-base-oxygen-vaults-mobility/",
               "/space/relativistic-starflight-starbow-metric-shells/", "/es-mx/space/relativistic-starflight-starbow-metric-shells/",
               "/essays/stronger-wind-feels-warmer/", "/es-mx/essays/stronger-wind-feels-warmer/")  # add here and to the list
# Pages that pull requests in other projects link to, spelled out so an edit to the list cannot lose them.
LINKED_FROM_OUTSIDE = ("essays/bigger-cooler-cools-less", "essays/satellite-that-never-set", "essays/air-pressure-rises-as-you-climb")


class FrozenAddresses(unittest.TestCase):
    def test_every_published_address_still_has_its_page(self) -> None:
        listed = LIST.read_text(encoding="utf-8").split()
        self.assertEqual(len(listed), len(set(listed)))
        first = sorted(set(listed) - set(ADDED_LATER))
        self.assertEqual(len(first), FIRST_COUNT)
        self.assertEqual(hashlib.sha256("\n".join(first).encode()).hexdigest(), FIRST_SHA256, "a published address changed")
        self.assertLessEqual(set(ADDED_LATER), set(listed))
        self.assertEqual([a for a in listed if not (SRC / a.strip("/") / "index.html").is_file()], [])

    def test_every_page_is_on_the_list(self) -> None:
        listed = set(LIST.read_text(encoding="utf-8").split())
        built = {("/" + p.parent.relative_to(SRC).as_posix() + "/").replace("/./", "/") for p in SRC.rglob("index.html")}
        self.assertEqual(sorted(built - listed), [], "add the new address to the list and to ADDED_LATER")

    def test_pages_linked_from_other_projects_name_themselves(self) -> None:
        for path in LINKED_FROM_OUTSIDE:
            for lang in ("", "es-mx/"):
                text = (SRC / lang / path / "index.html").read_text(encoding="utf-8")
                self.assertIn(f'<link rel="canonical" href="https://informatico.ai/{lang}{path}/">', text)
                self.assertIsNone(re.search(r'http-equiv="refresh"|content="[^"]*noindex', text), path)


if __name__ == "__main__":
    unittest.main()
