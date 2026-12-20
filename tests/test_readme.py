from html.parser import HTMLParser
from pathlib import Path
import unittest
from urllib.parse import urlparse


class ImageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.images = []

    def handle_starttag(self, tag, attrs):
        if tag == "img":
            self.images.append(dict(attrs))


class ReadmeAccessibilityTests(unittest.TestCase):
    def test_technology_badges_have_text_alternatives(self):
        parser = ImageParser()
        parser.feed((Path(__file__).resolve().parents[1] / "README.md").read_text())
        badges = [
            image for image in parser.images
            if urlparse(image.get("src", "")).hostname == "img.shields.io"
        ]
        self.assertTrue(badges, "Expected profile badges in the README")
        missing = [image["src"] for image in badges if not image.get("alt", "").strip()]
        self.assertEqual(missing, [], "Badges must expose their labels to screen readers")


if __name__ == "__main__":
    unittest.main()
