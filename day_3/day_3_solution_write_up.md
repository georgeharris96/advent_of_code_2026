# Day 3

The train pulls up in the middle of a damp, misty forest, and the Elves pile out in search of petrichor, the smell of rain on earth. Only the finest will do, and the finest comes from wild, natural woodland. The trouble is that nobody can remember whether this patch of forest grew on its own or was planted.

Planted forests give themselves away. Afforestation rules space the trees out evenly, and even after years of neglect the old planting pattern can still show through. Armed with a map of every tree in the area, the job is to hunt for those patterns by counting every set of four trees that sit on the corners of a perfect square. Part 1 looks for squares lined up with the grid. In Part 2 the Elves remember the planters were never that tidy, and the squares can be tilted at any angle.

## Part 1

Count every square on the map whose four corners are trees and whose sides run along the grid lines.

### How I solved it

I converted the map into a NumPy array of 1s (trees) and 0s (ground). With 0s and 1s, multiplication works like AND: the product is 1 only if every value is 1. So a whole set of corners can be checked with a single multiplication.

An upright square is fixed by its top row `i`, its left column `j` and its side length `d`. Its corners are:

```
A = (i, j)        B = (i, j+d)
C = (i+d, j)      D = (i+d, j+d)
```

The solution works in two steps:

1. **Find the complete vertical edges.** For each row `i`, multiply it element by element with each row below it. The result `p` has a 1 wherever *both* rows have a tree in that column, which means that column is a complete edge (A × C on the left, B × D on the right).
2. **Find two edges exactly `d` apart.** Shift `p` left by `d`, filling the gap with zeros, and multiply it by the unshifted `p`. Each remaining 1 is the left edge of a square, so summing gives the number of squares between those two rows.

Doing this for every pair of rows and adding the totals gives the answer. Counting each square from its left edge means it is never counted twice.

Things that caught me out:
- **Row index vs. distance.** `d` must be the *gap* between the two rows, not the row number. In the comparison against `tree_map[i+1:]`, index `t` corresponds to `d = t + 1`.
- **Shift `p`, not the row.** Shifting the original row only brings across the top-right corner, so one corner never gets checked. `p` holds both rows, so shifting `p` checks both corners on the right edge.
- **`np.roll` wraps around.** It feeds values from one end back in at the other, which creates squares that don't exist. Zero-filling the shift avoids this.
- The first example map passed even with several of these bugs. Test maps with trees in the middle rows (such as the all-`#` 5×5 grid, which has 30 squares) exposed them.

## Part 2

The same count, but now squares can be at any angle.

### How I solved it

I first tried to extend the Part 1 bitmask approach to tilted squares, but it quickly got hard to follow. So I switched to working with pairs of trees.

The key idea is that the corners of a square chain together. Each move from one corner to the next is the previous move turned 90°, and a move of `(Δi, Δj)` turns into `(Δj, −Δi)`. So any two trees, if they are neighbouring corners, fix where the other two corners must be.

1. Collect the `(i, j)` position of every tree, and also put them in a set for fast lookups.
2. For every ordered pair of different trees `P` and `Q`:
   - take the move from `P` to `Q`: `(Δi, Δj)`
   - turn it and add it to `Q` to get `R = (Q_i + Δj, Q_j − Δi)`
   - reverse the original move from `R` to get `S = (R_i − Δi, R_j − Δj)`
   - if `R` and `S` are both trees, count it
3. Each square is found once from each of its four sides, so divide the total by 4.

With 1,466 trees that's about 2.1 million pairs. Because the lookups use a set, it runs in a few seconds.

Things that caught me out:
- **A turn needs a sign flip.** Swapping `Δi` and `Δj` on their own gives a reflection, not a turn.
- **Rows with `Δi`, columns with `Δj`.** A copy-paste slip used `Δi` for the column part of `S`, and every square was missed.
- **Set, not list.** Checking a list means scanning all 1,466 positions on every lookup. A set does the check immediately.
- The all-`#` 7×7 map (196 squares) and the tilted single-square example were good checks before running the real input.