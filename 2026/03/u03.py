#!/usr/bin/env python3

__motd__ = '--- Day 3: Foggy Forest ---'

__url__ = 'http://adventofcode.com/2026/day/3'


verbose = 0


class Squares:

    def __init__(self):
        self.tree = '#'
        self.grnd = '.' 
        pass

    def is_xy_within_map(self, xy: tuple, map: list[str]) -> bool:
        """ check valid ranges for (x,y) """
        x,y = xy[0], xy[1]
        maxx, maxy = len(map[0]), len(map)
        return 0 <= x < maxx and 0 <= y < maxy

    def get_xy(self, xy: tuple, map: list[str]) -> chr:
        """ return item at (x,y) on the map """
        x,y = xy[0], xy[1]
        if not self.is_xy_within_map(xy, map):
            return None
        c = map[y][x]
        return c

    def is_xy_tree(self, xy: tuple, map: list[str]) -> bool:
        """ is map at (x,y) a teee ? """
        return self.get_xy(xy, map) == self.tree

    def is_xy_square(self, xy: tuple, size: int, map: list[str]) -> bool:
        """ are all sqare corners trees ? """
        x,y = xy[0], xy[1]
        xy1, xy2, xy3 = (x+size, y), (x, y+size), (x+size, y+size)
        return  self.is_xy_tree(xy,  map) \
            and self.is_xy_tree(xy1, map) \
            and self.is_xy_tree(xy2, map) \
            and self.is_xy_tree(xy3, map)

    def is_xy_rotated_square(self, xy: tuple, size: int, rot: int, map: list[str]) -> bool:
        """ are all sqare corners trees ? """
        x,y = xy[0], xy[1]
        xy1, xy2, xy3 = (x+size, y+rot), (x-rot, y+size), (x+size-rot, y+size+rot)
        return  self.is_xy_tree(xy,  map) \
            and self.is_xy_tree(xy1, map) \
            and self.is_xy_tree(xy2, map) \
            and self.is_xy_tree(xy3, map)

    def walk_map(self, map: list[str]) -> tuple:
        """ iterate entire map by xy """
        for x in range(0, len(map[0])):
            for y in range(0, len(map)):
                yield (x,y)

    def try_sq_sizes(self, xy: tuple, map: list[str]) -> int:
        """ generate possible square sizes for xy and map """
        x,y = xy[0], xy[1]
        maxx, maxy = len(map[0]), len(map)
        for size in range(1, maxx - x):
            yield size

    def try_sq_rots(self, xy: tuple, map: list[str]) -> int:
        """ generate possible square rotations for xy and map """
        x,y = xy[0], xy[1]
        maxx, maxy = len(map[0]), len(map)
        for rot in range(0, maxy - y):
            yield rot

    def task_a(self, input):
        """ task A """
        forest, cnt = input, 0
        for xy in self.walk_map(forest):
            if not self.is_xy_tree(xy, forest): continue
            for size in self.try_sq_sizes(xy, forest):
                if self.is_xy_square(xy, size, forest):
                    cnt += 1
                    if verbose: print(f"SQ at xy:{xy} size:{size}")
        return cnt

    def task_b(self, input):
        """ task B """
        forest, cnt = input, 0
        for xy in self.walk_map(forest):
            if not self.is_xy_tree(xy, forest): continue
            for size in self.try_sq_sizes(xy, forest):
                for rot in self.try_sq_rots(xy, forest):
                    if verbose: print(f"? at xy:{xy} size:{size} rot:{rot}")
                    if self.is_xy_rotated_square(xy, size, rot, forest):
                        cnt += 1
                        if verbose: print(f"SQ at xy:{xy} size:{size} rot:{rot}")
        return cnt


def testcase(sut, input, result, task_b=False):
    """ testcase verifies if input returns result """
    # read default input file
    if input is None:
        data = __file__.replace('.py', '.input')
        with open(data) as f:
            input = [ line.strip() for line in f ]
    #
    print(f"TestCase {"B" if task_b else "A"} ", end='')
    print(f"for input: {data if 'data' in vars() else input}", end='')
    print(f"\t expected result: {result} ", end='')
    r = sut.task_a(input) if not task_b else sut.task_b(input)
    print(f"got: {r} \t {'[ OK ]' if r == result else '[ ERR ]'}")
    print()

# ========
#  Task A
# ========

inputa = """
#...#
.....
.....
.....
#...#
"""
# test cases
testcase(Squares(),  inputa[1:].splitlines(),  1)

inputa = """
.##..
.##.#
.....
#.##.
..##.
"""
testcase(Squares(),  inputa[1:].splitlines(),  2)

inputa = """
#.#.#
.....
#.#.#
.....
#.#.#
"""
testcase(Squares(),  inputa[1:].splitlines(),  5)

inputa = """
#####
#####
#####
#####
#####
"""
testcase(Squares(),  inputa[1:].splitlines(),  30)

# 277
testcase(Squares(),  None,  277)

# ========
#  Task B
# ========

inputb = """
#...#
.....
.....
.....
#...#
"""
# test cases
testcase(Squares(),  inputb[1:].splitlines(),  1, task_b=True)

inputb = """
.#...
....#
.....
#....
...#.
"""
# test cases
testcase(Squares(),  inputb[1:].splitlines(),  1, task_b=True)

inputb = """
..#..
.....
#...#
.....
..#..
"""
# test cases
testcase(Squares(),  inputb[1:].splitlines(),  1, task_b=True)

inputb = """
....#..
.......
#......
.......
......#
.......
..#....
"""
# test cases
testcase(Squares(),  inputb[1:].splitlines(),  1, task_b=True)

inputb = """
#..#..#
.......
.......
#..#..#
.......
.......
#..#..#
"""
# test cases
testcase(Squares(),  inputb[1:].splitlines(),  6, task_b=True)

inputb = """
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..
"""
# test cases
testcase(Squares(),  inputb[1:].splitlines(),  6, task_b=True)

inputb = """
#.###
.##.#
##.##
.#.#.
.##.#
"""
# test cases
testcase(Squares(),  inputb[1:].splitlines(),  5, task_b=True)

inputb = """
#######
#######
#######
#######
#######
#######
#######
"""
# test cases
testcase(Squares(),  inputb[1:].splitlines(),  196, task_b=True)

# 1103
testcase(Squares(),  None,  1103, task_b=True)
