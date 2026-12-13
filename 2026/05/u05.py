#!/usr/bin/env python3

__motd__ = '--- Day 5: Rhythmic Factory ---'

__url__ = 'http://adventofcode.com/2026/day/5'

import re, itertools

verbose = 0


class Microwave:

    def __init__(self):
        pass

    def press_09(self, number: int, display: int) -> int:
        """ action of numeric button pressed """
        return number if display == 0 else 10*display+number

    def press_mult(self, number: int, display: int) -> int:
        """ action of multiplication by numeric button pressed """
        return display * number

    def press_div(self, number: int, display: int) -> int:
        """ action of division by numeric button pressed """
        return int(display / number)

    def press_replace(self, number: int, repl: int, display: int) -> int:
        """ action of replace number by repl button pressed """
        return int( str(display).replace(str(number), str(repl)) )

    def press_octal(self, display: int) -> int:
        """ action of octal conversion button pressed """
        return int(oct(display)[2:])

    def press_backspace(self, display: int) -> int:
        """ action of backspace button pressed """
        return 0 if display < 10 else int(str(display)[:-1])

    def press_button(self, button: str, display: int) -> int:
        """ press button [btn] """
        press = {
            r'\[(?P<number>\d)\]': self.press_09,
            r'\[(?P<oper>\*)(?P<number>\d)\]': self.press_mult,
            r'\[(?P<oper>\/)(?P<number>\d)\]': self.press_div,
            r'\[(?P<number>\d)(?P<oper>->)(?P<repl>\d)\]': self.press_replace,
            r'\[oct\]': self.press_octal,
            r'\[bksp\]': self.press_backspace,
        }
        #
        for regex, fnc in press.items():
            m = re.fullmatch(regex, button, flags=re.ASCII)
            if m:
                pars = { 'display': display }
                if len(m.groups()) >= 1:
                    number = m.group('number')
                    pars['number'] = int(number)
                if len(m.groups()) >= 2:
                    oper  = m.group('oper')
                if len(m.groups()) == 3:
                    repl  = m.group('repl')
                    pars['repl'] = int(repl)
                display = fnc(**pars)
                break
        else:
            print(f"ERR - invalid button {button} pressed, display {display}")
        return display

    def press_buttons(self, buttons: list) -> int:
        """ returns display after sequence of buttons are pressed """
        display = 0
        for button in buttons:
            display = self.press_button(button, display)
        return display

    def button_combinations(self, n:int, buttons: list) -> dict[int]:
        """ iterate all n-button combinations """
        # special case
        #if n == 0: return { "": 0 }
        r = {}
        for sequence in itertools.combinations_with_replacement(buttons, n):
            for permut in itertools.permutations(sequence):
                display = self.press_buttons(permut)
                r[permut] = display
        return r
    
    def parse_buttons(self, input: str) -> list[str]:
        """ parse string of buttons "[b] [c]" to list of buttons ["[b]","[c]"] """
        return input.split()
    
    def task_a(self, input):
        """ task A """
        buttons = self.parse_buttons(input)
        uniqnum = []
        for n in range(4):
            btn_combinations = self.button_combinations(n, buttons)
            for num in btn_combinations.values():
                if num in uniqnum or num == 0: continue
                uniqnum.append(num)
                if verbose: print(f"n {n} uniq.num {uniqnum}")
        return sum(uniqnum)

    def task_b(self, input):
        """ task B """
        return


def testcase(sut, input, result, task_b=False):
    """ testcase verifies if input returns result """
    # read default input file
    if input is None:
        data = __file__.replace('.py', '.input')
        with open(data) as f:
            input = [ line.strip() for line in f ][0]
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

inputa = "[9] [*9] [/2] [1->9] [oct] [bksp]"
# test cases
testcase(Microwave(),  inputa,  4268)

# 21505
testcase(Microwave(),  None,  21505)
