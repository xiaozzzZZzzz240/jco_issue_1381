from typing import TypeVar, Generic, Union, Optional, Protocol, Tuple, List, Any, Self
from types import TracebackType
from enum import Flag, Enum, auto
from dataclasses import dataclass
from abc import abstractmethod
import weakref

from ..types import Result, Ok, Err, Some
from ..exports import itf0_tmmdqdfhit

class Itf0Tmmdqdfhit(Protocol):

    @abstractmethod
    def open_temp(self) -> itf0_tmmdqdfhit.File:
        raise NotImplementedError

    @abstractmethod
    def make_group(self, a: itf0_tmmdqdfhit.File, b: itf0_tmmdqdfhit.File) -> itf0_tmmdqdfhit.Group:
        raise NotImplementedError


class Run(Protocol):

    @abstractmethod
    def run(self) -> None:
        """
        Run the program.
        
        Raises: `wit_world.types.Err(None)`
        """
        raise NotImplementedError


