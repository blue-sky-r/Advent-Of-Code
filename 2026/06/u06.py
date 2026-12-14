#!/usr/bin/env python3

__motd__ = '--- Day 6: Obscured Airfield ---'

__url__ = 'http://adventofcode.com/2026/day/6'

import math

verbose = 0


class Lights:

    def __init__(self):
        pass

    def print_map(self, conmap: dict):
        """ print connection map """
        for k in sorted(conmap.keys()):
            print(f"node:{k} {conmap[k]}")
        
    def walk_node(self, node, conmap) -> list:
        """ walk from node """
        return conmap[node]

    def walk_nodes(self, nodes, conmap) -> list:
        """ walk from all nodes one step """
        walked = []
        for node in nodes:
            for connected in self.walk_node(node, conmap):
                if connected not in walked:
                    walked.append(connected)
        return walked

    def center_reached(self, reached: dict) -> list:
        """ intersection would bu the center """
        center = None
        for corner, reach in reached.items():
            if center:
                center = center.intersection(set(reach))
            else:
                center = set(reach)
        return list(center)

    def find_center(self, conmap: dict) -> str:
        """ walk from 4 corners and we meet in the center """
        corners, borders, internals = self.classify_modes(conmap)
        walked = {}
        for corner in corners:
            walked[corner] = conmap[corner]
        while True:
            connected = {}
            for corner in corners:
                connected[corner] = self.walk_nodes(walked[corner], conmap)
                walked[corner] = list(set(walked[corner]) | set(connected[corner]))
            center =  self.center_reached(connected)
            # center reached
            if len(center) == 1:
                return center[0]
        return

    def classify_modes(self, conmap: dict):
        """ classify nodes corner, border, internals """
        corners, borders, internals = [], [], []
        for node,con in conmap.items():
            cnt = len(con)
            # corners
            if cnt == 2:
                corners.append(node)
                continue
            # borders
            if cnt == 3:
                borders.append(node)
                continue
            # internals
            if cnt == 4:
                internals.append(node)
                continue
            print(f"ERR - node {node} has {cnt} connections {con}")
        return corners, borders, internals

    def parse_connections(self, input) -> dict:
        """  a-b,c will add a-b, a-c, b-a, c-a connections """
        con = {}
        for line in input:
            a, bcd = line.split('-')
            # bcd = b,c,d
            for b in bcd.split(','):
                # a-b:
                aexists = con.get(a)
                if not aexists:
                    con[a] = [b]
                else:
                    con[a].append(b)
                # b-a
                bexists = con.get(b)
                if not bexists:
                    con[b] = [a]
                else:
                    con[b].append(a)
        return con
    
    def task_a(self, input):
        """ task A """
        conmap = self.parse_connections(input)
        #self.print_map(conmap)
        center = self.find_center(conmap)
        return center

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
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""
# test cases
testcase(Lights(),  inputa[1:].splitlines(),  '6')

# 1142
testcase(Lights(),  None,  '1142')
