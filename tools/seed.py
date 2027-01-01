#!/usr/bin/env python3
"""Offer naming lenses, not name candidates or decisions."""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import os
import random
from pathlib import Path

AXES: dict[str, tuple[str, ...]] = {
    "source": (
        "Start from a physical object or artifact that belongs to the project.",
        "Start from an action the audience takes or the project makes possible.",
        "Start from a phrase, sound, or piece of language native to the brief.",
        "Start from a place, boundary, or point of arrival in the project world.",
        "Start from a tension the project holds rather than a category label.",
        "Start from a recurring gesture, rhythm, or behavior.",
        "Start from what changes for someone after they encounter the project.",
        "Start from a detail insiders notice that newcomers can still understand.",
    ),
    "language_move": (
        "Try a familiar word in an unexpected role; keep the meaning explainable.",
        "Try a two-part compound whose pieces create a useful new image.",
        "Try a short, original coinage with a clear sound and spelling.",
        "Try a plain descriptive phrase with a distinctive rhythm.",
        "Try a phrase fragment that feels spoken, not like a tagline.",
        "Try a name that hints at the work without naming its category.",
        "Try a transformed word only if its source meaning survives the change.",
        "Try a proper noun from project-specific material, not borrowed prestige.",
    ),
    "sound": (
        "Favor crisp consonants and a quick two-beat cadence.",
        "Favor open vowels and a calm, easy-to-repeat cadence.",
        "Use a deliberate internal echo or repeated sound, not sing-song rhyme.",
        "Test a one-word form that can be heard correctly in a noisy room.",
        "Use contrasting syllable lengths to make the phrase memorable aloud.",
        "Prefer an easy first-hearing spelling over a clever but opaque spelling.",
        "Let the sound feel warm and human without becoming cutesy.",
        "Let a compact, hard-edged sound carry energy without forced aggression.",
    ),
    "personality": (
        "Understate: let the name feel confident without explaining itself.",
        "Invite: make the name feel like an opening or a place to enter.",
        "Make: let the name suggest craft, practice, or material knowledge.",
        "Connect: let the name suggest exchange without sounding corporate.",
        "Disrupt: introduce a productive mismatch rooted in the brief.",
        "Archive: make the name feel collected, remembered, or passed forward.",
        "Move: give the name a sense of transition or momentum.",
        "Clarify: use direct language when the audience needs orientation first.",
    ),
    "use_test": (
        "Test the name in: “Welcome to ___.”",
        "Test the name after “A project by the organization called ___.”",
        "Test whether a listener can spell it after hearing it once.",
        "Test whether the name still works if the project expands its activities.",
        "Test how it looks in plain text without a logo or styling.",
        "Test whether someone can explain the name in one ordinary sentence.",
        "Test the name as a spoken invitation, not just as a wordmark.",
        "Test likely abbreviations and what they sound like out loud.",
    ),
}

LANE_FOCUS = {
    "project": "Keep the project's purpose legible while leaving room for it to grow.",
    "program": "Make it easy to say in a schedule and recognizable as an ongoing series.",
    "event": "Make it easy to find in a calendar, invite, and spoken introduction.",
    "product": "Check that it works in recommendation, search, and a short product description.",
    "campaign": "Check that it carries a clear action or feeling across multiple executions.",
    "series": "Let episodes vary while the series name remains coherent and repeatable.",
    "space": "Check how the name sounds as a destination and reads on physical signage.",
}


def state_file() -> Path:
    root = Path(os.environ.get("XDG_STATE_HOME", Path.home() / ".local" / "state"))
    return root / "namecraft-studio" / "directions.jsonl"


