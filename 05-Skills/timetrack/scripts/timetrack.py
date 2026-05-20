#!/usr/bin/env python3
"""Time tracking: fetch client events from Google Calendar by color."""

import argparse
import json
import math
import subprocess
import sys
from collections import defaultdict
from datetime import date, datetime
from pathlib import Path

import yaml

CONFIG_PATH = Path(__file__).parent / "clients.yaml"
INVOICE_DIR = Path.home() / "Documents" / "Work" / "01-Tasks"


def load_clients(filter_short=None):
    """Load client definitions from clients.yaml, optionally filtered by short code."""
    try:
        with open(CONFIG_PATH, encoding="utf-8") as f:
            config = yaml.safe_load(f) or {}
    except OSError as exc:
        raise RuntimeError(f"Failed to read config file: {CONFIG_PATH}") from exc
    except yaml.YAMLError as exc:
        raise RuntimeError(f"Failed to parse YAML in {CONFIG_PATH}: {exc}") from exc

    clients = config.get("clients")
    if not isinstance(clients, list):
        raise ValueError(f"Invalid config: expected 'clients' list in {CONFIG_PATH}")

    normalized_clients = []
    required = ("name", "short", "color_id")
    for idx, client in enumerate(clients, start=1):
        if not isinstance(client, dict):
            raise ValueError(f"Invalid config: client entry #{idx} must be an object")

        missing = [key for key in required if key not in client]
        if missing:
            missing_list = ", ".join(missing)
            raise ValueError(
                f"Invalid config: client entry #{idx} is missing required keys: {missing_list}"
            )

        name = str(client["name"]).strip()
        short = str(client["short"]).strip()
        color_id = str(client["color_id"]).strip()
        if not name or not short or not color_id:
            raise ValueError(
                f"Invalid config: client entry #{idx} has empty required values"
            )
        normalized_clients.append({"name": name, "short": short, "color_id": color_id})

    clients = normalized_clients
    if filter_short:
        clients = [c for c in clients if c["short"].upper() == filter_short.upper()]
    return clients


def positive_months(value):
    """Argparse type for positive month counts."""
    months = int(value)
    if months < 1:
        raise argparse.ArgumentTypeError("--months must be a positive integer")
    return months


def parse_args():
    parser = argparse.ArgumentParser(
        description="Multi-client time tracking from Google Calendar."
    )
    parser.add_argument(
        "--months",
        type=positive_months,
        default=2,
        help="Number of months to look back (default: 2)",
    )
    parser.add_argument(
        "--client",
        default=None,
        help="Filter to specific client by short code (e.g., EB)",
    )
    return parser.parse_args()


def compute_date_range(months_back):
    """Calculate --from/--to dates from months count."""
    today = date.today()
    month = today.month - months_back
    year = today.year
    while month <= 0:
        month += 12
        year -= 1
    from_date = date(year, month, 1).isoformat()
    to_date = today.isoformat()
    return from_date, to_date


def fetch_events_json(from_date, to_date):
    """Call gws CLI and return list of event dicts."""
    params = json.dumps({
        "calendarId": "primary",
        "timeMin": f"{from_date}T00:00:00Z",
        "timeMax": f"{to_date}T23:59:59Z",
        "singleEvents": True,
        "orderBy": "startTime",
        "maxResults": 2500,
    })
    result = subprocess.run(
        ["gws", "calendar", "events", "list", "--params", params, "--page-all"],
        capture_output=True,
        text=True,
        check=True,
    )
    # --page-all outputs NDJSON (one JSON object per page)
    all_events = []
    for line in result.stdout.strip().splitlines():
        if not line.strip():
            continue
        page = json.loads(line)
        all_events.extend(page.get("items", []))
    return all_events


def parse_day_fraction(title, short, name):
    """Parse day fraction from event title. Returns float (0.25, 0.5, 0.75, 1.0).

    Strips client-specific prefixes (short code and full name) before parsing.
    """
    t = title.strip().upper()
    for prefix in (short.upper(), name.upper()):
        if t.startswith(prefix):
            t = t[len(prefix):]
            break
    rest = t.strip().lstrip("-").lstrip(":").strip()
    if not rest:
        return 1.0
    fraction_map = {"1/4": 0.25, "1/2": 0.5, "3/4": 0.75}
    for frac, val in fraction_map.items():
        if rest.startswith(frac):
            return val
    return 1.0


def process_events(events, color_id, short, name):
    """Process calendar events into days and hours by month for a given color_id."""
    days_by_month = defaultdict(list)   # month_key -> [(date, fraction, label)]
    hours_accumulator = defaultdict(float)  # (month_key, date_str) -> raw_hours
    hours_labels = {}  # (month_key, date_str) -> date label

    for event in events:
        if str(event.get("colorId") or "") != str(color_id):
            continue

        title = event.get("summary", "")
        start_obj = event.get("start", {})
        end_obj = event.get("end", {})

        if "date" in start_obj and "dateTime" not in start_obj:
            # All-day event
            start_str = start_obj["date"]
            dt = datetime.strptime(start_str, "%Y-%m-%d")
            month_key = dt.strftime("%Y-%m")
            fraction = parse_day_fraction(title, short, name)
            label = dt.strftime("%a, %d.%b")
            if fraction != 1.0:
                label += f" - {fraction} day"
            else:
                label += " - 1 day"
            days_by_month[month_key].append((dt, fraction, label))
        else:
            # Timed event
            start_str = start_obj.get("dateTime", "")
            end_str = end_obj.get("dateTime", "")
            if not start_str or not end_str:
                continue
            start_dt = datetime.fromisoformat(start_str.replace("Z", "+00:00"))
            end_dt = datetime.fromisoformat(end_str.replace("Z", "+00:00"))
            duration = (end_dt - start_dt).total_seconds() / 3600
            local_date = start_dt.date().isoformat()
            month_key = start_dt.strftime("%Y-%m")
            hours_accumulator[(month_key, local_date)] += duration
            if (month_key, local_date) not in hours_labels:
                hours_labels[(month_key, local_date)] = start_dt.strftime("%a, %d.%b")

    hours_by_month = defaultdict(list)
    for (month_key, date_str), raw_hours in hours_accumulator.items():
        ceiled = math.ceil(raw_hours)
        label = f"{hours_labels[(month_key, date_str)]} - {ceiled}h"
        sort_key = datetime.strptime(date_str, "%Y-%m-%d")
        hours_by_month[month_key].append((sort_key, ceiled, label))

    return days_by_month, hours_by_month


