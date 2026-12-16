"""Start the newsletters that are due, in Toronto time.

GitHub often starts scheduled workflows many hours late, so a cron per newsletter sends emails at
night. Instead, newsletter_scheduler.yml runs this script around the clock: outside the sending
window it does nothing, inside it starts each newsletter whose time has passed and that has not
run since. Only the standard library and the `gh` CLI are needed.
"""

import json
import os
import subprocess
import time
from dataclasses import dataclass
from datetime import datetime, time as clock, timedelta, timezone
from zoneinfo import ZoneInfo

TZ = ZoneInfo("America/Toronto")  # follows daylight saving time
WINDOW_START, WINDOW_END = clock(7, 30), clock(21, 0)
# Newsletters commit to the same history file: leave each one time to push before the next starts.
PAUSE_SECONDS = 240

MON, TUE, WED, THU, FRI, SAT, SUN = range(7)


@dataclass(frozen=True)
class Newsletter:
    workflow: str
    at: clock
    weekday: int | None = None    # weekly
    month_day: int | None = None  # monthly; daily when both are None

    @property
    def grace_days(self) -> int:
        """How many days late it may still be sent, if no check ran on the day itself."""
        if self.month_day is not None:
            return 5
        return 2 if self.weekday is not None else 0

    def last_slot(self, now: datetime) -> datetime | None:
        """Latest planned time that has passed and is still worth sending."""
        for days in range(self.grace_days + 1):
            day = now.date() - timedelta(days=days)
            if self.weekday is not None and day.weekday() != self.weekday:
                continue
            if self.month_day is not None and day.day != self.month_day:
                continue
            slot = datetime.combine(day, self.at, TZ)
            if slot <= now:
                return slot
        return None


NEWSLETTERS = [
    Newsletter("canada_news.yml", clock(7, 30)),
    Newsletter("cve_alerts.yml", clock(10, 0)),
    Newsletter("cloud_news.yml", clock(12, 30), weekday=MON),
    Newsletter("sql_tips.yml", clock(16, 30), weekday=MON),
    Newsletter("network_news.yml", clock(12, 30), weekday=TUE),
    Newsletter("cncf_news.yml", clock(12, 30), weekday=WED),
    Newsletter("bash_tips.yml", clock(16, 30), weekday=WED),
    Newsletter("ai_news.yml", clock(12, 30), weekday=THU),
    Newsletter("python_tips.yml", clock(16, 30), weekday=THU),
    Newsletter("hardware_news.yml", clock(12, 30), weekday=FRI),
    Newsletter("electricity_news.yml", clock(12, 30), weekday=SAT),
    Newsletter("linux_tips.yml", clock(12, 30), weekday=SUN),
    Newsletter("canada_law_news.yml", clock(14, 30), month_day=2),
]


def due(now: datetime, has_run_since) -> list[str]:
    """Workflows to start now. `has_run_since(workflow, slot)` tells if one already ran."""
    now = now.astimezone(TZ)
    if not WINDOW_START <= now.time() < WINDOW_END:
        return []
    slots = [(n.workflow, n.last_slot(now)) for n in NEWSLETTERS]
    return [workflow for workflow, slot in slots if slot and not has_run_since(workflow, slot)]


def gh(*args: str) -> str:
    return subprocess.run(["gh", *args], check=True, stdout=subprocess.PIPE, text=True).stdout


def has_run_since(workflow: str, slot: datetime) -> bool:
    """Any run counts, failed ones included, so a broken newsletter is not restarted all day."""
    since = slot.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    path = f"repos/{os.environ['GITHUB_REPOSITORY']}/actions/workflows/{workflow}/runs"
    reply = gh("api", "--method", "GET", path, "-f", f"created=>={since}", "-f", "per_page=1")
    return json.loads(reply)["total_count"] > 0


def main():
    now = datetime.now(TZ)
    workflows = due(now, has_run_since)
    print(f"{now:%a %Y-%m-%d %H:%M %Z}: {', '.join(workflows) or 'nothing to send'}", flush=True)
    for i, workflow in enumerate(workflows):
        if i:
            time.sleep(PAUSE_SECONDS)
            if datetime.now(TZ).time() >= WINDOW_END:
                print("Sending window closed; stopping.")
                break
        gh("workflow", "run", workflow, "--repo", os.environ["GITHUB_REPOSITORY"], "--ref", "main")
        print(f"Started {workflow}", flush=True)


if __name__ == "__main__":
    main()
