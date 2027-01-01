"""Public pages match the offer ladder approved on 2026-10-20 (see CLAUDE.md)."""

import json
import re
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

PAYMENT_LINE = (
    "CJ confirms fit and availability first, then sends payment details privately. "
    "Malaysia: bank transfer or DuitNow QR. Other countries: from your own Wise account or by international bank transfer."
)

DROPPED_OFFERS = re.compile(
    r"One-Concern|RM ?350\b|RM ?1,?800\b|Founding Live Session|Community Programme Ideas|RM ?950\b|"
    r"3-Session Starter|RM ?2,?500\b|Quick Clarity|Full Implementation|Progress Check Call|"
    r"Parent Strategy Session|Focused Parent Support|parent-strategy-session",
    re.I,
)

UNAPPROVED_PAYMENT = re.compile(r"paypal|stripe|crypto", re.I)

PRICES = {
    # schools.html: no prices on the page since 11 Nov 2026; schools ask for a quote
    # index.html and teacher-talk.html: no prices in this version (see test_no_prices_on_view)
}


def public_pages():
    script = "import('./scripts/build-site.mjs').then(m=>console.log(JSON.stringify(m.PUBLIC_FILES)))"
    files = json.loads(subprocess.run(["node", "-e", script], cwd=ROOT, check=True, capture_output=True, text=True).stdout)
    return [f for f in files if f.endswith(".html") and not f.startswith(("content-os/", "pathways-lab/"))]


def read(name):
    return (ROOT / name).read_text(encoding="utf-8")


class CurrentOffers(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pages = {name: read(name) for name in public_pages()}

    def test_public_pages_found(self):
        self.assertGreaterEqual(len(self.pages), 25)

    def test_dropped_offers_are_not_reintroduced(self):
        for name, html in self.pages.items():
            with self.subTest(page=name):
                self.assertIsNone(DROPPED_OFFERS.search(html))

    def test_only_approved_payment_methods(self):
        for name, html in self.pages.items():
            with self.subTest(page=name):
                self.assertIsNone(UNAPPROVED_PAYMENT.search(html))

    def test_only_the_free_first_step_call_is_booked_through_cal(self):
        for name, html in self.pages.items():
            for slug in re.findall(r"cal\.com/autismpathwaysconsulting/([a-z0-9-]+)", html):
                with self.subTest(page=name):
                    self.assertEqual(slug, "first-step-call")

    def test_payment_line_sits_beside_booking(self):
        # Training enquiries are paused (CJ, 1 Jan 2027), so only the payment page keeps the line
        for name in ["pay/index.html"]:
            with self.subTest(page=name):
                self.assertIn(PAYMENT_LINE, re.sub(r"\s+", " ", self.pages[name]))

    def test_approved_prices(self):
        for name, prices in PRICES.items():
            for price in prices:
                with self.subTest(page=name, price=price):
                    self.assertIn(price, self.pages[name])

    def test_no_prices_on_view(self):
        for name in ["index.html", "teacher-talk.html"]:
            with self.subTest(page=name):
                self.assertNotRegex(self.pages[name], r"(?:RM|S\$|SGD|USD) ?\d|\$\d")

    def test_services_are_paused_everywhere(self):
        # CJ, 1 Jan 2027: services paused. No page may send a parent or school to a call, quote or intake.
        for name, html in self.pages.items():
            with self.subTest(page=name):
                self.assertNotRegex(html, r'href="(?:https://cal\.com|/go/first-step-call|/go/quote|/#advisory|/#home-support)')
                self.assertNotRegex(html, r"Book a free|Request a private|Ask for a training quote")
        for name in ["index.html", "links.html", "go/first-step-call.html", "thank-you/index.html"]:
            with self.subTest(page=name):
                self.assertIn("I'm not taking new families right", (ROOT / name).read_text(encoding="utf-8"))
        for name in ["schools.html", "teacher-talk.html"]:
            with self.subTest(page=name):
                self.assertIn("CJ isn't taking training bookings right now", self.pages[name])
                self.assertNotIn("<form", self.pages[name])

    def test_quick_check_is_the_header_call_to_action(self):
        for name, html in self.pages.items():
            if 'class="apc-shell-start"' in html:
                with self.subTest(page=name):
                    self.assertRegex(html, r'<a class="apc-shell-start" href="/big-reactions-quick-check"><span class="apc-cta-long">Get the free Quick Check</span><span class="apc-cta-short">Quick Check</span></a>')


if __name__ == "__main__":
    unittest.main()
