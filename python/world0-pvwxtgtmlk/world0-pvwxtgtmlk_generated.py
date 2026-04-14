from __future__ import annotations

import sys

from wit_world import exports
import wit_world.exports.itf0_tmmdqdfhit as itf0_tmmdqdfhit

sys.modules.setdefault("itf0_tmmdqdfhit", itf0_tmmdqdfhit)


class File(itf0_tmmdqdfhit.File):
    _sizes: dict[str, int] = {}

    def __init__(self, path: str) -> None:
        self._path = path
        File._sizes.setdefault(self._path, 0)
        print(f"[dbg] py: file.__init__ path={self._path}")

    def size(self) -> int:
        out = File._sizes.get(self._path, 0)
        print(f"[dbg] py: file.size path={self._path} -> {out}")
        return out


class Group(itf0_tmmdqdfhit.Group):
    def __init__(self, a: File, b: File) -> None:
        self._a = a
        self._b = b
        print("[dbg] py: group.__init__")

    def sizes(self) -> tuple[int, int]:
        sa = self._a.size()
        sb = self._b.size()
        print(f"[dbg] py: group.sizes -> ({sa}, {sb})")
        return (sa, sb)


class Itf0Tmmdqdfhit(exports.Itf0Tmmdqdfhit):
    _seq: int = 0

    def open_temp(self) -> File:
        Itf0Tmmdqdfhit._seq += 1
        path = f"mem://f-{Itf0Tmmdqdfhit._seq}"
        File._sizes[path] = Itf0Tmmdqdfhit._seq
        print(f"[dbg] py: open_temp path={path} size={Itf0Tmmdqdfhit._seq}")
        return File(path)

    def make_group(self, a: File, b: File) -> Group:
        print("[dbg] py: make_group")
        return Group(a, b)


class Run(exports.Run):
    def run(self) -> None:
        return None
