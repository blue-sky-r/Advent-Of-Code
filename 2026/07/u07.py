#!/usr/bin/env python3

__motd__ = '--- Day 7: Lava Flows ---'

__url__ = 'http://adventofcode.com/2026/day/7'

import re

verbose = 0


class FindShovel:

    def __init__(self):
        pass

    def find_node_xy(self, id: str, smap: dict):
        """  """
        node = smap[id]
        # found
        if node['verb'] == 'is at':
            xy = node['xy']
        # diff = +x,-y from ABC
        elif node['verb'] == 'diff':
            refxy = self.find_node_xy(node['node'], smap)
            xy = node['xy'][0] + refxy[0], node['xy'][1] + refxy[1]
        # half between
        elif node['verb'] == 'is between':
            ref1xy = self.find_node_xy(node['node'][0], smap)
            ref2xy = self.find_node_xy(node['node'][1], smap)
            xy = (ref1xy[0] + ref2xy[0]) // 2, (ref1xy[1] + ref2xy[1]) // 2
        else:
            print(f"ERR - node.id {id} is missing from map")
        return xy

    def parse_instructions(self, input: list) -> dict:
        """ parse instructions to dict 
        "SHOVEL is between F and C" -> 
        "SHOVEL": { 
            'line': "SHOVEL is between F and C",
            'verb': 'between' | 'at' | 'diff',
            'xy':   (123,4456),
            'node': 'AB' | ('F', 'C')
        }
        """
        inputre = [
            # ABC is at 10606,13707
            r'(?P<node>[A-Z]+) (?P<verb>is at) (?P<x>\d+),(?P<y>\d+)',
            # D is between E and B
            r'(?P<node>[A-Z]+) (?P<verb>is between) (?P<refnode1>[A-Z]+) and (?P<refnode2>[A-Z]+)',
            # BC is +17,-161 from ADE
            r'(?P<node>[A-Z]+) (?P<verb>is) (?P<x>(\+|\-)\d+),(?P<y>(\+|\-)\d+) from (?P<refnode>[A-Z]+)',
        ]
        # shovel map
        smap = {}
        for line in input:
            if not line: continue
            for regex in inputre:
                m = re.fullmatch(regex, line)
                if not m: continue
                key, verb, xy, node = m.group('node'), m.group('verb'), None, None
                # process ref
                if verb == 'is at':
                    xy = int(m.group('x')), int(m.group('y'))
                if verb == 'is between':
                    node = m.group('refnode1'), m.group('refnode2')
                if verb == 'is':
                    xy = int(m.group('x')), int(m.group('y'))
                    node = m.group('refnode')
                    verb = 'diff'
                # store into shovel map dict
                smap[key] = {
                    'line': line,
                    'verb': verb,
                    'xy':   xy,
                    'node': node
                }
                break
            else:
                print(f"ERR - invalid input line [{line}]")
        return smap
    
    def task_a(self, input):
        """ task A """
        smap = self.parse_instructions(input)
        xy = self.find_node_xy('SHOVEL', smap)
        return xy

    def task_b(self, input):
        """ task B """
        return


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
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
"""
# test cases
testcase(FindShovel(),  inputa.splitlines(),  (10185,13797))

# 18360, 14915
testcase(FindShovel(),  None,  (18360, 14915))
