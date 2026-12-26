"""Every address the site has published keeps working.

Pull requests in other people's projects, search engines and readers' bookmarks point at these pages. An address may
be added to tests/data/published_addresses.txt; none may be taken out."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
LIST = ROOT / "tests" / "data" / "published_addresses.txt"
FIRST_LIST = 276  # the pages online on 2026-12-25
# Pages that pull requests in other projects link to, spelled out so an edit to the list cannot lose them.
LINKED_FROM_OUTSIDE = ("essays/bigger-cooler-cools-less", "essays/satellite-that-never-set", "essays/air-pressure-rises-as-you-climb")


class FrozenAddresses(unittest.TestCase):
    def test_every_published_address_still_has_its_page(self) -> None:
        listed = LIST.read_text(encoding="utf-8").split()
        self.assertEqual(len(listed), len(set(listed)))
        self.assertGreaterEqual(len(listed), FIRST_LIST)
        self.assertEqual([a for a in listed if not (SRC / a.strip("/") / "index.html").is_file()], [])

    def test_every_page_is_on_the_list(self) -> None:
        listed = set(LIST.read_text(encoding="utf-8").split())
        built = {("/" + p.parent.relative_to(SRC).as_posix() + "/").replace("/./", "/") for p in SRC.rglob("index.html")}
        self.assertEqual(sorted(built - listed), [], "add the new address to tests/data/published_addresses.txt")

    def test_pages_linked_from_other_projects_name_themselves(self) -> None:
        for path in LINKED_FROM_OUTSIDE:
            for lang in ("", "es-mx/"):
                text = (SRC / lang / path / "index.html").read_text(encoding="utf-8")
                self.assertIn(f'<link rel="canonical" href="https://informatico.ai/{lang}{path}/">', text)
                self.assertIsNone(re.search(r'http-equiv="refresh"|content="[^"]*noindex', text), path)


if __name__ == "__main__":
    unittest.main()
