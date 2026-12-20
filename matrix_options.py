"""

"""

from typing import List, int, bool

class options:
    def __init__(self, puzzle: List(List[int])):
        self.first_matrix = puzzle
        self.second_matrix = self.__second_matrix_generate(self.first_matrix)
    
    def __fill(self) -> bool:
        """
            Check each square (3x3), row (1-9), and column (1-9)
            If each 
        """
        pass
    
    def __second_matrix_generate(self, puzzle):
        """
            Generate a secondary matrix and fill in each square with its perspective choice
        """
        pass
    
    def __check_duplicated(self, second_matrix) -> bool:
        """
            Check that if each row and column doesn't contain x number
        """
        pass