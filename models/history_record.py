from dataclasses import dataclass


@dataclass
class HistoryRecord:
    browser: str
    domain: str
    url: str
    title: str
    visit_count: int
    typed_count: int
    last_visit_time: str