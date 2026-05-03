# Email Funnel System

A lightweight, self-hosted email funnel engine in Python. No third-party SaaS required — just SMTP and a CSV file.

## Features

- **Welcome series** — 4-email sequence with configurable delays
- **SMTP support** — works with Gmail, custom SMTP, or any provider
- **CSV subscriber store** — no database needed
- **CLI** — add subscribers, run the funnel, list/unsubscribe from the terminal
- **HTML templates** — easy to customize, one file per email

## Project Structure

```
email-funnel-system/
├── main.py                  # CLI entrypoint
├── funnel/
│   ├── mailer.py            # SMTP sender
│   ├── subscriber.py        # Subscriber model + CSV store
│   ├── sequences.py         # Welcome series definition
│   └── runner.py            # Core funnel processing loop
├── templates/               # HTML email templates
│   ├── welcome_01_hello.html
│   ├── welcome_02_quickstart.html
│   ├── welcome_03_value.html
│   └── welcome_04_cta.html
├── data/                    # Auto-created, gitignored
│   └── subscribers.csv
├── .env.example
├── .gitignore
└── requirements.txt
```

## Setup

```bash
# 1. Clone and install
git clone https://github.com/yourname/email-funnel-system.git
cd email-funnel-system
pip install -r requirements.txt

# 2. Configure your SMTP credentials
cp .env.example .env
# Edit .env with your email credentials

# 3. (Gmail users) Create an App Password:
#    myaccount.google.com → Security → 2-Step Verification → App Passwords
```

## Usage

```bash
# Add a subscriber
python main.py add john@example.com John

# Preview what would be sent (no emails actually go out)
python main.py run --dry-run

# Send all overdue emails
python main.py run

# List all subscribers
python main.py list

# Unsubscribe someone
python main.py unsubscribe john@example.com
```

## Automating with Cron

To run the funnel every hour automatically:

```bash
# Open crontab
crontab -e

# Add this line (adjust the path)
0 * * * * cd /path/to/email-funnel-system && python main.py run >> logs/funnel.log 2>&1
```

## Customizing the Sequence

Edit `funnel/sequences.py` to change subjects, delays, or add more steps.  
Edit files in `templates/` to update the email content — use `${first_name}` for personalization.

## Adding More Flows

To add a new sequence (e.g. cart abandonment):
1. Create a new list in `sequences.py`
2. Add corresponding templates in `/templates`
3. Add a new runner function in `runner.py` following the same pattern

## License

MIT
