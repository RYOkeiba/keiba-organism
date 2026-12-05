"""Strict projection for previous starts displayed on an official pre-race card."""
from datetime import date, datetime
import re
from zoneinfo import ZoneInfo

FIELDS = {"date", "place", "distance", "surface", "venue_code"}
MAX_FORM_STARTS = 8
JST = ZoneInfo("Asia/Tokyo")


def validate_past_form(value, cutoff):
    """Accept only an exact wire shape, never same-day or target-race results.

    A prior calendar date is necessary, not independent publication evidence:
    callers must obtain these rows from the official, capture-receipted card.
    """
    if isinstance(cutoff, str):
        try:
            cutoff = datetime.fromisoformat(cutoff.replace("Z", "+00:00"))
        except ValueError as exc:
            raise ValueError("Invalid past-form capture time") from exc
    if not isinstance(cutoff, datetime) or cutoff.utcoffset() is None:
        raise ValueError("Invalid past-form capture time")
    if not isinstance(value, list) or len(value) > MAX_FORM_STARTS:
        raise ValueError("Invalid official past-form list")
    bound = cutoff.astimezone(JST).date()
    output, seen = [], set()
    for row in value:
        if not isinstance(row, dict) or set(row) != FIELDS:
            raise ValueError("Unexpected field in official past form")
        raw_day = row["date"]
        if not isinstance(raw_day, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", raw_day):
            raise ValueError("Invalid official past-form date")
        day = date.fromisoformat(raw_day)
        if day >= bound or day in seen:
            raise ValueError("Past form is not strictly prior and unique")
        seen.add(day)
        place, distance, surface, venue = (row[k] for k in ("place", "distance", "surface", "venue_code"))
        if (place is not None and (type(place) is not int or not 1 <= place <= 30) or
            distance is not None and (type(distance) is not int or not 400 <= distance <= 6000) or
            surface is not None and (not isinstance(surface, str) or surface not in {"turf", "dirt"}) or
            venue is not None and (not isinstance(venue, str) or not re.fullmatch(r"\d{2}", venue))):
            raise ValueError("Invalid official past-form field")
        output.append(dict(row))
    return sorted(output, key=lambda row: row["date"], reverse=True)
