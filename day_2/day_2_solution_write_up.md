# Day 2

## Part 1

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

## Part 2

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
