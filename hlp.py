#!/usr/bin/env python3
import argparse
import sys

from config import load, set_value, show, reset
from client import stream_chat
from prompts import build_messages
from renderer import TransLineRenderer


def cmd_trans(args):
    if sys.stdin.isatty():
        print("Usage: <command> | hlp trans")
        print("Example: nvm --help | hlp trans")
        sys.exit(1)

    content = sys.stdin.read()
    if not content.strip():
        print("No input received.", file=sys.stderr)
        sys.exit(1)

    cfg = load()
    messages = build_messages("trans", content)
    renderer = TransLineRenderer()

    for token in stream_chat(messages, cfg):
        renderer.feed(token)
    renderer.finish()


def cmd_expl(args):
    if sys.stdin.isatty():
        print("Usage: <command> | hlp expl")
        print("Example: nvm --help | hlp expl")
        sys.exit(1)

    content = sys.stdin.read()
    if not content.strip():
        print("No input received.", file=sys.stderr)
        sys.exit(1)

    cfg = load()
    messages = build_messages("expl", content)
    renderer = TransLineRenderer()

    for token in stream_chat(messages, cfg):
        renderer.feed(token)
    renderer.finish()


def cmd_config(args):
    if args.config_action == "set":
        if not args.key or not args.value:
            print("Usage: hlp config set <key> <value>")
            print("Keys: api_key, model, base_url")
            sys.exit(1)
        set_value(args.key, args.value)
    elif args.config_action == "show":
        show()
    elif args.config_action == "reset":
        reset()
    else:
        print("Usage: hlp config <set|show|reset>")


def main():
    parser = argparse.ArgumentParser(
        prog="hlp",
        description="Translate or explain command-line help text using AI",
    )
    sub = parser.add_subparsers(dest="command")

    sub.add_parser("trans", help="Translate help text (stdin) to Chinese with bilingual comparison")
    sub.add_parser("expl", help="Explain help text (stdin) in Chinese")

    config_parser = sub.add_parser("config", help="Manage configuration")
    config_sub = config_parser.add_subparsers(dest="config_action")

    set_parser = config_sub.add_parser("set", help="Set a config value")
    set_parser.add_argument("key", nargs="?", help="Config key (api_key, model, base_url)")
    set_parser.add_argument("value", nargs="?", help="Config value")

    config_sub.add_parser("show", help="Show current config")
    config_sub.add_parser("reset", help="Reset config to defaults")

    args = parser.parse_args()

    if args.command == "trans":
        cmd_trans(args)
    elif args.command == "expl":
        cmd_expl(args)
    elif args.command == "config":
        cmd_config(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
