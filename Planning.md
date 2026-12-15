# Planning
The main file contains an algorithm intended to brute force solve sudoku puzzles of any difficulty level.

## Rules of Sudoku
1. Fill a 9x9 grid with numbers 1-9
2. Each row, column, and 3x3 box must contain all numbers 1-9 without repeating any
3. You can only put one number in each square, unless they are notes
4. The game is over when the entire grid is filled in correctly



## My new thought process

There can be two ways we parse a sudoku board, either:

1. Take it in, in it's number form where every 9 digits is a new line 123456789234567891
   In this example there are 18 numbers which represent two lines
   For this we want to convert it to a matrix based array like the example below

2. Or alternatively we 

Once we have parsed the class in an acceptable format, we want to process the data.
For this we will use the following logic:

1. Have two 2d matrices where the first one represents the current numbers of the solved sudoku
   and the second represents the options for those empty squares
   
2. Once we build the second matrix we can start the solving process

3. In the second matrix if a square's options is empty then that square is already solved
   otherwise we can perform our first pass and check if that square row/column/box contains a number that
   the row/column/box doesn't and if it does and that option is valid we will update the first matrix
   and make the square's options empty

4. Once all of the above is completed and we have multiple options where there are multiple 50/50
   we will then implement algorithm x for the exact cover problem
