#!/usr/bin/env python3

__motd__ = '--- Day 01: Dusty Shed ---'

__url__ = 'http://adventofcode.com/2026/day/1'

verbose = 0

class IdCount:

    def __init__(self):
        pass

    def id_count(self, lst: list) -> dict:
        """ returns { id: count } dict """
        idcnt = {}
        for id in lst:
            if id in idcnt: continue
            idcnt[id] = lst.count(id)
        return idcnt

    def multiply(self, lst: list) -> int:
        """ product """
        m = 1
        for i in lst:
            m = m * i
        return m

    def task_a(self, input):
        """ task A """
        idcnt = self.id_count(input)
        top3 = sorted(idcnt, key=idcnt.get, reverse=True)[:3]
        m = self.multiply([int(i) for i in top3])
        return m

    def task_b(self, input):
        """ task B """
        idcnt = self.id_count(input)
        top3 = sorted(idcnt, key=idcnt.get, reverse=True)[-3:]
        m = self.multiply([int(i) for i in top3])
        return m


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

inputa = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""
# test cases
testcase(IdCount(), inputa.splitlines(), 186276)

# 16309368
testcase(IdCount(), None, 16309368)

# ========
#  Task B
# ========

# test cases
testcase(IdCount(), inputa.splitlines(), 193050, task_b=True)

# 60294190
testcase(IdCount(), None, 60294190, task_b=True)
