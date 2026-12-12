#!/usr/bin/env python3

__motd__ = '--- Day 4: Perilous Pier ---'

__url__ = 'http://adventofcode.com/2026/day/4'

from itertools import product, cycle, zip_longest

verbose = 0


class Barcode:

    def __init__(self, acolors: str = 'roygbv'):
        self.colors = acolors

    def color(self, acolor: chr):
        """ fixed color or all colors generator """
        if acolor == '?':
            for c in  self.colors:
                yield c
        else:
            yield acolor

    def code_variants(self, bars: str) -> str:
        """ generate all barcode variants by replacing colors for ? """
        # color generators init
        cgens = []
        for bar in list(bars):
            gen = self.color(bar)
            cgens.append(gen)
        # color generators next()
        for code in product(*cgens):
            yield code

    def try_instructions_for_code(self, code: str) :
        """ try instructions for code """
        for size in range(1, len(code)+1):
            instr = code[:size]
            yield instr

    def get_instruction(self, instr: str) -> chr:
        """ get instruction (roll over at the end) """
        while True:
            for i in instr:
                yield i

    def verify_instructions_for_code(self, instr: str, code: str) -> bool:
        """ verify that instructions can generate the code """
        # cmp = [ c == i for c,i in zip_longest(code, cycle(instr)) ]
        for c, i in zip(code, self.get_instruction(instr)):
            if c != i:
                return False
        return True

    def find_instructions_for_code(self, code: str) -> list[str]:
        """ find all instructions for code """
        found = []
        for instr in self.try_instructions_for_code(code):
            if self.verify_instructions_for_code(instr, code):
                found.append(''.join(instr))
        return found

    def find_instructions_for_variants(self, variant: str) -> dict:
        """ find all instructions for code variants """
        found = {}
        for code in self.code_variants(variant):
            f = self.find_instructions_for_code(code)
            if f:
                key = ''.join(code)
                found[key] = f
        return found

    def find_min_instrlen(self, solutions: dict) -> tuple:
        """ find minimal instr len(list) key->list """
        # for each solution -> min(mininstr)
        temp = {}
        for code, instrs in solutions.items():
            minins = sorted(instrs, key= lambda item: len(item))[0]
            temp[code] = minins
        #sorted( temp.items(), key= lambda item: len(item[1] )
        mintup = sorted( temp.items(), key= lambda item: len(item[1]) )[0]
        return mintup
    
    def task_a(self, input):
        """ task A """
        minstr = []
        for code in input:
            found = self.find_instructions_for_variants(code)
            solution, mininstrs = self.find_min_instrlen(found)
            minstr.append(len(mininstrs))
            if verbose: print(f"code:{code} solution:{solution} min.instructions:{mininstrs}")
        return sum(minstr)

    def task_b(self, input):
        """ task B """
        icnt = 0
        for bcode in input:
            pass
        return icnt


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
rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
"""
# test cases
testcase(Barcode(),  inputa[1:].splitlines(),  16)

# [9m 55s] 8101
testcase(Barcode(),  None,  8101)
