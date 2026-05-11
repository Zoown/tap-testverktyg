from dataclasses import dataclass


@dataclass
class Book:
    id: int
    author: str
    title: str
    is_favorite: bool = False