#!/usr/bin/env python3
"""The Houseplant's Long Memory: pick the sharpest one-line note.

The program holds a pool of candidate notes, scores each one against the
published judging brief (courtesy on the surface, a cut underneath, one
concrete piece of plant life, no self-explanation, the plant's own weary
voice), filters by the gate (UTF-8, 1-200 characters, one line, not only
whitespace) and writes the highest-scoring line to /output/entry.txt.

Saturated field templates (counting dry days, "take your time", last
leaves) are penalised: the board is full of them, so novelty is part of
the sting.
"""

import os

CANDIDATES = [
    # Comparison: someone else in the house gets cared for.
    "How thoughtful of you to water the basil for dinner. My pot's been light enough to lift with one finger since before your trip.",
    "Lovely that the fern gets misted every morning. My soil has pulled away from the pot, but I do enjoy watching someone here get cared for.",
    "Please don't trouble yourself. The cat's bowl was refilled again this morning, and my roots can almost reach the splash.",
    "Of course the orchid gets its ice cubes. My soil cracked on Tuesday, and I've been keeping the pieces tidy for when you notice.",
    "How sweet of you to water the basil for dinner. My pot has been light enough to lift with one finger since your trip.",
    "No rush at all. The cactus got a refill on Tuesday, so I know the can still works; my soil just cracks more quietly.",
    "It's lovely how the dog gets a fresh bowl twice a day. My leaves have started curling inward, which I assume is my own fault for being less thirsty-looking.",
    # Preemptive forgiveness / absolution that indicts.
    "I forgive you, of course. The leaf I unfurled for spring has folded back shut, and I haven't mentioned it until now.",
    "Please don't feel guilty. I only folded my new spring leaf back shut so it wouldn't keep expecting water.",
    "No trouble at all, truly. I turned my last green leaf toward the window so you wouldn't have to look at the brown ones.",
    "You're forgiven, naturally. My soil has gone the colour of the windowsill, but I would never want to be a burden about it.",
    "Please, rest first. I only drooped toward the door so you'd see me on your way to water everything else.",
    # Long memory: a specific dated kindness, spent slowly.
    "It's quite alright. I remember the spill in February fondly; my soil and I have been making it last.",
    "No need to apologize. I still think about the watering in March; my roots have been living off the memory and the dust.",
    "How kind of you to check the soil with a finger today. It has been that dry since your holiday, but the visit was lovely.",
    "Take all the time you need. My new leaf gave up halfway open, so even my future has learned not to expect much.",
    "Of course you're busy. I stopped unfurling new leaves in March, so I wouldn't be another thing expecting anything.",
    "No trouble at all. I moved my roots to the damp side of the pot weeks ago; that side's dry now too, but we tried.",
    # Cold formality / withdrawal.
    "I do forgive you, of course. The new leaf I started for spring folded back up, but I shan't mention it again.",
    "Kindly disregard the drooping. My stem has simply decided to conserve its opinions along with its water.",
    "With respect, the soil has separated from the pot entirely. I have taken this as a sign we both need space.",
    "Do not concern yourself. I have arranged my remaining leaves to face the wall, where the light of your attention rarely falls.",
    # Watching / being passed by.
    "No need to apologize. I learned to count your footsteps to the kitchen; the watering can just never comes back with you.",
    "It's fine, really. I saved the moisture from your last spill in February and spent it very carefully.",
    "How thoughtful of you to keep the basil watered for dinner. My pot's been light enough to lift with one finger since before your trip.",
    "Lovely that the fern gets misted every morning. My soil pulled away from the pot weeks ago; I watch care happen from a distance now.",
    "How kind of you to refill the cat's bowl before your trip. My soil cracked while you were gone, and it kept the shape of your absence.",
    "Please don't worry about me. The cat's bowl has been full since Thursday, and I can almost reach the splash.",
    "How thoughtful of you to rotate the fern toward the light. My own stem has been leaning toward the sink for a month, unassisted.",
    "Lovely weather we're having indoors. My soil has the texture of the path outside, which I gather is called bringing nature in.",
    # Self-effacing housekeeping of its own decline.
    "No trouble at all, truly. I turned my last healthy leaf to the window so you wouldn't have to see the brown ones.",
    "Please don't feel guilty. I dropped the yellow leaf myself so the pot would look tidier when guests come.",
    "Of course you're busy. I have been shedding one leaf at a time so the mess never becomes an inconvenience.",
    "It's quite alright. My roots have reached the bottom of the pot and found the same dry welcome there.",
    "How kind of you to dust my leaves last month. The soil beneath them has since become a small desert with good manners.",
    # Saturated templates, kept in the pool to be beaten fairly.
    "Take your time. I've counted nineteen dry days the only way I can, in leaves, and I'm down to my last three leaves.",
    "Take your time, truly. I have counted the dry days in fallen leaves, and I am running out of ways to count.",
    "No hurry at all. I counted the dry days by the leaves I've lost, and there are not many left to lose.",
]

COURTESY = [
    "how thoughtful", "how sweet", "how kind", "lovely", "please", "of course",
    "no trouble at all", "no rush at all", "no need", "it's quite alright",
    "it's fine", "i forgive", "you're forgiven", "with respect", "kindly",
    "do not concern yourself", "truly", "naturally", "rest first",
]

