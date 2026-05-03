from datetime import datetime, timezone, timedelta
from string import Template

from funnel.mailer import Mailer
from funnel.subscriber import Subscriber, SubscriberStore
from funnel.sequences import WELCOME_SERIES


def load_template(name: str, first_name: str) -> tuple[str, str]:
    """
    Load an HTML template file and substitute {first_name}.

    Returns (html_body, plain_text_fallback).
    """
    html_path = f"templates/{name}.html"
    try:
        with open(html_path) as f:
            raw = f.read()
        html = Template(raw).safe_substitute(first_name=first_name)
    except FileNotFoundError:
        # fallback: plain inline HTML so the funnel never silently skips
        html = f"<p>Hi {first_name},</p><p>(Template <b>{name}.html</b> not found. Add it to /templates.)</p>"

    text = f"Hi {first_name},\n\n(Open this email in a browser to see the full version.)"
    return html, text


def _is_due(subscriber: Subscriber, step_config: dict) -> bool:
    """Return True if enough time has passed to send this step."""
    delay = timedelta(hours=step_config["delay_hours"])
    reference = subscriber.last_sent_at or subscriber.subscribed_at
    return datetime.now(timezone.utc) >= reference + delay


def run_funnel(store: SubscriberStore, mailer: Mailer, dry_run: bool = False) -> None:
    """
    Main loop: iterate all active subscribers and send any overdue emails.

    Args:
        store: SubscriberStore instance.
        mailer: Mailer instance.
        dry_run: If True, print what would be sent without actually sending.
    """
    subscribers = [s for s in store.all() if s.active]
    total_sent = 0

    for sub in subscribers:
        if sub.step >= len(WELCOME_SERIES):
            continue  # sequence complete for this subscriber

        step_config = WELCOME_SERIES[sub.step]

        if not _is_due(sub, step_config):
            continue

        subject = step_config["subject"]
        html_body, text_body = load_template(step_config["template"], sub.first_name)

        if dry_run:
            print(f"[DRY RUN] Would send step {sub.step} to {sub.email}: '{subject}'")
        else:
            success = mailer.send(sub.email, subject, html_body, text_body)
            if success:
                sub.step += 1
                sub.last_sent_at = datetime.now(timezone.utc)
                store.update(sub)
                total_sent += 1
                print(f"[OK] Step {sub.step - 1} sent to {sub.email}")
            else:
                print(f"[FAIL] Could not send to {sub.email}")

    if not dry_run:
        print(f"\nDone. {total_sent} email(s) sent.")
