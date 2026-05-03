import csv
import os
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Optional


@dataclass
class Subscriber:
    email: str
    first_name: str
    subscribed_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    step: int = 0  # which email in the sequence they're on
    last_sent_at: Optional[datetime] = None
    active: bool = True

    def to_row(self) -> dict:
        return {
            "email": self.email,
            "first_name": self.first_name,
            "subscribed_at": self.subscribed_at.isoformat(),
            "step": self.step,
            "last_sent_at": self.last_sent_at.isoformat() if self.last_sent_at else "",
            "active": str(self.active),
        }

    @classmethod
    def from_row(cls, row: dict) -> "Subscriber":
        return cls(
            email=row["email"],
            first_name=row["first_name"],
            subscribed_at=datetime.fromisoformat(row["subscribed_at"]),
            step=int(row["step"]),
            last_sent_at=datetime.fromisoformat(row["last_sent_at"]) if row["last_sent_at"] else None,
            active=row["active"] == "True",
        )


FIELDNAMES = ["email", "first_name", "subscribed_at", "step", "last_sent_at", "active"]


class SubscriberStore:
    """Simple CSV-backed subscriber database."""

    def __init__(self, path: str = "data/subscribers.csv"):
        self.path = path
        os.makedirs(os.path.dirname(path), exist_ok=True)
        if not os.path.exists(path):
            with open(path, "w", newline="") as f:
                writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
                writer.writeheader()

    def all(self) -> list[Subscriber]:
        with open(self.path, newline="") as f:
            return [Subscriber.from_row(r) for r in csv.DictReader(f)]

    def add(self, subscriber: Subscriber) -> bool:
        """Add a new subscriber. Returns False if email already exists."""
        existing = {s.email for s in self.all()}
        if subscriber.email in existing:
            return False
        with open(self.path, "a", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
            writer.writerow(subscriber.to_row())
        return True

    def update(self, updated: Subscriber) -> None:
        """Overwrite a subscriber's record by email."""
        subscribers = self.all()
        with open(self.path, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
            writer.writeheader()
            for s in subscribers:
                writer.writerow((updated if s.email == updated.email else s).to_row())

    def unsubscribe(self, email: str) -> bool:
        """Mark a subscriber as inactive."""
        subscribers = self.all()
        found = False
        for s in subscribers:
            if s.email == email:
                s.active = False
                found = True
        if found:
            with open(self.path, "w", newline="") as f:
                writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
                writer.writeheader()
                for s in subscribers:
                    writer.writerow(s.to_row())
        return found
