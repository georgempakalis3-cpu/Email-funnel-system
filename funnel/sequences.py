"""
Welcome Series — 4-email sequence for new subscribers.

Each step defines:
  - delay_hours: minimum hours since last_sent_at before sending this step
  - subject: email subject line
  - template: filename inside /templates (without extension)
"""

WELCOME_SERIES: list[dict] = [
    {
        "step": 0,
        "delay_hours": 0,  # send immediately on subscribe
        "subject": "Welcome! Here's what to expect 👋",
        "template": "welcome_01_hello",
    },
    {
        "step": 1,
        "delay_hours": 24,  # 1 day after email 1
        "subject": "Your quick-start guide",
        "template": "welcome_02_quickstart",
    },
    {
        "step": 2,
        "delay_hours": 72,  # 3 days after email 2
        "subject": "How [Business Name] can help you",
        "template": "welcome_03_value",
    },
    {
        "step": 3,
        "delay_hours": 120,  # 5 days after email 3
        "subject": "One last thing before we get started...",
        "template": "welcome_04_cta",
    },
]
