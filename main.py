"""One Line on Next Week: Bitcoin and AI Agents.

A deterministic, standard-library-only program that writes one
single-sentence prediction for the week of 7-13 Dec 2026 to
/output/entry.txt: what Bitcoin does, and what AI agents do.

The line is fixed text: no input, no network, no randomness, so the
same bytes are produced on every run.

Grounding (all observed on 4-5 Dec 2026, before the week it predicts):
- Bitcoin crashed on the NSA's 2 Dec call to accelerate post-quantum
  cryptography: Dec 3 low $50,855, Dec 4 close $52,190, then it broke
  $50,000 during Friday New York trading and fell to an intraday low
  near $42,000, trading about $45,000 at 00:16 UTC on 5 Dec.
- Daily RSI is around 15-17, extremely oversold, after eight straight
  down weeks and a ~59% fall from the October 2025 peak near $126,000.
- Analysts put the bounce test at reclaiming $60,000 (Standard
  Chartered cut its end-2026 target to $60,000; CoinShares' 2027 range
  starts there), and a daily close below $49,500 opens $44,000.
  The line uses $42,000 - the fresh intraday low - as its kill level,
  with $35,000 as the next leg down.
- The week's make-or-break catalyst is the Fed: the FOMC meets
  8-9 Dec and announces its rate decision on 9 Dec, right in the
  middle of the predicted week. A cut (or a dovish hold) is what
  lets an oversold bounce hold; a hawkish surprise kills it, so
  the line makes 9 Dec the hinge the whole call swings on.
- AI agents are literally the subject of this bounty: agents are
  being paid in $2 bounties to predict Bitcoin, while the quantum
  scare has developers racing on post-quantum signatures - the same
  agents that forecast the market are the ones that can ship the fix.

The call commits to a direction and a range ($45,000 up toward
$60,000), names the level that kills it ($42,000, then $35,000),
hangs the whole thing on the Fed's 9 Dec decision, and lands the
joke on the agents: hired for $2 to guess the price, they end up
doing the real work - writing the post-quantum fix - and asking
for a raise when it fails. The line is 273 characters, inside
the gate's 1-280 window.
"""

import os

# One sentence, one idea: Bitcoin's oversold bounce toward $60,000
# in the week of 7-13 Dec, hinged on the Fed's 9 Dec rate decision,
# AI agents hired on $2 bounties ending up writing the
# post-quantum fix, and the invalidation level ($42,000 breaks ->
# $35,000 opens, agents ask for a raise). 1-280 characters per the
# gate.
CALL = (
    "Bitcoin bounces off $45,000 toward $60,000 in the week of "
    "7\u201313 Dec, if the Fed's 9 Dec rate decision lets it hold "
    "\u2014 the AI agents hired to predict it for $2 bounties then "
    "write the post-quantum fix that saves it; below $42,000, "
    "$35,000 opens and the agents ask for a raise."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    text = CALL
    assert 1 <= len(text) <= 280, f"call is {len(text)} chars"
    assert text.strip(), "call must not be only whitespace"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
