import re
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

import scheduler

WORKFLOWS = Path(__file__).parent.parent / ".github" / "workflows"


def toronto(*args):
    return datetime(*args, tzinfo=scheduler.TZ)


def simulate(start, days, step_minutes=30):
    """Check regularly and record when each newsletter starts."""
    runs = []
    now = start.astimezone(timezone.utc)
    end = now + timedelta(days=days)
    while now < end:
        ran = lambda w, slot: any(name == w and at >= slot for name, at in runs)
        runs += [(w, now) for w in scheduler.due(now, ran)]
        now += timedelta(minutes=step_minutes)
    return [(w, at.astimezone(scheduler.TZ)) for w, at in runs]


class SchedulerTest(unittest.TestCase):
    def test_nothing_at_night(self):
        never = lambda *_: False
        for hour, minute in [(0, 0), (3, 0), (7, 29), (21, 0), (23, 59)]:
            self.assertEqual(scheduler.due(toronto(2026, 12, 16, hour, minute), never), [])

    def test_one_week_sends_each_newsletter_on_its_day(self):
        runs = simulate(toronto(2026, 12, 14), 7)  # a Monday
        names = [w for w, _ in runs]
        self.assertEqual(names.count("canada_news.yml"), 7)
        self.assertEqual(names.count("cve_alerts.yml"), 7)
        for n in scheduler.NEWSLETTERS:
            if n.weekday is not None:
                # The first two days may catch up on the previous weekend's newsletters.
                on_day = [at for w, at in runs if w == n.workflow and at.weekday() == n.weekday]
                self.assertEqual([at.time() for at in on_day], [n.at], n.workflow)

    def test_sparse_checks_stay_in_the_day_without_duplicates(self):
        runs = simulate(toronto(2026, 12, 14), 28, step_minutes=5 * 60)
        self.assertTrue(all(scheduler.WINDOW_START <= at.time() < scheduler.WINDOW_END for _, at in runs))
        daily = [at.date() for w, at in runs if w == "canada_news.yml"]
        self.assertEqual(len(daily), 28)
        self.assertEqual(len(set(daily)), 28)

    def test_monthly_once(self):
        runs = simulate(toronto(2027, 1, 1), 31)
        law = [at for w, at in runs if w == "canada_law_news.yml"]
        self.assertEqual(law, [toronto(2027, 1, 2, 14, 30)])

    def test_same_local_time_in_summer(self):
        ran = lambda *_: False
        self.assertIn("canada_news.yml", scheduler.due(datetime(2026, 7, 1, 11, 30, tzinfo=timezone.utc), ran))
        self.assertEqual(scheduler.due(datetime(2026, 12, 1, 11, 30, tzinfo=timezone.utc), ran), [])

    def test_every_email_workflow_is_scheduled_here_only(self):
        emails = set()
        for path in WORKFLOWS.glob("*.yml"):
            text = path.read_text(encoding="utf-8")
            if "action-send-mail" in text:
                emails.add(path.name)
                self.assertNotIn("cron:", text, path.name)
                self.assertIn("workflow_dispatch:", text, path.name)
                self.assertRegex(text, re.compile(r'from: ".+ <\$\{\{ secrets\.EMAIL_USERNAME \}\}>"'), path.name)
        self.assertEqual(emails, {n.workflow for n in scheduler.NEWSLETTERS})


if __name__ == "__main__":
    unittest.main()