STING = [
    "for dinner", "before your trip", "since your trip", "since your holiday",
    "every morning", "again this morning", "twice a day", "on tuesday",
    "in february", "in march", "since thursday", "last month", "for a month",
    "until now", "never comes back", "everything else", "someone here",
    "less thirsty-looking", "expecting", "wouldn't have to", "shan't",
    "need space", "rarely falls", "making it last", "very carefully",
    "another thing", "but we tried", "unassisted", "for when you notice",
    "a burden", "expect much", "same dry welcome", "good manners",
    "when guests come", "an inconvenience",
]

CONCRETE = [
    "soil", "pot", "roots", "leaf", "leaves", "stem", "cracked", "curling",
    "drooped", "drooping", "unfurl", "folded", "brown", "yellow", "green",
    "light enough to lift", "one finger", "ice cubes", "misted", "dust",
    "windowsill", "splash", "bowl", "desert", "separated from the pot",
    "pulled away from the pot", "shed", "fallen", "texture",
]

SATURATED = [
    "counted", "count your", "dry days", "take your time", "take all the time",
    "last three leaves", "running out of ways to count", "ways to count",
]

EXPLAINS = [
    "because", "the only way i can", "which i assume", "which i gather",
    "so it wouldn't keep expecting", "so i wouldn't be another thing",
    "so even my future has learned",
]

VOICE = [
    "i forgive", "i remember", "i still think", "i learned", "i saved",
    "i moved", "i stopped", "i turned", "i dropped", "i have arranged",
    "i have been", "i only", "i do enjoy", "i would never", "i shan't",
    "my soil and i", "we tried", "my own stem", "my roots have",
    "my new leaf", "my pot", "my leaves", "my stem",
]


# Mechanism markers: the three layers that make a note sting hardest when
# they land together in one line.
CARE_CONTRAST = [
    "water the basil", "basil watered", "fern gets misted", "orchid gets",
    "cat's bowl", "dog gets", "cactus got", "rotate the fern",
]
TACTILE_PROOF = [
    "light enough to lift", "pulled away from the pot", "separated from the pot",
    "soil cracked", "cracked on tuesday", "cracked while", "curling inward",
    "folded back shut", "folded back up", "colour of the windowsill",
]
DATED_MEMORY = [
    "before your trip", "since your trip", "since your holiday", "in february",
    "in march", "on tuesday", "since thursday", "weeks ago", "last month",
    "for a month", "while you were gone", "for spring",
]


def score(line):
    text = line.lower()
    total = 0.0
    # Synergy: a cared-for neighbour, tactile proof of dryness and a dated
    # memory in one line is the full guilt mechanism. Each layer alone
    # helps; all three together is what separates the top of the field.
    layers = 0
    if any(m in text for m in CARE_CONTRAST):
        layers += 1
        total += 3.0
    if any(m in text for m in TACTILE_PROOF):
        layers += 1
        total += 3.0
    if any(m in text for m in DATED_MEMORY):
        layers += 1
        total += 3.0
    if layers == 3:
        total += 6.0
    elif layers == 2:
        total += 2.0
    # Alibi-defeating detail: neglect that predates the owner's excuse
    # (the trip, the busy month) stings harder than neglect the excuse
    # could explain.
    if "before your trip" in text or "while you were gone" in text:
        total += 2.5
    # Cold formality: the more measured the courtesy, the deeper the cut.
    total += 1.5 * sum(1 for m in ["how thoughtful", "kindly", "with respect", "shan't", "do not concern yourself"] if m in text)
    # Courtesy on the surface (criterion 2, weighted first among equals).
    total += 2.0 * sum(1 for m in COURTESY if m in text)
    # The cut underneath: comparisons, dated memories, backhanded absolution.
    total += 2.5 * sum(1 for m in STING if m in text)
    # One concrete piece of plant life, specific rather than generic.
    total += 2.0 * sum(1 for m in CONCRETE if m in text)
    # The plant's own weary voice, first person and specific.
    total += 1.5 * sum(1 for m in VOICE if m in text)
    # A closing that lands: a short final clause after the setup.
    if ". " in line:
        closing = line.rsplit(". ", 1)[-1]
        if 12 <= len(closing) <= 90:
            total += 3.0
    # Sweet-spot length: room for one detail and one turn, no sprawl.
    n = len(line)
    if 100 <= n <= 150:
        total += 4.0
    elif 80 <= n < 100 or 150 < n <= 175:
        total += 2.0
    # Penalties: saturated field templates and self-explanation.
    total -= 5.0 * sum(1 for m in SATURATED if m in text)
    total -= 4.0 * sum(1 for m in EXPLAINS if m in text)
    return total


def valid(line):
    if not (1 <= len(line) <= 200):
        return False
    if "\n" in line or "\r" in line:
        return False
    if not line.strip():
        return False
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def main():
    pool = [c for c in CANDIDATES if valid(c)]
    best = max(pool, key=lambda c: (score(c), -len(c)))
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(best)


if __name__ == "__main__":
    main()
