"""Booking-copy regressions use the repository's Python authority-test convention."""
from pathlib import Path
import unittest
ROOT = Path(__file__).resolve().parents[1]

class SchoolBookingHandoffTests(unittest.TestCase):
    def test_static_page_does_not_confirm_an_appointment(self):
        call = (ROOT / 'booking-confirmed-call.html').read_text()
        self.assertIn('Opening this page alone does not confirm a booking', call)
        self.assertNotIn('<h1>Your First Step Call is confirmed', call)

    def test_school_says_training_is_paused(self):
        school = (ROOT / 'schools.html').read_text()
        # Training bookings are paused (CJ, 1 Jan 2027): no quote steps, and the page says so
        self.assertIn("CJ isn't taking training bookings right now, and there is no reopening date yet.", school)
        self.assertNotIn('Ask for a quote', school)
        self.assertNotIn('APC-School-Training-Overview.pdf', school)
        # No prices on the site; schools ask for a quote (CJ, 11 Nov 2026)
        self.assertNotIn('class="school-price"', school)
        self.assertNotIn('About the training scope', school)
