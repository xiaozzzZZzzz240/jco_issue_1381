from typing import TypeVar, Generic, Union, Optional, Protocol, Tuple, List, Any, Self
from types import TracebackType
from enum import Flag, Enum, auto
from dataclasses import dataclass
from abc import abstractmethod
import weakref

from ..types import Result, Ok, Err, Some


class File(Protocol):
    
    @abstractmethod
    def __init__(self, path: str) -> None:
        raise NotImplementedError

    @abstractmethod
    def size(self) -> int:
        raise NotImplementedError


class Group(Protocol):
    
    @abstractmethod
    def __init__(self, a: File, b: File) -> None:
        raise NotImplementedError

    @abstractmethod
    def sizes(self) -> Tuple[int, int]:
        raise NotImplementedError


