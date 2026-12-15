"""

"""

from typing import List, int, bool

class options:
    def __init__(self, puzzle: List(List[int])):
        self.first_matrix = puzzle
        self.second_matrix = self.__second_matrix_generate(self.first_matrix)
    
    def __fill(self) -> bool:
        pass
    
    def __second_matrix_generate(self, puzzle):
        pass
    
    def __check_duplicated(self, second_matrix) -> bool:
        pass