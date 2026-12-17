# Day 4

## Part 1

The train pulls up at a top-secret port at the North Pole, beside rows of shipping containers. The elves are after one shipment in particular, a delivery of parabolas, but recent storms have left the port in a mess. Even the barcodes on the containers have been damaged too badly to read.

The elves have already listed every barcode (the puzzle input), one per line. A barcode is a sequence of six colours: red (`r`), orange (`o`), yellow (`y`), green (`g`), blue (`b`) and violet (`v`). Wherever a colour couldn't be read, there's a question mark (`?`) instead, and those positions can be printed in any colour.

Every barcode has to be reprinted, and the printer charges per instruction, not per colour printed. You give it a list of colours, and it repeats that list until the barcode is long enough, cutting off whatever is left over. For example, `rgb` produces `rgbrgbrgbr`, so that barcode only costs three instructions.

The task is to find the **fewest instructions** needed for each barcode and add them all up.

### How I solved it

My first attempt took longer and longer chunks from the start of the barcode, repeated each one and checked whether the barcode appeared in the result. That works when every colour is known, but it falls apart once there are question marks. The right instructions can need a real colour where the barcode has a `?`, and a plain string comparison treats `?` as a character, not as "anything goes".

The key insight is that if the instructions are `length` long, the printer uses instruction number `position % length` at each position. So every position that shares that remainder must have been printed by the same instruction, and must therefore be the same colour. For example, with five instructions, positions 0, 5, 10 and so on all come from instruction 0.

That turns the problem into a check I can run for each possible length, starting at 1:

1. Set up one empty slot for each instruction.
2. Go through the barcode, skipping any `?`. For each known colour, work out which instruction printed it and look at that slot:
   - if it's empty, store the colour;
   - if it already holds the same colour, carry on;
   - if it holds a different colour, this length can't work, so stop and try the next one.
3. If I get to the end of the barcode without a clash, this length is the answer.

The first length that passes is the smallest, because I try them in increasing order. There's always an answer, since a length equal to the whole barcode gives each position its own instruction. A barcode made entirely of question marks passes straight away at a length of 1.

Running this on every barcode and adding up the results gives the answer.

## Part 2

It turns out the elves' list was never a list of barcodes. It was one very long barcode, and nobody knows how all the newlines got into it.

The task is the same as before, just for the single giant barcode: find the **fewest instructions** needed to reprint it.

### How I solved it

The algorithm doesn't need to change. I strip every line of whitespace (newlines, plus any stray carriage returns or spaces), join the lines into one long string with nothing between them, and run it through the same function as Part 1, just once.

One shortcut I had to avoid was only checking lengths that divide the barcode's length exactly. The printer cuts off partway through its instructions, so the answer doesn't have to divide evenly into the barcode.