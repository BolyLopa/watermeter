# === Stage 25: Серии по дням ===
# Project: WaterMeter
from datetime import date, timedelta
from collections import OrderedDict


class DaySeries:
    def __init__(self, start, end):
        self.start = start
        self.end = end
        self._cache = None

    @property
    def days(self):
        if self._cache is None:
            self._cache = OrderedDict()
            current = self.start
            while current <= self.end:
                self._cache[current] = None
                current += timedelta(days=1)
        return self._cache

    def get(self, day):
        return self.days.get(day)

    def set(self, day, action):
        self.days[day] = action

    def add(self, day, action):
        self.set(day, action)

    def remove(self, day):
        self.days.pop(day, None)

    def update(self, day, action):
        self.set(day, action)

    def clear(self):
        self._cache = OrderedDict()

    def days_count(self):
        return len(self.days)

    def dates(self):
        return list(self.days.keys())

    def actions(self):
        return list(self.days.values())

    def __contains__(self, day):
        return day in self.days

    def __iter__(self):
        return iter(self.days)


class MeterActions:
    def __init__(self):
        self.series = OrderedDict()

    def get_series(self, key):
        return self.series.get(key)

    def create_series(self, key, start, end):
        if key in self.series:
            raise ValueError("series already exists")
        self.series[key] = DaySeries(start, end)

    def add_action(self, key, day, action):
        series = self.get_series(key)
        if series is None:
            raise KeyError("series not found")
        series.add(day, action)

    def remove_action(self, key, day):
        series = self.get_series(key)
        if series is None:
            raise KeyError("series not found")
        series.remove(day)

    def update_action(self, key, day, action):
        series = self.get_series(key)
        if series is None:
            raise KeyError("series not found")
        series.update(day, action)

    def clear_series(self, key):
        if key in self.series:
            del self.series[key]

    def list_keys(self):
        return list(self.series.keys())

    def total_actions(self):
        return sum(len(s.days) for s in self.series.values())
