# Advent of Code 2026

It's the most wonderful time of the year, Advent of Code is back! I'll be updating this repo each day (or thereabouts) with my solutions and a write-up of how I got to them. Happy Holidays!

This year, the North Pole is having a rough time of it. Relentless storms have grounded the planes the elves rely on for supplies, and the stockrooms are running perilously low. If new parts don't arrive by 12th December, there won't be enough time to make all the presents, and Christmas will be in serious trouble.

Thankfully, the elves have a backup plan. In a dusty, cobweb-strewn shed on the outskirts of the complex sits a giant Christmas train, and the old rail network it once ran on still reaches most of the important facilities nearby. While the elves rush about cleaning, organising and loading it for departure, it's become rather clear that I've been volunteered for the journey.

So grab a mince pie, settle in, and let's see if we can get the elves their supplies in time! 🚂🎄

## Day 1
### Part 1
The train is nearly ready to go, with just six kinds of supplies left to load. Every crate, tank, box and bin is marked with an ID number for what's inside, and the elves have even dug out a full list of those IDs (the puzzle input).

The snag is that whatever system once matched IDs to contents has long since vanished, so nobody knows which number means what. One group of elves has been rummaging through crate after crate hunting for gizmos, contraptions and apparatuses with no luck at all. One of them does remember that the shed used to be full of exactly those three things.

That gives a shortcut: if those were the most plentiful items, then the **three most common IDs** in the list should point straight to them.

This one turned out to be pretty straightforward thanks to `Counter` from Python's built-in `collections` library. It takes a list and counts how many times each value appears, so most of the hard work is already done.

The puzzle input is one ID per line. I read the lines in, strip the newline characters and convert each one to an integer. I also added a `test` flag so I could check my logic against a small hand-made list before running it on the real input.

`Counter` has a `most_common(n)` method that returns the `n` most frequent values along with their counts, sorted from most to least common. I only need the IDs themselves, so I keep the first item of each pair:

```python
[id for id, _ in Counter(id_numbers).most_common(n)]
```

With `n=3` this gives the three most common IDs. Multiplying them together gives the answer.

### Part 2

The shortcut paid off. The elves soon track down every gizmo, contraption and apparatus, and they start loading them onto the train.

That leaves three items still to find: thingamabobs, thingamajigs and screws. One elf half-remembers her grandfather grumbling that there were never enough of them. Whenever he needed one, he had to trek right across the shed to reach the few containers that held them.

Turn the earlier logic round, then: if these were the scarcest items, the **three least common IDs** in the list should be the ones to look for.

There isn't a matching `least_common` method on `Counter`, but if you call `most_common()` without an argument it returns every ID sorted by frequency. The least common ones are therefore at the end of the list, and slicing off the last three gives the IDs I need:

```python
[id for id, _ in Counter(id_numbers).most_common()[-n:]]
```

As in Part One, multiplying them gives the answer.


