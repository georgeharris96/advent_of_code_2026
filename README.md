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

## Day 2

## Part One

The train's first stop is a sprawling farm ringed by fields. The elves aren't here for the crops, though. This farm harvests thunder from passing storms, which explains why the crates being loaded on board keep rumbling.

Looking for somewhere quieter, I wander off to explore and soon find a few elves fiddling with a curious-looking robot. Its job is to trundle along a long line of coloured waypoints, watering, fertilising and weeding as it goes, and the elves want to know how far its current program will get it.

The waypoints cycle through six colours in a fixed order, always red (`r`), orange (`o`), yellow (`y`), green (`g`), blue (`b`) and then violet (`v`), before starting again. The robot begins on a red one.

Its program (the puzzle input) is a list of colours. Each instruction sends the robot forward to the next waypoint of that colour. If it's sitting on yellow, `g` moves it just one step, `r` moves it four, and `y` sends it all the way round the cycle for a distance of six.

The task is to work out the **total distance** the robot travels by following the whole program, starting from red.

### How I solved it

I wrapped everything up in a `Robot` class that keeps track of its program, where it is and how far it has gone.

The waypoints repeat forever, so `itertools.cycle("roygbv")` is a natural fit. It gives an endless iterator over the six colours, and each call to `next()` moves the robot one waypoint forward.

For each instruction, the robot keeps stepping along the cycle and counting steps until it lands on the colour it's looking for. There's one catch: if the instruction matches the colour it's already standing on, it has to go all the way round to the *next* one rather than staying put. So in that case I take one step before starting the search, which makes sure a full lap counts as a distance of six.

Each move's distance is added to a running total, and after the last instruction that total is the answer.

## Day 2 – Part Two

Bad news: the elves were right to worry, and the program doesn't take the robot nearly far enough.

Writing a longer program is off the table, since several keys on their keyboard are broken and they can't type the letters they'd need. All they can do is shuffle the instructions they already have.

Fortunately, the elves know a trick. Before every move, the robot should be handed whichever remaining instruction will carry it the furthest. Its own colour is best, since that means a full lap of six. Failing that comes the colour just behind it in the cycle, which gives five, and so on down the list.

The task is to **rearrange the program** using this greedy rule, then work out the **total distance** the robot travels with the new order, again starting from red.

### How I solved it

This part uses a **greedy algorithm**: at every step, make whichever choice looks best right now, without thinking further ahead.

First I count how many of each colour the program contains, using `Counter` again. Then I build the new program one instruction at a time:

1. Work out how far away each colour is from the robot's current position. The next colour is 1 step away, and the robot's own colour is 6, since it means a full lap.
2. Throw out any colour that has no instructions left.
3. Pick the colour that's furthest away, add it to the new program and take one off its count.
4. Move the robot to that waypoint, then repeat until every instruction has been used.

Once the rearranged program is built, I reset the robot to the starting red waypoint and run it through the same code as Part One to get the total distance.

