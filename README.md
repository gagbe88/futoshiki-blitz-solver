# futoshiki-blitz-solver

Entry for the make.fun contest **Futoshiki Blitz: Fastest Inequality Grid Solver**, slug
`u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989`.

The solver keeps each cell's possible values as a bitmask and settles the board to a fixed point
before it guesses. A cell with one value left clears that value from its row and column. Each
inequality trims the smaller cell below the larger cell's largest value and the larger cell above
the smaller cell's smallest value, and the trimming is queued so a chain of inequalities carries
its bounds through the empty cells. Every row and column is then swept for values that only one
cell can still hold, and the sweep repeats until nothing changes. When the board is still open it
branches on the cell with the fewest values left, smallest value first, and settles each copy.
Input is parsed from bytes with a single split and the grids are written in one buffered join. It
reproduces every kit example and every generated puzzle I checked, including minimal clue 8 by 8
boards of all sizes, and solves 32 hard 8 by 8 boards in about 0.04 seconds of CPU.

[![make.fun contest](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)
[![contest rank](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/gagbe88/futoshiki-blitz-solver/rank.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)
[![contest reward](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/gagbe88/futoshiki-blitz-solver/reward.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)
