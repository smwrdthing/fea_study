from __future__ import annotations
from abc import ABC
from dataclasses import dataclass, field
from typing import Literal
from enum import IntEnum
import numpy as np


type UniqueID = int
type Vector6D = np.ndarray[tuple[Literal[6]], np.dtype[np.float64]]
type SquareMatrix = np.ndarray[tuple[int, int], np.dtype[np.float64]]


# NOTE on dev. strategy: general FEA code should be numeric. Anything symbolic is likely
#      small enough to be coded in-place when needed. Developing code to handle both
#      representations simultaneouly makes things complicated


class DOF(IntEnum):
    """Access indices for Vector6D"""
    X, Y, Z, PHIX, PHIY, PHIZ = 0, 1, 2, 3, 4, 5


class Entity(ABC):
    """Represents unique entity in FEA model (node or element) with unique
    identificator"""

    def __init__(self) -> None:
        self.id: UniqueID = generate_id()
        # Entity ID generation must be handled appropriately, ideally we want to
        # account for nodes and elements separately


@dataclass
class Node(Entity):
    """Represents generic node with 6 DoFs. Node knows it's location and displacement,
    it also senses applied loads"""

    location: Vector6D
    displacement: Vector6D
    load: Vector6D
    ndof: int


@dataclass
class Element(Entity):
    """Represents generic element with an arbitrary number of generic nodes.
    Keeps track of all involve nodes, knows it's stiffness"""

    nodes: list[Node] | tuple[Node, ...]
    stiffness: SquareMatrix


def generate_id() -> UniqueID: pass
