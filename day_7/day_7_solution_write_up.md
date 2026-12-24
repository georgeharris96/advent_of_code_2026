# Day 7

The train pulls up at the foot of a huge volcano. Somewhere under all that ash and rock is the next thing on the list: a barrel of quantum uncertainty. Digging it up would be a lot easier if anyone had remembered to pack a shovel.

Luckily, there's a spare hidden nearby, and one of the elves keeps directions to it taped inside his hat. Less luckily, the directions cover hundreds of other places too, in no particular order, and most of them only make sense once you know where somewhere else is.

## Part 1

Each line of the directions describes a named location in one of three ways:

- a fixed pair of coordinates
- an offset from another location
- the point exactly halfway between two other locations

The task is to find the coordinates of the location called `SHOVEL`.

### How I solved it

**Building a graph**

My first thought was a graph, as each location depends on others. Every instruction becomes a node that stores its type, its numbers and the names it depends on. Alongside that, I kept a reverse lookup from each name to the instructions that are waiting for it. As the links are stored by name, it doesn't matter what order the lines come in.

**Working out the locations**

Building the graph doesn't give you any positions, so the next step was Kahn's algorithm, a type of topological sort:

1. Put every location with fixed coordinates in a queue.
2. Take a name from the queue and look up which instructions are waiting for it.
3. Reduce each of those instructions' count of missing dependencies by one.
4. When a count reaches zero, calculate the location and add its name to the queue.

An offset is a simple addition, and a halfway point is the average of the two ends. Anything that depends on an undefined location never reaches zero, so it gets left alone without any special handling.

**The bug**

This worked on the example and then crashed on the real input, because a location I needed had no coordinates yet. I had assumed that each location was only described once. When I printed the repeats, there were 186 of them. Each new description was overwriting the last one, while the reverse lookup still pointed to both.

The fix was to count missing dependencies per *instruction* instead of per *location*. An instruction is ready when all of its dependencies are known, but a location only needs one of its instructions to be ready. Any others that become ready later are used to check the answer.

## Part 2

The shovel turns up, but now nobody can remember where the barrel was buried. All the elf with the hat can tell us is that it's under a giant `X`. That means going back to the same directions, this time to find the location called `X`.

### How I solved it

I started by changing `SHOVEL` to `X` in my Part 1 code. It couldn't find it.

**Working backwards**

Part 1 only uses an instruction to find the location it describes, but each one is really an equation. If you know every location in it except one, you can work out the one that's missing:

| Instruction | Missing | Calculation |
|---|---|---|
| `Y` is an offset from `X` | `X` | `Y - offset` |
| `Z` is halfway between `X` and `Y` | `X` | `2Z - Y` |

This meant counting *every* unknown location in an instruction, including the one being described, and using the instruction once only one was left. That's called constraint propagation, and it was a fairly small change to the Part 1 loop.

It still couldn't find `X`.

**Solving instructions together**

Following the unsolved instructions outwards from `X` led to 582 unknown locations, 44 known ones and 489 instructions. Every instruction left had at least two unknowns, so none of them could be solved alone. Some can be solved as a group, though. Take these three:

- `P` is at `5,5`
- `P` is halfway between `X` and `Q`
- `Q` is `+10,+0` from `X`

The last two both have two unknowns, but put them together and `X` has to be at `0,5`.

That makes it a set of simultaneous equations, so the final step was Gaussian elimination:

1. Write each unsolved instruction as an equation, with the known locations moved to the right-hand side.
2. Pick an unknown from each equation and eliminate it from all the others.
3. Any equation left with a single unknown gives that location.

With fewer equations than unknowns, there was no way to solve for everything. That turned out not to matter, as there was enough to pin down `X`.

**One last bug**

The first version of the elimination stopped with an error, because I had assumed that every location would be at whole coordinates. At least one of them sits on a half. Using Python's `Fraction` keeps those values exact, so nothing gets rounded along the way. With that check removed, out came the `X`, and the elves could start digging.