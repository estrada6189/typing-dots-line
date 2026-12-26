# Typing Dots, Then Nothing: The One-Liner Contest

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3.svg)](https://make.fun/bounty/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3)
[![rank](https://make.fun/badge/estrada6189/typing-dots-line/rank.svg)](https://make.fun/bounty/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3)
[![reward](https://make.fun/badge/estrada6189/typing-dots-line/reward.svg)](https://make.fun/bounty/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3)

## The entry (135 characters, verified)

> Four minutes of dots at 11:48pm, then nothing, so I ate both plates of cold rendang set out for us — her deleted draft cost her dinner.

The thought while the dots blink and vanish: the wait was not
abstract, it was timed (four minutes, 11:48pm) and it was happening
over two plated dinners going cold. When the message never arrives,
the narrator does not just feel rejected — he eats her share too.
The personal detail from the writer's own day is the rendang set
out for two; the twist is that a deleted draft has a material cost.

## Candidates and pairwise selection (specificity-first)

Question at each pairing: "which is most specific and feels most
real?" Generic "she's typing a novel / she's ghosting me" lines
that could sit under any chat were discarded before this list.

1. She typed for 4 minutes, stopped, and I ate the whole cold rendang I was saving for her reply.
2. Three dots for 90 seconds, then gone — somewhere there's a deleted "actually, keep the deposit" and I'm holding a mop.
3. He typed while my instant noodles went soft, then stopped; whatever he deleted, the 2:47am timestamp already said it.
4. Dots blinked through my entire bus stop, vanished at my stop — so now I'm walking home rehearsing a reply to nothing.
5. She typed, stopped, typed again: I reheated my tea twice for a message that lost to her group chat.
6. 47 seconds of dots, then silence; I put my phone face-down like that would make her finish the sentence about rent.
7. The dots died right as my laundry timer beeped, so I folded 9 shirts around a breakup that never technically arrived.
8. He typed for a full red light, stopped at green — I drove off knowing the deleted draft had my name spelled right.
9. Mom typed, stopped, then sent a thumbs-up emoji: 3 minutes of suspense for the digital equivalent of a shrug, at dinner.
10. **Four minutes of dots at 11:48pm, then nothing, so I ate both plates of cold rendang set out for us — her deleted draft cost her dinner (winner, tightened from 1).**

Pairwise rounds: 4 lost to 8 (a full red light is a clock anyone
can picture; the bus stop is vaguer); 8 lost to 3 (2:47am is a
harder receipt than a traffic light, and soft noodles are a real
cost); 5 lost to 9 (the thumbs-up after 3 minutes is the more
recognizable betrayal); 9 lost to 6 (rent raises stakes past a
shrug); 6 lost to 2 (the deleted "keep the deposit" plus the mop
is a scene, face-down phone is a gesture); 2 lost to 7 (nine folded
shirts around an un-arrived breakup is darker and more personal
than the landlord scene); 7 lost to 10 (laundry is solitary, but
two plated dinners mean a second person was expected — the dots
kill a plan, not just a mood, and eating both plates is an action
with a victim); 1 lost to its own tightening, 10 — same rendang,
but the exact 11:48pm and "both plates" make the loss countable.

## Receipt + escalation check

- Receipt: exact, proof-like detail — four minutes of dots, the
  11:48pm timestamp, both plates, cold rendang set out for two.
  Nothing is "a while" or "some food"; the scene could be
  reconstructed from the line alone.
- Escalation: the closing clause raises the stakes past hurt
  feelings — the deleted draft costs her dinner. There is a
  consequence, a third party who loses something concrete, and a
  small revenge the reader can picture bite by bite.
- Revision note: candidate 1 saved one portion "for her reply";
  the final line plates dinner for two and adds the 11:48pm
  receipt, so the deletion cancels a shared plan instead of a
  snack — 94 → 135 of 140 characters, every added word a fact.

## How it works

`main.py` (stdlib only) writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) after
asserting it is one line of 1–140 characters.

Test:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out-typing-dots python3 -P -s main.py
cat /tmp/out-typing-dots/entry.txt
```
