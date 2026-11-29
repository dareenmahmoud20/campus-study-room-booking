import unittest
from datetime import datetime, timedelta

from booking_policy_service.booking_policy import BookingPolicy


class TestBookingPolicy(unittest.TestCase):

    def setUp(self):
        self.policy = BookingPolicy()
        self.currentTime = datetime(2026, 12, 1, 8, 0)

    def test_valid_duration_within_two_hours(self):
        start = self.currentTime + timedelta(hours=3)
        end = start + timedelta(hours=2)

        self.assertTrue(self.policy.validateDuration(start, end))

    def test_reject_duration_over_two_hours(self):
        start = self.currentTime + timedelta(hours=3)
        end = start + timedelta(hours=3)

        self.assertFalse(self.policy.validateDuration(start, end))

    def test_reject_zero_or_negative_duration(self):
        start = self.currentTime + timedelta(hours=3)

        self.assertFalse(self.policy.validateDuration(start, start))
        self.assertFalse(
            self.policy.validateDuration(start, start - timedelta(hours=1))
        )

    def test_requires_two_hours_advance_notice(self):
        valid_start = self.currentTime + timedelta(hours=2)
        too_soon_start = self.currentTime + timedelta(hours=1, minutes=59)

        self.assertTrue(
            self.policy.validateAdvanceNotice(valid_start, self.currentTime)
        )
        self.assertFalse(
            self.policy.validateAdvanceNotice(too_soon_start, self.currentTime)
        )

    def test_rejects_more_than_fourteen_days_ahead(self):
        within_limit = self.currentTime + timedelta(days=14)
        beyond_limit = self.currentTime + timedelta(days=14, seconds=1)

        self.assertTrue(
            self.policy.validateAdvanceLimit(within_limit, self.currentTime)
        )
        self.assertFalse(
            self.policy.validateAdvanceLimit(beyond_limit, self.currentTime)
        )


if __name__ == "__main__":
    unittest.main()