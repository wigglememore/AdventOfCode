## The Wonderful World of Advent of Code 2026 ##
- [Day 1: Dusty Shed](#day-1)
- [Day 2: Fulminating Farmland](#day-2)

## [Day 1: Dusty Shed](https://adventofcode.com/2026/day/1) ##

Considered there could be more than one number with the same number of instances, then promptly forgot, so my first solution which worked for the example didn't work for the full list.  Turns out the .remove() method does only remove the first instance, so I did correctly find 7, 6, and 6 as the most number of occuraces, but searching for "6" as a vlaue twice in the dict just found the first instance.  I fixed this (rather crudely I think) by deleting an entry after finding it.  Part two was a trivial change of max() -> min().

## [Day 2: Fulminating Farmland](https://adventofcode.com/2026/day/2) ##

Thought of a couple of ways to do this, psudo code written for both.  I went with the front-loaded-effort solution of making a simple rule table showing the distance from each starting position with each instruction options.  I expect if I was better I could have automated this somehow, but it took maybe two minutes to write in full.  After this it was simple to loop of the list of instructions and add the distance from the table each time.  For part two it was immediately obvious that the longest distance was all the r's, then all the v's, b's, g's, y's, and o's, and creating a new instruction list with the count of each letter from the original instruction string was also quick and easy.

So far a much more gentle start than the last time I did AOC in 2023.

## [Day 3: Foggy Forest](https://adventofcode.com/2026/day/3) ##

Definitely a small step up; took a little bit of thinking and writing psudo-code rather than the solution being immediately obvious.  The logic was fairly simple once written down, although I have severly disappointed the never nesters (and really anyone who desires to write readable code).  I should watch that classic never-nest youtube video and fix it, but it works, so I won't.

Part two again initially felt like another step up from part one, but also quickly again settled when I realised a distance is still just a distance, it's just adding (-(x1 - x), y1 - y) to (x,y) and (x1, y1) to check for the bottom of the square.  Finding the right set of rules to make sure the square was valid, and getting my coordinates and vectors the right way around, took me far longer than I care to admit.

## Day next ##