def fingerprint(card: dict[str, str]) -> str:
    payload = json.dumps(card, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def read_recent(path: Path, limit: int = 40) -> set[str]:
    try:
        lines = path.read_text(encoding="utf-8").splitlines()[-limit:]
    except FileNotFoundError:
        return set()
    recent: set[str] = set()
    for line in lines:
        try:
            item = json.loads(line)
            if isinstance(item.get("fingerprint"), str):
                recent.add(item["fingerprint"])
        except (json.JSONDecodeError, AttributeError):
            continue
    return recent


def parse_keeps(values: list[str]) -> dict[str, str]:
    kept: dict[str, str] = {}
    for value in values:
        axis, separator, text = value.partition("=")
        axis = axis.strip()
        text = text.strip()
        if not separator or axis not in AXES or not text:
            valid = ", ".join(AXES)
            raise argparse.ArgumentTypeError(
                f"keep must be AXIS=TEXT; axis must be one of: {valid}"
            )
        if axis in kept:
            raise argparse.ArgumentTypeError(f"keep axis specified more than once: {axis}")
        kept[axis] = text
    return kept


def choose_cards(rng: random.Random, count: int, keeps: dict[str, str], recent: set[str]) -> list[dict[str, str]]:
    axes = tuple(AXES)

    def random_card() -> dict[str, str]:
        return {
            axis: keeps[axis] if axis in keeps else rng.choice(AXES[axis])
            for axis in axes
        }

    if count == 1:
        for _ in range(200):
            card = random_card()
            if fingerprint(card) not in recent:
                return [card]

    options = [
        (keeps[axis],) if axis in keeps else AXES[axis]
        for axis in axes
    ]
    available: list[tuple[str, dict[str, str]]] = []
    for values in itertools.product(*options):
        card = dict(zip(axes, values))
        key = fingerprint(card)
        if key not in recent:
            available.append((key, card))

    if len(available) < count:
        label = "direction" if len(available) == 1 else "directions"
        raise RuntimeError(
            f"Only {len(available)} fresh {label} remain for these keeps and recent history. "
            "Try fewer cards, change a kept lens, or use --seed."
        )

    rng.shuffle(available)
    _, first = available.pop()
    cards = [first]
    while len(cards) < count:
        best_distance = -1
        best_indexes: list[int] = []
        for index, (_, candidate) in enumerate(available):
            distance = min(
                sum(candidate[axis] != selected[axis] for axis in axes)
                for selected in cards
            )
            if distance > best_distance:
                best_distance = distance
                best_indexes = [index]
            elif distance == best_distance:
                best_indexes.append(index)
        selected_index = rng.choice(best_indexes)
        _, next_card = available.pop(selected_index)
        cards.append(next_card)
    return cards


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--lane", choices=LANE_FOCUS, default="project",
        help="Naming context; prints a framing note but does not alter lens selection",
    )
    parser.add_argument(
        "--subject", default="the project",
        help="Label printed in output; not saved or used to select lenses",
    )
    parser.add_argument("--count", type=int, default=1, help="Number of distinct direction cards (1–5)")
    parser.add_argument("--keep", action="append", default=[], metavar="AXIS=TEXT", help="Hold an axis fixed; repeatable")
    parser.add_argument("--seed", help="Make a repeatable result; this run is not recorded")
    parser.add_argument("--no-history", action="store_true", help="Do not read or write local repetition history")
    args = parser.parse_args()

    if not 1 <= args.count <= 5:
        parser.error("--count must be from 1 to 5")
    try:
        keeps = parse_keeps(args.keep)
    except argparse.ArgumentTypeError as error:
        parser.error(str(error))

    if args.seed is not None:
        seed_value = int(hashlib.sha256(args.seed.encode("utf-8")).hexdigest(), 16)
        rng = random.Random(seed_value)
    else:
        rng = random.SystemRandom()

    path = state_file()
    use_history = args.seed is None and not args.no_history
    recent = read_recent(path) if use_history else set()
    try:
        cards = choose_cards(rng, args.count, keeps, recent)
    except RuntimeError as error:
        parser.error(str(error))

    print(f"# Naming lenses: {args.subject}\n")
    print(f"**Lane:** {args.lane}. {LANE_FOCUS[args.lane]}\n")
    print("The lane and subject frame the task; cards come from the shared lens library.\n")
    print("Use these prompts to open different routes. They are not candidate names; keep only what fits the brief.\n")
    for index, card in enumerate(cards, start=1):
        print(f"## Direction {index}\n")
        for axis, text in card.items():
            print(f"- **{axis.replace('_', ' ').title()}:** {text}")
        print()

    if use_history:
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("a", encoding="utf-8") as history:
            for card in cards:
                history.write(json.dumps({"fingerprint": fingerprint(card)}) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
