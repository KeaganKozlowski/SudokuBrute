"""

The point of this class is to figure out the type of input we are parsing and then convert that parse input to a desired output to perform operations on

"""

from typing import int, List

class parsing:
    def __init__(self, puzzle):
        self.puzzle = puzzle
        if List[int] in self.puzzle:
            self.__matrix_based(self.puzzle)
        else:
            self.__numbers_based(self.puzzle)
        
    def __numbers_based(self, puzzle) -> List(List[int]):
        """
        We want to covert this input to a matrix based output
        """
        temp, res = [], []
        for e in puzzle:
            if len(temp) < 3:
                temp.append(e)
            else:
                res.append(temp)
                temp = []
                    
    def __matrix_based(self, puzzle)  -> List(List[int]):
        """
        Input is already in a format we desire
        """
        return puzzle