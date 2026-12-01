"""Python 3 solutions for problems marked "Solution included" in the README.

Standard library only. Each function names the LeetCode problem it solves.
"""
from __future__ import annotations

from bisect import bisect_left
from collections import defaultdict, deque


# 128. Longest Consecutive Sequence
def longest_consecutive(nums):
    values, best = set(nums), 0
    for x in values:
        if x - 1 not in values:
            y = x
            while y + 1 in values:
                y += 1
            best = max(best, y - x + 1)
    return best


# 394. Decode String
def decode_string(s):
    stack, cur, num = [], "", 0
    for ch in s:
        if ch.isdigit():
            num = num * 10 + int(ch)
        elif ch == "[":
            stack.append((cur, num))
            cur, num = "", 0
        elif ch == "]":
            prev, k = stack.pop()
            cur = prev + cur * k
        else:
            cur += ch
    return cur


# 875. Koko Eating Bananas (binary search on the answer)
def min_eating_speed(piles, h):
    lo, hi = 1, max(piles)
    while lo < hi:
        mid = (lo + hi) // 2
        if sum((p + mid - 1) // mid for p in piles) <= h:
            hi = mid
        else:
            lo = mid + 1
    return lo


# 752. Open the Lock
def open_lock(deadends, target):
    dead = set(deadends)
    if "0000" in dead:
        return -1
    queue, seen = deque([("0000", 0)]), {"0000"}
    while queue:
        code, steps = queue.popleft()
        if code == target:
            return steps
        for i in range(4):
            d = int(code[i])
            for nd in ((d + 1) % 10, (d - 1) % 10):
                nxt = code[:i] + str(nd) + code[i + 1:]
                if nxt not in seen and nxt not in dead:
                    seen.add(nxt)
                    queue.append((nxt, steps + 1))
    return -1


# 399. Evaluate Division
def calc_equation(equations, values, queries):
    graph = defaultdict(dict)
    for (a, b), v in zip(equations, values):
        graph[a][b] = v
        graph[b][a] = 1 / v

    def solve(src, dst):
        if src not in graph or dst not in graph:
            return -1.0
        queue, seen = deque([(src, 1.0)]), {src}
        while queue:
            node, acc = queue.popleft()
            if node == dst:
                return acc
            for nxt, w in graph[node].items():
                if nxt not in seen:
                    seen.add(nxt)
                    queue.append((nxt, acc * w))
        return -1.0

    return [solve(a, b) for a, b in queries]


# 721. Accounts Merge (union-find)
def accounts_merge(accounts):
    parent, owner = {}, {}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for name, *emails in accounts:
        for e in emails:
            parent.setdefault(e, e)
            owner[e] = name
        for e in emails[1:]:
            parent[find(e)] = find(emails[0])
    groups = defaultdict(list)
    for e in parent:
        groups[find(e)].append(e)
    return [[owner[root]] + sorted(es) for root, es in groups.items()]


# 208. Implement Trie (Prefix Tree)
class Trie:
    END = "$"

    def __init__(self):
        self.root = {}

    def insert(self, word):
        node = self.root
        for ch in word:
            node = node.setdefault(ch, {})
        node[self.END] = True

    def _walk(self, prefix):
        node = self.root
        for ch in prefix:
            if ch not in node:
                return None
            node = node[ch]
        return node

    def search(self, word):
        node = self._walk(word)
        return bool(node) and self.END in node

    def startsWith(self, prefix):
        return self._walk(prefix) is not None


# 729. My Calendar I
class MyCalendar:
    def __init__(self):
        self.starts, self.ends = [], []

    def book(self, start, end):
        i = bisect_left(self.starts, start)
        if i > 0 and self.ends[i - 1] > start:
            return False
        if i < len(self.starts) and self.starts[i] < end:
            return False
        self.starts.insert(i, start)
        self.ends.insert(i, end)
        return True


# 72. Edit Distance
def min_distance(a, b):
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i] + [0] * len(b)
        for j, cb in enumerate(b, 1):
            cur[j] = prev[j - 1] if ca == cb else 1 + min(prev[j], cur[j - 1], prev[j - 1])
        prev = cur
    return prev[-1]


# 1048. Longest String Chain
def longest_str_chain(words):
    best = {}
    for w in sorted(words, key=len):
        best[w] = 1 + max((best.get(w[:i] + w[i + 1:], 0) for i in range(len(w))), default=0)
    return max(best.values(), default=0)
