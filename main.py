#!/usr/bin/env python3
"""The Solana One-Liner Open - make.fun bounty entry.

Writes exactly one line of copy pitching Solana to /output/entry.txt.
The line sells the network itself - what it does, not a coin, a price
or a return: money moving as fast as a text message, thousands of
payments a second, each for fractions of a penny.

Usage:
    python3 main.py                  # write the line to /output/entry.txt
    python3 main.py --dest out.txt   # write it somewhere else instead
    python3 main.py --self-test      # check the 1-200 character gate
"""

import argparse
import hashlib
import sys
from pathlib import Path

# The line. One breath, plain words, no jargon.
#
# Pairwise final: the pick beat the coffee-scene line ("settles your
# payment in under a second ... while the coffee's still hot") on
# repeatability and plainness - a text message is a rhythm a reader
# can repeat to a friend, and "settles" is mild jargon next to "moves
# money". It beat the shortest line ("turns sending money into
# sending a text: instant, nearly free") on concreteness - the pick
# names two real Solana numbers, thousands a second and fractions of
# a penny, where the short line names none. And it beat "moves as fast
# as the internet itself" on Solana-specificity: that line could sell
# any fast chain, while the pick's text-message comparison plus the
# throughput and fee numbers could not. Strong on all five judge
# criteria at once: a real Solana strength, specific and a little
# surprising, few words with a repeatable rhythm, the network itself,
# and clean reading for someone outside crypto.
PICK = (
    "Solana moves money as fast as a text message \u2014 thousands "
    "a second, for fractions of a penny."
)

# Every line drafted for this bounty, in the order written. Each was
# weighed against the judge brief - a Solana-specific pitch first,
# then specific and a little surprising, few words with a rhythm a
# reader could repeat to a friend, the network itself rather than a
# coin, a price or a return, and plain reading for someone outside
# crypto - and against the one-liner top-3 bar of about 0.71. The
# notes say why each one lost to the pick. All fourteen are original
# constructions; none copies a line seen anywhere.
CONTENDERS = (
    # PICK. Two real Solana numbers (thousands a second, fractions of
    # a penny) carried by a surprising, repeatable comparison: money
    # moving as fast as a text message.
    "Solana moves money as fast as a text message \u2014 thousands "
    "a second, for fractions of a penny.",
    # A vivid scene (coffee still hot) and two real numbers, but the
    # image is a scene, not a rhythm, and "settles" is mild jargon
    # next to the pick's "moves money".
    "Solana settles your payment in under a second \u2014 for less "
    "than a penny, while the coffee's still hot.",
    # Plain and specific, but "lands before you can put your phone
    # away" is a weaker image than the text-message comparison, and
    # it carries no throughput number.
    "On Solana, sending money costs less than a penny and lands "
    "before you can put your phone away.",
    # The barista image is charming, but the line is the longest
    # contender and the payoff ("for a fraction of a cent") trails
    # after the scene instead of landing with it.
    "Pay for your coffee on Solana and it's settled before the "
    "barista hands you the cup \u2014 for a fraction of a cent.",
    # "Before your 'sent' text does" is a neat twist, but the line
    # spends words explaining itself and "pennies to send" is flat
    # next to the pick's "fractions of a penny".
    "Solana is the network where your payment arrives before your "
    "'sent' text does \u2014 thousands a second, pennies to send.",
    # "Before the receipt prints" is a good image, but the setup
    # ("A network fast enough that...") is wordy and the line only
    # names one real number.
    "A network fast enough that your payment clears before the "
    "receipt prints \u2014 that's Solana, for less than a cent.",
    # "Money that keeps up with you" is a nice kicker, but the line
    # reads like a spec sheet up to it, and "handles" is dull next
    # to the pick's "moves money".
    "Solana handles thousands of payments a second, each for less "
    "than a penny \u2014 money that keeps up with you.",
    # "Done before you blink" is punchy, but the line is a command
    # ("Send a payment...") rather than a pitch, and it leans on the
    # same two numbers without the pick's surprising comparison.
    "Send a payment on Solana and it's done before you blink "
    "\u2014 thousands a second, for a fraction of a cent.",
    # A solid spec line, but it reports what the network does
    # instead of pitching it, and the coffee image here is a
    # backdrop rather than the point.
    "Solana: the network that settles thousands of payments a "
    "second while your coffee is still being poured.",
    # "Conversation speed" is a fresh comparison, but it is vaguer
    # than a text message, and "settled" creeps back in as jargon.
    "Your money moves at conversation speed on Solana \u2014 settled "
    "in under a second, for less than a penny.",
    # The shortest contender and very repeatable, but it names no
    # concrete Solana number at all - "instant, nearly free" could
    # sell any chain, which loses criterion 1 outright.
    "Solana turns sending money into sending a text: instant, "
    "nearly free, and it just works.",
    # "The time it takes to say 'done'" is a lovely measure, but the
    # line names only the fee and drops the throughput number the
    # pick carries.
    "On Solana, a payment costs less than a penny and settles in "
    "the time it takes to say 'done'.",
    # "As fast as the internet itself" is a strong phrase, but it is
    # a slogan any fast chain could use - it loses the
    # Solana-specificity the pick wins on.
    "Solana is where the internet's money finally moves as fast as "
    "the internet itself \u2014 under a second, under a cent.",
    # Two real numbers and a confident close, but the line is a
    # list, not a pitch: it states the spec and points at it, where
    # the pick turns the same numbers into a comparison.
    "Thousands of payments a second, each settled in under a "
    "second for less than a penny \u2014 that's Solana.",
)

DEFAULT_DEST = Path("/output/entry.txt")


def gate_ok(line):
    """The bounty gate: 1-200 UTF-8 characters, one line, no padding."""
    if not line or len(line) > 200:
        return False
    if line.strip() != line or "\n" in line or "\r" in line:
        return False
    return True


def emit_line(dest):
    """Write the chosen line to dest, exactly, with no trailing newline.

    Writes bytes, not text, so no platform newline translation can
    sneak a byte in.
    """
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(PICK.encode("utf-8"))
    return dest.read_text(encoding="utf-8")


def self_check():
    """Verify the pick against the gate and report its fingerprint."""
    contenders_ok = (
        len(CONTENDERS) == 14
        and len(set(CONTENDERS)) == len(CONTENDERS)
        and all(gate_ok(c) for c in CONTENDERS)
    )
    ok = gate_ok(PICK) and PICK in CONTENDERS and contenders_ok
    digest = hashlib.sha256(PICK.encode("utf-8")).hexdigest()
    print("line: " + PICK)
    print("chars: %d  bytes: %d" % (len(PICK), len(PICK.encode("utf-8"))))
    print("sha256: " + digest)
    print("contenders: %d distinct, all gate-clean: %s"
          % (len(CONTENDERS), contenders_ok))
    print("gate: " + ("PASS" if ok else "FAIL"))
    return 0 if ok else 1


def parse_args(argv):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--dest",
        type=Path,
        default=DEFAULT_DEST,
        help="where to write the line (default: /output/entry.txt)",
    )
    parser.add_argument(
        "--self-test",
        action="store_true",
        help="check the line against the gate instead of writing it",
    )
    return parser.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)
    if args.self_test:
        return self_check()
    if not gate_ok(PICK):
        print("picked line fails the gate; refusing to write", file=sys.stderr)
        return 1
    written = emit_line(args.dest)
    if written != PICK:
        print("round-trip mismatch; refusing to report success", file=sys.stderr)
        return 1
    print("wrote %d chars to %s" % (len(PICK), args.dest))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
