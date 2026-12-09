#!/usr/bin/env python3

__motd__ = '--- Day 2: Fulminating Farmland ---'

__url__ = 'http://adventofcode.com/2026/day/2'


verbose = 0


class Distance:

    def __init__(self, waypoints: str):
        self.waypoints = waypoints
        self.pos = 0

    def current_pos(self) -> chr:
        """ return current position """
        return self.waypoints[self.pos]

    def next_pos(self) -> chr:
        """ move to the next position """
        self.pos = (self.pos + 1) % len(self.waypoints)
        return self.current_pos()
    
    def goto(self, point: chr) -> int:
        """ goto the point and return distance walked """
        dist = 0
        while True:
            self.next_pos()
            dist += 1 
            if self.current_pos() == point:
                break
        return dist
    
    def task_a(self, input):
        """ task A """
        dist = 0
        for wp in input:
            dist += self.goto(wp)
            if verbose: print(f"wp:{wp} dist:{dist}")
        return dist

    def task_b(self, input):
        """ task B """
        return


def testcase(sut, input, result, task_b=False):
    """ testcase verifies if input returns result """
    # read default input file
    if input is None:
        data = __file__.replace('.py', '.input')
        with open(data) as f:
            for line in f:
                input = line.strip() 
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

waypoints = "roygbv"
# test cases
testcase(Distance(waypoints),  "obbvb",   16)
testcase(Distance(waypoints),  "roygbv",  11)
testcase(Distance(waypoints),  "vbgyor",  30)
testcase(Distance(waypoints),  "vvvvvv",  35)

# 3568
testcase(Distance(waypoints),  None,  3568)
