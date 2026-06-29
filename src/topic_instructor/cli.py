"""Command-line interface for the application."""

from __future__ import annotations

import sys

from topic_instructor.flow import kickoff


def main(argv: list[str] | None = None) -> None:
    """Run the command-line interface."""
    topic = _get_topic(argv)
    kickoff(topic)


def _get_topic(argv: list[str] | None = None) -> str:
    args = sys.argv[1:] if argv is None else argv
    if not args:
        return "AI Agents"

    return " ".join(args)
