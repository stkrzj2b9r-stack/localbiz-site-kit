import copy
import unittest

from localbiz_site_kit.config import ConfigError, parse_config
from localbiz_site_kit.render import render_html

VALID = {
    "name": "SmileCare Dental Clinic",
    "tagline": "Gentle dentistry",
    "phone": "+91 98765 43210",
    "address": "12 MG Road, Bengaluru",
    "hours": "Mon-Sat 10-8",
    "services": [{"name": "Cleaning", "price": 999, "description": "45 minutes"}],
    "faqs": [{"question": "Walk-ins?", "answer": "Yes."}],
}


class ConfigTests(unittest.TestCase):
    def test_valid_config_normalises_phone(self):
        config = parse_config(copy.deepcopy(VALID))
        self.assertEqual(config.phone, "919876543210")
        self.assertEqual(config.whatsapp_url, "https://wa.me/919876543210")

    def test_missing_field_rejected(self):
        data = copy.deepcopy(VALID)
        del data["phone"]
        with self.assertRaises(ConfigError):
            parse_config(data)

    def test_unknown_field_rejected(self):
        data = copy.deepcopy(VALID)
        data["tracking_id"] = "UA-123"
        with self.assertRaises(ConfigError):
            parse_config(data)

    def test_bad_phone_rejected(self):
        data = copy.deepcopy(VALID)
        data["phone"] = "123"
        with self.assertRaises(ConfigError):
            parse_config(data)

    def test_negative_price_rejected(self):
        data = copy.deepcopy(VALID)
        data["services"][0]["price"] = -1
        with self.assertRaises(ConfigError):
            parse_config(data)

    def test_bad_theme_rejected(self):
        data = copy.deepcopy(VALID)
        data["theme"] = "neon"
        with self.assertRaises(ConfigError):
            parse_config(data)


class RenderTests(unittest.TestCase):
    def test_renders_key_content(self):
        page = render_html(parse_config(copy.deepcopy(VALID)))
        self.assertIn("SmileCare Dental Clinic", page)
        self.assertIn("₹999", page)
        self.assertIn("https://wa.me/919876543210", page)
        self.assertIn('class="skip-link"', page)

    def test_escapes_html_in_config(self):
        data = copy.deepcopy(VALID)
        data["name"] = "<script>alert(1)</script>"
        page = render_html(parse_config(data))
        self.assertNotIn("<script>alert(1)</script>", page)
        self.assertIn("&lt;script&gt;", page)


if __name__ == "__main__":
    unittest.main()
