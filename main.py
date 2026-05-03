#!/usr/bin/env python3
"""
Email Funnel System — CLI

Usage:
  python main.py run              # send all overdue emails
  python main.py run --dry-run    # preview without sending
  python main.py add <email> <first_name>
  python main.py unsubscribe <email>
  python main.py list
"""

import argparse
import sys
from datetime import datetime, timezone

from funnel.mailer import Mailer
from funnel.runner import run_funnel
from funnel.subscriber import Subscriber, SubscriberStore


def cmd_run(args, store: SubscriberStore):
    mailer = None if args.dry_run else Mailer()
    run_funnel(store, mailer, dry_run=args.dry_run)


def cmd_add(args, store: SubscriberStore):
    sub = Subscriber(email=args.email, first_name=args.first_name)
    added = store.add(sub)
    if added:
        print(f"Added subscriber: {args.email}")
    else:
        print(f"Subscriber already exists: {args.email}")


def cmd_unsubscribe(args, store: SubscriberStore):
    removed = store.unsubscribe(args.email)
    print(f"{'Unsubscribed' if removed else 'Not found'}: {args.email}")


def cmd_list(args, store: SubscriberStore):
    subscribers = store.all()
    if not subscribers:
        print("No subscribers yet.")
        return
    print(f"{'Email':<35} {'Name':<15} {'Step':<6} {'Active'}")
    print("-" * 65)
    for s in subscribers:
        print(f"{s.email:<35} {s.first_name:<15} {s.step:<6} {s.active}")


def main():
    parser = argparse.ArgumentParser(description="Email Funnel System")
    sub = parser.add_subparsers(dest="command")

    # run
    p_run = sub.add_parser("run", help="Process and send overdue emails")
    p_run.add_argument("--dry-run", action="store_true", help="Preview without sending")

    # add
    p_add = sub.add_parser("add", help="Add a new subscriber")
    p_add.add_argument("email")
    p_add.add_argument("first_name")

    # unsubscribe
    p_unsub = sub.add_parser("unsubscribe", help="Unsubscribe an email address")
    p_unsub.add_argument("email")

    # list
    sub.add_parser("list", help="List all subscribers")

    args = parser.parse_args()
    if not args.command:
        parser.print_help()
        sys.exit(1)

    store = SubscriberStore()

    commands = {
        "run": cmd_run,
        "add": cmd_add,
        "unsubscribe": cmd_unsubscribe,
        "list": cmd_list,
    }
    commands[args.command](args, store)


if __name__ == "__main__":
    main()
