"""
Exp 13 (description) : Classic AI Blocks World
Represent the world with on / clear / on_table and check the validity
of stacking states.

Run :  python exp13_blocks_world.py
"""

TABLE = "table"


class BlocksWorld:
    def __init__(self, blocks, on):
        self.blocks = set(blocks)
        self.on = dict(on)            # block -> what it sits on (block or 'table')

    # ---------- predicates ----------
    def is_on(self, x, y):
        return self.on.get(x) == y

    def on_table(self, x):
        return self.on.get(x) == TABLE

    def clear(self, x):
        """A block is clear when no block is on top of it."""
        return x in self.blocks and x not in self.on.values()

    def stack_of(self, x):
        stack = [x]
        while self.on.get(stack[-1]) not in (None, TABLE):
            stack.append(self.on[stack[-1]])
            if len(stack) > len(self.blocks):      # cycle guard
                break
        stack.append(TABLE)
        return stack

    # ---------- validation ----------
    def is_valid(self):
        problems = []
        for b in self.blocks:
            if b not in self.on:
                problems.append(f"{b} is not placed anywhere (floating)")
                continue
            support = self.on[b]
            if support == b:
                problems.append(f"{b} is on itself")
            elif support != TABLE and support not in self.blocks:
                problems.append(f"{b} is on unknown object '{support}'")
        tops = {}
        for b, s in self.on.items():
            if s != TABLE:
                tops.setdefault(s, []).append(b)
        for s, items in tops.items():
            if len(items) > 1:
                problems.append(f"{', '.join(sorted(items))} are all on {s} (only one block can be on a block)")
        for b in self.blocks:                       # cycle check
            seen, cur = set(), b
            while cur in self.on and self.on[cur] != TABLE:
                if cur in seen:
                    problems.append(f"cycle detected involving {b}")
                    break
                seen.add(cur)
                cur = self.on[cur]
        return (len(problems) == 0, sorted(set(problems)))

    # ---------- moving ----------
    def can_move(self, x, to):
        if x not in self.blocks or not self.clear(x):
            return False
        return to == TABLE or (to in self.blocks and to != x and self.clear(to))

    def move(self, x, to):
        if not self.can_move(x, to):
            print(f"  move({x}, {to}) is NOT allowed")
            return False
        self.on[x] = to
        print(f"  moved {x} onto {to}")
        return True

    def show(self):
        for b in sorted(self.blocks):
            print(f"  on({b}, {self.on.get(b)})", end="")
        print()
        print("  clear blocks:", sorted(b for b in self.blocks if self.clear(b)))


def report(world, title):
    print(f"\n=== {title} ===")
    world.show()
    ok, problems = world.is_valid()
    print("  VALID state" if ok else "  INVALID state")
    for p in problems:
        print("   -", p)


if __name__ == "__main__":
    w = BlocksWorld("abcde", {"a": "b", "b": "c", "c": TABLE, "d": "e", "e": TABLE})
    report(w, "Initial state")
    print("  stack of a:", w.stack_of("a"))

    print("\nTrying moves:")
    w.move("b", "d")          # not allowed, b is covered by a
    w.move("a", TABLE)
    w.move("b", "d")
    report(w, "After moves")

    bad = BlocksWorld("abc", {"a": "c", "b": "c", "c": TABLE})
    report(bad, "Invalid example (two blocks on c)")

    cyc = BlocksWorld("abc", {"a": "b", "b": "a", "c": TABLE})
    report(cyc, "Invalid example (a on b, b on a)")
