# Build log — letter after a first crypto mistake

Competition: u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b
Gate: UTF-8 text, 1–700 characters, not only whitespace. Multi-line allowed.

## Candidates drafted (lesson / angle)

1. Don't try to win it back tonight — revenge trading turns one loss into two.
2. Size it so you can sleep — small enough to be wrong and stay in the game.
3. Send a test transaction first — the boring check that saves the wallet.
4. A stranger's green candle is not research — FOMO is borrowed conviction.
5. Leverage makes a lesson into rent money — never borrow to learn.
6. Never screenshot a seed phrase — the mistake you cannot undo.
7. If you can't say why you bought, you bought a mood — write the reason first.
8. Panic-selling then watching it rebound — decide the exit before the entry.
9. All-in on a friend's tip — friendship is not a position size.
10. The first loss is tuition only if you write down what it taught you.

## Choice

Candidate 1, framed by the 2 a.m. chart-refreshing scene: it names the
feeling (sick, hollow, ashamed), gives one specific lesson with a concrete
alternative (close the app, eat, sleep; tomorrow write what you actually
knew, start smaller), and closes with steadiness rather than flattery
("You paid for a lesson. Don't pay twice to avoid feeling it." / "I'm here.").
Warmth over cleverness; no jargon, no tip list.

## Revision after first test

First version was 644 characters and ended on the offer to look together.
Revised to add a letter sign-off ("— a friend who's been there") so it reads
unmistakably as a letter, and tightened the guard to also reject
leading/trailing whitespace. Final: 673 characters, 681 bytes, no trailing
newline.

## Tests

- Two runs to separate output dirs: byte-identical entry.txt.
- Gate: 673 chars (1–700), non-blank, multi-line letter format.
- Guard negative tests: empty, whitespace-only, and 701-char texts rejected;
  a short multi-line letter accepted.
