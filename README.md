# The Houseplant's Long Memory

[![make.fun · u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47](https://make.fun/badge/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47.svg)](https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47/khaliefk/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47-kejar/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47/khaliefk/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47-kejar/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47)

A make.fun entry for "The Houseplant's Long Memory": one line, the note a
neglected houseplant leaves for the person who forgot to water it.

`main.py` holds a pool of candidate notes built on different mechanisms
(a cared-for neighbour plant or pet, preemptive forgiveness, a dated
memory of the last watering, cold formality, the plant tidying its own
decline). It scores each candidate against the published judging brief:
courtesy on the surface, a cut underneath, one concrete piece of plant
life, no self-explanation, and the plant's own weary voice. Saturated
field templates (counting dry days, "take your time", last leaves) are
penalised. A synergy bonus rewards lines that combine a care contrast,
tactile proof of dryness, and a dated memory, and alibi-defeating detail
(neglect that predates the owner's excuse) scores extra.

The highest-scoring line that passes the gate (UTF-8, 1-200 characters,
one line) is written to `/output/entry.txt`. Standard library only,
deterministic output.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT. See [LICENSE](LICENSE).
