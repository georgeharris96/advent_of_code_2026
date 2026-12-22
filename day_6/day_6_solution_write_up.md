# Day 6

## Part 1

The airfield's new lighting system is a square grid of lights. Each light is wired to the lights directly above, below, left and right of it, but the whole thing has arrived in a tangle. The instruction manual lists which lights are connected, and the task is to find the ID of the light in the exact middle of the grid.

### How I solved it

**Parsing.** Each line is a light ID, a dash, then a comma-separated list of the lights it's connected to. A regex, `(\d+)-(.+)`, splits each line into the light and its connection list, and the list is then split on commas.

**Building the graph.** The connections aren't directional, and the manual often lists each wire only once (`3-1` with no matching `1-3`). Some lights never even get a line of their own. So for every line I add the connections to the light's list, and then add the light to each connection's list. My first attempt also added the other lights on the same line as neighbours of each other. That was wrong, because `5-7,6,2` says nothing about whether 7, 6 and 2 are connected to each other.

**Finding the middle by peeling the grid like an onion.** A light's number of connections gives away its position in the grid:

| Connections | Position |
|---|---|
| 2 | corner |
| 3 | edge |
| 4 | interior |

Removing every light with fewer than 4 connections strips off the whole outer ring and leaves a smaller square grid. The lights on that inner grid's edge now have fewer connections too, so the same rule works again. I keep peeling rings until only one light is left, and that's the middle.

The one thing to get right is removing a whole ring at once. I collect every light with fewer than 4 connections first, then remove them all. If I removed lights while still checking, interior lights would lose neighbours partway through a round and get stripped too early.

## Part 2

Now the grid has to be placed at the right coordinates in the right orientation. The positions of lights 1, 2 and 3 are given, and the grid has to be rotated, flipped and shifted until those three lights line up. The answer is where light 2026 ends up.

### How I solved it

I split this into two steps: lay the grid out in a frame of my own, then find the transform that maps my frame onto the Elves' frame.

**Step 1: laying out the grid with two breadth-first searches.**

- I pick any corner (a light with 2 connections) as my origin and run a BFS from it to get every light's distance from the origin.
- I then pick a second corner that shares a side with the origin. The neighbouring corners are n−1 steps away and the opposite corner is 2(n−1) steps away, so the nearest other corner is always a neighbouring one. I run a second BFS from that corner.
- In a grid, BFS distance is the same as Manhattan distance. If the side length is `s` (the distance between the two corners), then for any light:
  - `d_origin = x + y`
  - `d_neighbour = (s − x) + y`
- Adding the two equations and rearranging gives `y = (d_origin + d_neighbour − s) / 2` and `x = d_origin − y`.

That gives every light a coordinate, and no row-by-row filling is needed.

**Step 2: finding the orientation.** A square has 8 possible orientations: 4 rotations, each with or without a mirror flip. Each one is a matrix that swaps and/or negates the coordinates. For each orientation:

1. Measure every light's offset from light 1 in my frame.
2. Apply the orientation to that offset.
3. Add light 1's target position.
4. Check whether lights 1, 2 and 3 all land on their given coordinates.

Exactly one orientation matches. Light 2026's position under that orientation is the answer.

Trying all 8 also means I didn't have to work out whether the puzzle's coordinates were (x, y) or (row, column). An axis swap is just one of the 8 orientations, so the search covers it automatically.

**Checking it.** I ran the worked example first. With 1, 2 and 3 placed at 11,20, 10,22 and 12,20, light 7 came out at 12,22 as expected, and then I ran the real input.