from datetime import date


DEFAULT_ATHAN = {
    "fajr": "05:10",
    "dhuhr": "12:30",
    "asr": "15:45",
    "maghrib": "18:20",
    "isha": "19:45",
}

DEFAULT_IQAMAH = {
    "fajr": "05:30",
    "dhuhr": "13:00",
    "asr": "16:15",
    "maghrib": "18:30",
    "isha": "20:00",
}


def compute_for_date(target_date: date):
    return {
        "athan_times": DEFAULT_ATHAN,
        "iqamah_times": DEFAULT_IQAMAH,
        "meta": {"date": target_date.isoformat(), "source": "calculation"},
    }