def format_month(key):
    dt = datetime.strptime(key, "%Y-%m")
    return dt.strftime("%B %Y")


def write_invoice_file(all_client_data):
    """Write a single Markdown file with a spreadsheet-style table (months as columns)."""
    all_months = set()
    for _name, short, days, hours in all_client_data:
        all_months.update(days.keys())
        all_months.update(hours.keys())

    if not all_months:
        return

    sorted_months = sorted(all_months)
    month_names = [datetime.strptime(m, "%Y-%m").strftime("%b %Y") for m in sorted_months]

    header = "| Month | " + " | ".join(month_names) + " |"
    separator = "|-------|" + "|".join("-" * max(len(n) + 2, 10) for n in month_names) + "|"

    lines = [header, separator]

    for client_name, client_short, days_by_month, hours_by_month in all_client_data:
        # Row 1: no. of days (bold totals)
        day_totals = []
        for m in sorted_months:
            if m in days_by_month:
                total = sum(e[1] for e in days_by_month[m])
                total_str = str(int(total)) if total == int(total) else str(total)
                day_totals.append(f"**{total_str}**")
            else:
                day_totals.append("")
        lines.append(f"| **{client_short} - days** | " + " | ".join(day_totals) + " |")

        # Row 2: actual days (line-break-separated list)
        day_details = []
        for m in sorted_months:
            if m in days_by_month:
                entries = sorted(days_by_month[m], key=lambda x: x[0])
                day_details.append("<br>".join(f"- {e[2]}" for e in entries))
            else:
                day_details.append("")
        lines.append(f"| {client_short} - days | " + " | ".join(day_details) + " |")

        # Row 3: no. of hours (bold totals)
        hour_totals = []
        for m in sorted_months:
            if m in hours_by_month:
                total = sum(e[1] for e in hours_by_month[m])
                hour_totals.append(f"**{total}**")
            else:
                hour_totals.append("")
        lines.append(f"| **{client_short} - hours** | " + " | ".join(hour_totals) + " |")

        # Row 4: actual hours (line-break-separated list)
        hour_details = []
        for m in sorted_months:
            if m in hours_by_month:
                entries = sorted(hours_by_month[m], key=lambda x: x[0])
                hour_details.append("<br>".join(f"- {e[2]}" for e in entries))
            else:
                hour_details.append("")
        lines.append(f"| {client_short} - hours | " + " | ".join(hour_details) + " |")

    lines.append("")

    today = date.today()
    filepath = INVOICE_DIR / f"{today.isoformat()}-timetracking.md"
    INVOICE_DIR.mkdir(parents=True, exist_ok=True)

    # Delete previous timetracking files
    for old_file in INVOICE_DIR.glob("*-timetracking.md"):
        if old_file != filepath:
            old_file.unlink()

    filepath.write_text("\n".join(lines))
    return filepath


def render_client_summary(days_by_month, client_name):
    """Render a one-line terminal summary: latest month's day total for a client."""
    if not days_by_month:
        return f"{client_name}: no events"
    latest_month = sorted(days_by_month)[-1]
    total = sum(e[1] for e in days_by_month[latest_month])
    total_str = str(int(total)) if total == int(total) else str(total)
    return f"{client_name} - {format_month(latest_month)}: {total_str} days"


def main():
    args = parse_args()
    try:
        clients = load_clients(args.client)
    except (RuntimeError, ValueError) as exc:
        print(exc, file=sys.stderr)
        sys.exit(1)

    if not clients:
        print(f"No client found with short code '{args.client}'.", file=sys.stderr)
        sys.exit(1)

    from_date, to_date = compute_date_range(args.months)
    try:
        events = fetch_events_json(from_date, to_date)
    except subprocess.CalledProcessError as exc:
        print(f"Failed to fetch calendar events: {exc.stderr}", file=sys.stderr)
        sys.exit(1)
    except (json.JSONDecodeError, KeyError) as exc:
        print(f"Failed to parse calendar response: {exc}", file=sys.stderr)
        sys.exit(1)

    all_client_data = []
    for client in clients:
        color_id = client["color_id"]
        short = client["short"]
        name = client["name"]

        days, hours = process_events(events, color_id, short, name)
        all_client_data.append((name, short, days, hours))

    filepath = write_invoice_file(all_client_data)

    for name, _short, days, _hours in all_client_data:
        print(render_client_summary(days, name))

    if filepath:
        print(f"\nFull details: {filepath}")


if __name__ == "__main__":
    main()
