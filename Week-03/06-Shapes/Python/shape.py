from abc import ABC, abstractmethod


class Shape(ABC):
    def __init__(self, color: str):
        self.color = color

    @abstractmethod
    def calculate_area(self) -> float: ...

    @abstractmethod
    def calculate_perimeter(self) -> float: ...
