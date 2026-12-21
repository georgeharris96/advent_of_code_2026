# Day 5

## Part 1

Arriving at a manufacturing facility to collect tanks of magic smoke, I found a group of Elves struggling with a "fancy microwave". Its screen starts at `0`, and instead of normal number keys it has unusual buttons:

- `[A]` appends `A` to the display (replacing it if the display is `0`)
- `[*A]` multiplies the display by `A`
- `[/A]` divides the display by `A`, rounded down
- `[A->B]` replaces every `A` digit with `B`
- `[oct]` replaces the display with its octal representation
- `[bksp]` removes the rightmost digit

The Elves wanted to know every number they could reach with at most three button presses. The answer is the sum of all the distinct reachable numbers.

### How I solved it

With only around six buttons and three presses, brute force was the obvious route. There are 1 + 6 + 36 + 216 = 259 possible sequences, which is tiny.

My first attempt used `combinations_with_replacement` to generate the sequences, but that was wrong: order matters here (`[9][*9]` gives 81, while `[*9][9]` gives 9), and combinations treat those as the same thing. Switching to `itertools.product` with `repeat=n` for each length from 0 to 3 gave every ordered sequence.

I then wrote one function per button type and a function that uses regex to work out which type a button is and extract its numbers. Each sequence is run from `"0"`, and the final value is collected. Bugs I hit along the way:

- **Division returning floats.** I'd used `/` instead of `//`, so `0 / 2` became `"0.0"`, which then broke `int()` in the multiply step.
- **Octal slicing.** `oct()` returns a string with a `0o` prefix, so the digits start at index 2, not 1.
- **Counting duplicates.** Many sequences reach the same number, so the results have to go into a set before summing.

## Part 2

While their code compiles, the Elves have time for more than three presses, so now they want every number reachable with any number of presses. The catch is that the screen can only display four digits: if a button would push the value past 9999, it does nothing instead. Again, the answer is the sum of every distinct reachable number.

### How I solved it

Brute force was no longer an option, because "any number of presses" means the sequences go on forever.

The key insight is that the next value depends only on the current value and the button pressed, not on how you got there. With the cap, there are at most 10,000 possible states (0 to 9999). That turns the puzzle into a graph reachability problem: each number is a node, each button press is an edge, and the question is which nodes you can reach from 0.

I solved it with a breadth-first search:

1. Start with a `seen` set and a `frontier` list, both containing `"0"`.
2. Each round, apply every button to every value in the frontier.
3. Normalise each result (convert to an integer and back, so `"009"` becomes `"9"`). Skip it if it's above 9999 or already seen. Otherwise, add it to `seen` and to the next frontier.
4. Stop when a round finds nothing new (the frontier is empty), then sum `seen`.

This needs at most about 60,000 button applications, so it runs instantly.

Getting there took a few attempts:

- **Looping over a list while appending to it.** I'd set `numbers_to_test = possible_numbers`, which makes a second name for the same list rather than a copy. The `for` loop kept growing and never finished. Building a separate `next_frontier` list each round fixed it.
- **No visited check.** Without a seen set, values like 0 kept being rediscovered and the search never ended.
- **`and` instead of `or`.** The skip condition should be "too big *or* already seen".
- **Type mismatch.** I was checking whether an integer was in a set of strings, which is never true.
- **Off by one.** 9999 itself is a valid display value, so the check has to be "above 9999", not "9999 or above".

### Known limitations

My regex matches single digits only, so buttons with multi-digit numbers (such as `[*11]`) wouldn't parse correctly. This didn't affect my input, so I left it.