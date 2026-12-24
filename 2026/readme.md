## The Wonderful World of Advent of Code 2026 ##
- [Day 1: Dusty Shed](#day-1)
- [Day 2: Fulminating Farmland](#day-2)

## [Day 1: Dusty Shed](https://adventofcode.com/2026/day/1) ##

Considered there could be more than one number with the same number of instances, then promptly forgot, so my first solution which worked for the example didn't work for the full list.  Turns out the .remove() method does only remove the first instance, so I did correctly find 7, 6, and 6 as the most number of occuraces, but searching for "6" as a vlaue twice in the dict just found the first instance.  I fixed this (rather crudely I think) by deleting an entry after finding it.  Part two was a trivial change of max() -> min().

## [Day 2: Fulminating Farmland](https://adventofcode.com/2026/day/2) ##

## Day next ##