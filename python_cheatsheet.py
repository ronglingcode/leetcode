"""
Python Interview Cheat Sheet
============================
Quick-reference syntax and patterns for coding interviews.
The whole file is runnable:  python python_cheatsheet.py
Comments of the form  `# -> value`  show what an expression evaluates to.

Sections
  1.  Numbers & basics
  2.  Strings
  3.  Lists
  4.  Tuples
  5.  Dicts (hash maps)
  6.  Sets
  7.  collections: defaultdict, Counter, deque
  8.  Heaps (heapq)
  9.  Binary search (bisect)
  10. Sorting
  11. Control flow & loops
  12. Functions, lambdas, closures, memoization
  13. Classes (ListNode, TreeNode, custom ordering)
  14. itertools & math helpers
  15. Common algorithm templates
  16. Gotchas
"""

import bisect
import heapq
import math
from collections import Counter, OrderedDict, defaultdict, deque
from functools import cache, cmp_to_key, lru_cache
from itertools import accumulate, combinations, groupby, permutations, product
from typing import List, Optional


# =============================================================================
# 1. NUMBERS & BASICS
# =============================================================================
7 // 2            # -> 3     integer (floor) division
-7 // 2           # -> -4    floors toward -infinity, NOT toward zero!
int(-7 / 2)       # -> -3    truncate toward zero (C/Java style)
7 % 3             # -> 1
-7 % 3            # -> 2     result has the sign of the divisor
2 ** 10           # -> 1024
pow(2, 10, 1000)  # -> 24    (2**10) % 1000, fast modular power
divmod(7, 2)      # -> (3, 1)
abs(-5)           # -> 5
float("inf")      # positive infinity  (also math.inf)
float("-inf")     # negative infinity
10 ** 9 + 7       # common modulus constant MOD
max(3, 7), min(3, 7)   # -> (7, 3)

x, y = 1, 2
x, y = y, x       # swap -> x=2, y=1
a = b = 0         # chained assignment

# Integers have unlimited precision -> no overflow worries.
# Truthiness: 0, "", [], {}, set(), None are all False.
None is None      # -> True  (use `is` to compare with None)

# Bit tricks
5 & 3             # -> 1   AND
5 | 3             # -> 7   OR
5 ^ 3             # -> 6   XOR
~5                # -> -6  NOT
1 << 3            # -> 8   left shift
16 >> 2           # -> 4   right shift
bin(5)            # -> '0b101'
(5).bit_count()   # -> 2   number of 1 bits (Python 3.10+; else bin(5).count("1"))
int("101", 2)     # -> 5   parse binary string


# =============================================================================
# 2. STRINGS  (immutable!)
# =============================================================================
s = "hello world"
len(s)            # -> 11
s[0], s[-1]       # -> ('h', 'd')
s[0:5]            # -> 'hello'      slice [start, end)
s[6:]             # -> 'world'
s[::-1]           # -> 'dlrow olleh' reverse

# How [] works (same syntax for lists):
#   s[i]          one character; index starts at 0, negatives count from the
#                 end, so s[-1] is the last char. Out of range -> IndexError.
#   s[a:b]        slice from a up to but NOT including b, i.e. [a, b).
#                 s[0:5] is indexes 0..4 -> 'hello'
#   omit a/b      s[:5] -> 'hello' (from start), s[6:] -> 'world' (to end)
#   negatives     s[-5:] -> 'world' (last 5 chars)
#   s[a:b:step]   step size: s[::2] -> 'hlowrd' (every 2nd char),
#                 s[::-1] -> 'dlrow olleh' (step -1 walks backward = reverse)
#   no errors     slices never raise: s[0:100] -> 'hello world'
#   lists too     nums[1:3], nums[::-1] work the same way

s.upper()         # -> 'HELLO WORLD'
s.lower()
s.split()         # -> ['hello', 'world']   split on whitespace
"a,b,c".split(",")          # -> ['a', 'b', 'c']
"-".join(["a", "b", "c"])   # -> 'a-b-c'
"  hi  ".strip()            # -> 'hi'   (also lstrip / rstrip)
s.replace("l", "L")         # -> 'heLLo worLd'
s.find("o")                 # -> 4   (-1 if not found)
s.index("o")                # -> 4   (raises ValueError if not found)
s.count("l")                # -> 3
s.startswith("he"), s.endswith("ld")   # -> (True, True)
"o" in s                    # -> True  substring check

# Character checks
"a".isalpha(), "1".isdigit(), "a1".isalnum(), " ".isspace()  # -> all True
"A".isupper(), "a".islower()                                  # -> (True, True)

# Character <-> integer code
ord("a")                    # -> 97
chr(97)                     # -> 'a'
ord("c") - ord("a")         # -> 2   index of a letter in alphabet (0-25)

# Iterate over characters
for ch in "abc":
    pass
for i, ch in enumerate("abc"):   # i = 0, 1, 2
    pass

# Build strings efficiently: append to a list then join (string += in a loop is O(n^2))
parts = []
for ch in "abc":
    parts.append(ch.upper())
result = "".join(parts)     # -> 'ABC'

# Mutate a string: convert to list first
chars = list("hello")       # -> ['h', 'e', 'l', 'l', 'o']
chars[0] = "j"
"".join(chars)              # -> 'jello'

# Formatting
name, score = "Ann", 3.14159
f"{name} scored {score:.2f}"   # -> 'Ann scored 3.14'
f"{42:05d}"                    # -> '00042'
str(123), int("123")           # -> ('123', 123)

# Sort characters in a string (anagram key)
"".join(sorted("eat"))         # -> 'aet'


# =============================================================================
# 3. LISTS  (dynamic arrays)
# =============================================================================
nums = [3, 1, 4, 1, 5]
empty = []
zeros = [0] * 5                     # -> [0, 0, 0, 0, 0]
grid = [[0] * 3 for _ in range(2)]  # 2 rows x 3 cols  -> [[0,0,0],[0,0,0]]
# WRONG: [[0] * 3] * 2  -> both rows are the SAME list object!

rows, cols = len(grid), len(grid[0])

# Add / remove
nums.append(9)          # add to end                         O(1)
nums.pop()              # remove & return last -> 9          O(1)
nums.insert(0, 7)       # insert at index                    O(n)
nums.pop(0)             # remove & return index 0 -> 7       O(n)
nums.extend([2, 6])     # append many -> [3, 1, 4, 1, 5, 2, 6]
nums.remove(1)          # remove first occurrence of value -> [3, 4, 1, 5, 2, 6]
del nums[0]             # delete by index -> [4, 1, 5, 2, 6]

# Access & slicing
nums = [10, 20, 30, 40, 50]
nums[0], nums[-1]       # -> (10, 50)
nums[1:3]               # -> [20, 30]
nums[:2]                # -> [10, 20]
nums[-2:]               # -> [40, 50]
nums[::2]               # -> [10, 30, 50]  every 2nd
nums[::-1]              # -> [50, 40, 30, 20, 10]  reversed copy
copy = nums[:]          # shallow copy (also nums.copy() or list(nums))

# Search
30 in nums              # -> True     O(n)
nums.index(30)          # -> 2
nums.count(10)          # -> 1

# Aggregates
len(nums), sum(nums), min(nums), max(nums)   # -> (5, 150, 10, 50)
max(nums, default=0)                         # safe on empty list
max(["aa", "b", "ccc"], key=len)             # -> 'ccc'

# --- ITERATING A LIST ---
for x in nums:                         # values
    pass
for i in range(len(nums)):             # indices
    pass
for i, x in enumerate(nums):           # index + value
    pass
for i, x in enumerate(nums, start=1):  # index starting at 1
    pass
for x in reversed(nums):               # backwards (no copy)
    pass
for i in range(len(nums) - 1, -1, -1): # indices backwards: 4, 3, 2, 1, 0
    pass
for a, b in zip([1, 2, 3], "abc"):     # parallel iteration -> (1,'a'), (2,'b'), (3,'c')
    pass
for i in range(len(nums) - 1):         # adjacent pairs nums[i], nums[i+1]
    pass

# Iterating a 2D grid
for r in range(rows):
    for c in range(cols):
        val = grid[r][c]
for row in grid:
    for val in row:
        pass

# List comprehensions
squares = [x * x for x in range(5)]          # -> [0, 1, 4, 9, 16]
evens = [x for x in range(10) if x % 2 == 0] # -> [0, 2, 4, 6, 8]
flat = [v for row in [[1, 2], [3]] for v in row]   # -> [1, 2, 3]
labels = ["even" if x % 2 == 0 else "odd" for x in range(3)]

# any / all
any(x > 40 for x in nums)   # -> True
all(x > 0 for x in nums)    # -> True

# Unpacking
first, *rest = [1, 2, 3]    # first=1, rest=[2, 3]
a, b = [1, 2]

# Transpose a matrix
matrix = [[1, 2, 3], [4, 5, 6]]
[list(col) for col in zip(*matrix)]   # -> [[1, 4], [2, 5], [3, 6]]

# Stack: a list is a perfect stack
stack = []
stack.append(1)      # push
stack.append(2)
top = stack[-1]      # peek -> 2
stack.pop()          # pop -> 2
if stack:            # check non-empty
    pass


# =============================================================================
# 4. TUPLES  (immutable, hashable -> can be dict keys / set members)
# =============================================================================
point = (3, 4)
x, y = point
single = (5,)                 # trailing comma for a 1-element tuple
visited = {(0, 0), (0, 1)}    # tuples as set members (e.g. grid coordinates)
memo = {(1, 2): 10}           # tuples as dict keys (e.g. multi-arg memoization)
(1, 2) < (1, 3)               # -> True  tuples compare element by element


# =============================================================================
# 5. DICTS  (hash maps)  - keep insertion order (Python 3.7+)
# =============================================================================
d = {"a": 1, "b": 2}
d = dict(a=1, b=2)
d = dict(zip(["a", "b"], [1, 2]))
d = {}

d["x"] = 10                  # insert / update
d["x"]                       # -> 10 ; KeyError if missing!
d.get("y")                   # -> None (no error)
d.get("y", 0)                # -> 0   default value
"x" in d                     # -> True  (checks KEYS)  O(1)
len(d)                       # -> 1
d.pop("x")                   # remove & return -> 10
d.pop("missing", None)       # safe remove
d["k"] = 1
del d["k"]                   # remove (KeyError if missing)

# Counting pattern
counts = {}
for ch in "banana":
    counts[ch] = counts.get(ch, 0) + 1     # -> {'b': 1, 'a': 3, 'n': 2}

# Grouping pattern
groups = {}
for word in ["eat", "tea", "tan"]:
    groups.setdefault("".join(sorted(word)), []).append(word)
# -> {'aet': ['eat', 'tea'], 'ant': ['tan']}

# --- ITERATING A DICT ---
for key in counts:                  # keys
    pass
for value in counts.values():       # values
    pass
for key, value in counts.items():   # key + value  (most common!)
    pass
for key in list(counts):            # iterate over a copy if you modify the dict in the loop
    if counts[key] == 1:
        del counts[key]

# Dict comprehension
sq = {x: x * x for x in range(4)}                  # -> {0: 0, 1: 1, 2: 4, 3: 9}
index_of = {v: i for i, v in enumerate("abc")}     # -> {'a': 0, 'b': 1, 'c': 2}
inverted = {v: k for k, v in index_of.items()}

# Sorting a dict
counts = {"b": 1, "a": 3, "n": 2}
sorted(counts)                                     # -> ['a', 'b', 'n']  sorted keys
sorted(counts.items(), key=lambda kv: kv[1], reverse=True)
# -> [('a', 3), ('n', 2), ('b', 1)]   by value, descending
max(counts, key=counts.get)                        # -> 'a'  key with largest value

# Merge dicts
merged = {**{"a": 1}, **{"b": 2}}                  # -> {'a': 1, 'b': 2}
merged = {"a": 1} | {"b": 2}                       # Python 3.9+

# OrderedDict: useful for LRU cache
od = OrderedDict()
od["a"] = 1
od["b"] = 2
od.move_to_end("a")          # mark "a" as most recently used -> order b, a
od.popitem(last=False)       # pop least recently used -> ('b', 2)


# =============================================================================
# 6. SETS  (hash sets)
# =============================================================================
seen = set()                 # NOTE: {} is an empty DICT, not a set
seen = {1, 2, 3}
seen.add(4)
seen.remove(4)               # KeyError if missing
seen.discard(99)             # no error if missing
2 in seen                    # -> True   O(1)
len(seen)                    # -> 3
for x in seen:               # iterate (no guaranteed order)
    pass

a, b = {1, 2, 3}, {2, 3, 4}
a | b                        # -> {1, 2, 3, 4}  union
a & b                        # -> {2, 3}        intersection
a - b                        # -> {1}           difference
a ^ b                        # -> {1, 4}        symmetric difference
{1, 2} <= a                  # -> True          subset
len(set([1, 1, 2]))          # -> 2  count distinct / de-duplicate
frozenset([1, 2])            # immutable, hashable set (can be a dict key)


# =============================================================================
# 7. COLLECTIONS: defaultdict, Counter, deque
# =============================================================================
# defaultdict: missing keys get a default value automatically
graph = defaultdict(list)
graph[1].append(2)           # no need to check if key 1 exists
graph[1].append(3)           # -> {1: [2, 3]}
freq = defaultdict(int)
for ch in "aab":
    freq[ch] += 1            # -> {'a': 2, 'b': 1}
# Careful: just READING graph[99] inserts key 99. Use `99 in graph` to check.

# Counter: counting made easy
c = Counter("banana")        # -> Counter({'a': 3, 'n': 2, 'b': 1})
c["a"]                       # -> 3
c["z"]                       # -> 0  (missing keys return 0, no error)
c.most_common(2)             # -> [('a', 3), ('n', 2)]
Counter("abc") == Counter("cba")   # -> True  (anagram check)
c.update("aa")               # add counts -> a: 5
c.total()                    # sum of all counts (Python 3.10+)

# deque: O(1) append/pop at BOTH ends -> use for queues & BFS
q = deque([1, 2, 3])
q.append(4)                  # add right
q.appendleft(0)              # add left
q.pop()                      # remove right -> 4
q.popleft()                  # remove left  -> 0   (list.pop(0) is O(n), avoid!)
q[0], q[-1]                  # peek -> (1, 3)
window = deque(maxlen=3)     # auto-drops oldest when full


# =============================================================================
# 8. HEAPS (heapq) - MIN-heap on a plain list
# =============================================================================
h = []
heapq.heappush(h, 5)
heapq.heappush(h, 1)
heapq.heappush(h, 3)
h[0]                          # -> 1   peek smallest  O(1)
heapq.heappop(h)              # -> 1   pop smallest   O(log n)
heapq.heappushpop(h, 2)       # push then pop (efficient) -> 2

arr = [5, 1, 8, 3]
heapq.heapify(arr)            # in-place, O(n)

# MAX-heap: push negated values
max_h = []
for x in [5, 1, 8]:
    heapq.heappush(max_h, -x)
-max_h[0]                     # -> 8   largest

# Tuples: ordered by first element, then second, ...
tasks = []
heapq.heappush(tasks, (2, "write"))
heapq.heappush(tasks, (1, "read"))
priority, task = heapq.heappop(tasks)   # -> (1, 'read')
# Tip: add a tie-breaker (priority, counter, obj) if obj isn't comparable.

heapq.nlargest(2, [5, 1, 8, 3])          # -> [8, 5]
heapq.nsmallest(2, [5, 1, 8, 3])         # -> [1, 3]

# Keep the k largest elements: min-heap of size k
def kth_largest(nums, k):
    heap = []
    for x in nums:
        heapq.heappush(heap, x)
        if len(heap) > k:
            heapq.heappop(heap)
    return heap[0]

kth_largest([3, 2, 1, 5, 6, 4], 2)       # -> 5


# =============================================================================
# 9. BINARY SEARCH (bisect) - on a SORTED list
# =============================================================================
arr = [1, 2, 4, 4, 4, 7]
bisect.bisect_left(arr, 4)    # -> 2  first index where arr[i] >= 4
bisect.bisect_right(arr, 4)   # -> 5  first index where arr[i] > 4
bisect.bisect_left(arr, 5)    # -> 5  insertion point if missing
bisect.insort(arr, 3)         # insert keeping sorted -> [1, 2, 3, 4, 4, 4, 7]
# count of 4s = bisect_right - bisect_left


# =============================================================================
# 10. SORTING
# =============================================================================
nums = [3, 1, 2]
nums.sort()                           # in place -> [1, 2, 3]; returns None!
nums.sort(reverse=True)               # -> [3, 2, 1]
new = sorted(nums)                    # returns a new list; works on any iterable

words = ["banana", "kiwi", "apple"]
sorted(words, key=len)                # -> ['kiwi', 'apple', 'banana']  (stable)
sorted(words, key=lambda w: (len(w), w))   # by length, then alphabetically
intervals = [[5, 6], [1, 3], [2, 4]]
intervals.sort(key=lambda iv: iv[0])  # -> [[1, 3], [2, 4], [5, 6]]
people = [("bob", 25), ("amy", 30)]
sorted(people, key=lambda p: -p[1])   # by age descending -> amy first

# Custom comparator (e.g. "Largest Number" problem)
def compare(a, b):
    return -1 if a + b > b + a else 1   # negative: a goes first
"".join(sorted(["3", "30", "34"], key=cmp_to_key(compare)))   # -> '34330'


# =============================================================================
# 11. CONTROL FLOW & LOOPS
# =============================================================================
n = 5
if n > 0:
    pass
elif n == 0:
    pass
else:
    pass

label = "pos" if n > 0 else "non-pos"   # ternary
0 < n < 10                              # -> True  chained comparison

for i in range(5):        # 0..4
    pass
for i in range(2, 5):     # 2, 3, 4
    pass
for i in range(0, 10, 3): # 0, 3, 6, 9
    pass
for i in range(5, 0, -1): # 5, 4, 3, 2, 1
    pass

i = 0
while i < 3:
    i += 1                # no i++ in Python
    if i == 2:
        continue          # skip to next iteration
    if i == 10:
        break             # exit loop

# for-else: `else` runs only if the loop did NOT `break`
for x in [1, 3, 5]:
    if x % 2 == 0:
        break
else:
    pass                  # runs here: no even number found

# Logical operators are words
True and False, True or False, not True   # -> (False, True, False)


# =============================================================================
# 12. FUNCTIONS, LAMBDAS, CLOSURES, MEMOIZATION
# =============================================================================
def add(a, b=0):          # default argument
    return a + b

def stats(nums):
    return min(nums), max(nums)   # return multiple values as a tuple

lo, hi = stats([3, 1, 2])         # lo=1, hi=3

square = lambda x: x * x          # anonymous function
square(4)                         # -> 16

# Nested helper + `nonlocal` to modify an outer variable (common in DFS)
def count_nodes(n):
    count = 0
    def dfs(i):
        nonlocal count            # needed to ASSIGN to outer variable
        if i >= n:
            return
        count += 1
        dfs(i + 1)
    dfs(0)
    return count

count_nodes(3)                    # -> 3
# Note: mutating an outer list/dict (res.append(x)) does NOT need nonlocal.

# Memoization (top-down DP)
@cache                            # Python 3.9+; or @lru_cache(maxsize=None)
def fib(n):
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)

fib(50)                           # -> 12586269025
# Arguments must be hashable (use tuples, not lists).

# Deep recursion: Python's default limit is ~1000
import sys
sys.setrecursionlimit(10 ** 6)


# =============================================================================
# 13. CLASSES (LeetCode data structures)
# =============================================================================
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# Build a linked list 1 -> 2 -> 3 and walk it
head = ListNode(1, ListNode(2, ListNode(3)))
node = head
values = []
while node:
    values.append(node.val)
    node = node.next              # values -> [1, 2, 3]

# Build a tree:   2
#                / \
#               1   3
root = TreeNode(2, TreeNode(1), TreeNode(3))

# Custom ordering (so objects can go into a heap / be sorted)
class Item:
    def __init__(self, cost, name):
        self.cost = cost
        self.name = name
    def __lt__(self, other):
        return self.cost < other.cost
    def __repr__(self):
        return f"Item({self.cost}, {self.name!r})"

h = [Item(3, "c"), Item(1, "a")]
heapq.heapify(h)
h[0].name                         # -> 'a'

# A typical LeetCode solution shape
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}                          # value -> index
        for i, x in enumerate(nums):
            if target - x in seen:
                return [seen[target - x], i]
            seen[x] = i
        return []

Solution().twoSum([2, 7, 11, 15], 9)       # -> [0, 1]


# =============================================================================
# 14. ITERTOOLS & MATH HELPERS
# =============================================================================
list(permutations([1, 2, 3], 2))   # -> [(1,2),(1,3),(2,1),(2,3),(3,1),(3,2)]
list(combinations([1, 2, 3], 2))   # -> [(1, 2), (1, 3), (2, 3)]
list(product([0, 1], repeat=2))    # -> [(0,0),(0,1),(1,0),(1,1)]
list(accumulate([1, 2, 3, 4]))     # -> [1, 3, 6, 10]   running (prefix) sums
list(accumulate([3, 1, 4], max))   # -> [3, 3, 4]       running max
[(k, len(list(g))) for k, g in groupby("aaabcc")]   # -> [('a',3),('b',1),('c',2)]

math.gcd(12, 18)                   # -> 6
math.lcm(4, 6)                     # -> 12   (Python 3.9+)
math.sqrt(16)                      # -> 4.0
math.isqrt(17)                     # -> 4    integer square root
math.ceil(7 / 2), math.floor(7 / 2)   # -> (4, 3)
(7 + 2 - 1) // 2                   # -> 4    integer ceil division without floats
math.comb(5, 2)                    # -> 10   n choose k
math.factorial(5)                  # -> 120
math.inf                           # same as float("inf")
round(2.675, 2)                    # careful: floating point -> 2.67


# =============================================================================
# 15. COMMON ALGORITHM TEMPLATES
# =============================================================================

# ---- Two pointers (sorted array, pair sum) -----------------------------------
def two_sum_sorted(nums, target):
    l, r = 0, len(nums) - 1
    while l < r:
        s = nums[l] + nums[r]
        if s == target:
            return [l, r]
        if s < target:
            l += 1
        else:
            r -= 1
    return []

two_sum_sorted([1, 2, 4, 7, 11], 9)        # -> [1, 3]


# ---- Sliding window (longest substring without repeating chars) -------------
def longest_unique_substring(s):
    last_seen = {}
    left = best = 0
    for right, ch in enumerate(s):
        if ch in last_seen and last_seen[ch] >= left:
            left = last_seen[ch] + 1       # shrink window past the duplicate
        last_seen[ch] = right
        best = max(best, right - left + 1)
    return best

longest_unique_substring("abcabcbb")       # -> 3


# ---- Prefix sums ----------------------------------------------------------
def range_sum_builder(nums):
    prefix = [0] * (len(nums) + 1)
    for i, x in enumerate(nums):
        prefix[i + 1] = prefix[i] + x
    return lambda i, j: prefix[j + 1] - prefix[i]   # sum of nums[i..j]

range_sum = range_sum_builder([1, 2, 3, 4])
range_sum(1, 2)                            # -> 5


# ---- Binary search (classic, on a sorted array) -----------------------------
def binary_search(nums, target):
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1

binary_search([1, 3, 5, 7], 5)             # -> 2

# Binary search on the answer: smallest x in [lo, hi] where ok(x) is True
def first_true(lo, hi, ok):
    while lo < hi:
        mid = (lo + hi) // 2
        if ok(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo

first_true(0, 100, lambda x: x * x >= 50)  # -> 8


# ---- Monotonic stack (next greater element / daily temperatures) ------------
def daily_temperatures(temps):
    res = [0] * len(temps)
    stack = []                             # indices, temps decreasing
    for i, t in enumerate(temps):
        while stack and temps[stack[-1]] < t:
            j = stack.pop()
            res[j] = i - j
        stack.append(i)
    return res

daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73])   # -> [1,1,4,2,1,1,0,0]


# ---- Linked list: reverse, dummy node, fast/slow pointers -------------------
def reverse_list(head):
    prev = None
    while head:
        head.next, prev, head = prev, head, head.next
    return prev

def merge_two_lists(a, b):
    dummy = tail = ListNode()              # dummy node avoids head edge cases
    while a and b:
        if a.val <= b.val:
            tail.next, a = a, a.next
        else:
            tail.next, b = b, b.next
        tail = tail.next
    tail.next = a or b
    return dummy.next

def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow, fast = slow.next, fast.next.next
        if slow is fast:
            return True
    return False


# ---- Trees: DFS (recursive), BFS (level order) ------------------------------
def max_depth(root):
    if not root:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))

def inorder(root):                         # left, node, right (sorted for a BST)
    res = []
    def dfs(node):
        if not node:
            return
        dfs(node.left)
        res.append(node.val)
        dfs(node.right)
    dfs(root)
    return res

def inorder_iterative(root):
    res, stack, node = [], [], root
    while node or stack:
        while node:
            stack.append(node)
            node = node.left
        node = stack.pop()
        res.append(node.val)
        node = node.right
    return res

def level_order(root):
    if not root:
        return []
    res, q = [], deque([root])
    while q:
        level = []
        for _ in range(len(q)):            # process exactly one level
            node = q.popleft()
            level.append(node.val)
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
        res.append(level)
    return res

max_depth(root), inorder(root), level_order(root)   # -> (2, [1, 2, 3], [[2], [1, 3]])


# ---- Grid DFS / BFS (number of islands, rotting oranges) -------------------
DIRS = [(1, 0), (-1, 0), (0, 1), (0, -1)]

def num_islands(grid):
    rows, cols = len(grid), len(grid[0])
    seen = set()

    def dfs(r, c):
        if (r < 0 or r >= rows or c < 0 or c >= cols
                or grid[r][c] != "1" or (r, c) in seen):
            return
        seen.add((r, c))
        for dr, dc in DIRS:
            dfs(r + dr, c + dc)

    count = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1" and (r, c) not in seen:
                dfs(r, c)
                count += 1
    return count

num_islands([["1", "1", "0"], ["0", "0", "0"], ["0", "1", "1"]])   # -> 2

def bfs_shortest_path(grid, start, goal):   # 0 = open, 1 = wall
    rows, cols = len(grid), len(grid[0])
    q = deque([(start[0], start[1], 0)])     # (row, col, distance)
    seen = {start}
    while q:
        r, c, dist = q.popleft()
        if (r, c) == goal:
            return dist
        for dr, dc in DIRS:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 0 and (nr, nc) not in seen:
                seen.add((nr, nc))           # mark when ENQUEUED, not when popped
                q.append((nr, nc, dist + 1))
    return -1

bfs_shortest_path([[0, 0, 0], [1, 1, 0], [0, 0, 0]], (0, 0), (2, 0))   # -> 6


# ---- Graphs: adjacency list, topological sort (course schedule) ------------
def can_finish(num_courses, prerequisites):
    graph = defaultdict(list)
    indegree = [0] * num_courses
    for course, pre in prerequisites:
        graph[pre].append(course)
        indegree[course] += 1
    q = deque(i for i in range(num_courses) if indegree[i] == 0)
    taken = 0
    while q:
        node = q.popleft()
        taken += 1
        for nxt in graph[node]:
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                q.append(nxt)
    return taken == num_courses             # False means there's a cycle

can_finish(2, [[1, 0]])                     # -> True
can_finish(2, [[1, 0], [0, 1]])             # -> False


# ---- Dijkstra (weighted shortest path) --------------------------------------
def dijkstra(n, edges, src):                # edges: (u, v, weight)
    graph = defaultdict(list)
    for u, v, w in edges:
        graph[u].append((v, w))
    dist = [math.inf] * n
    dist[src] = 0
    heap = [(0, src)]
    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:
            continue                        # stale entry
        for v, w in graph[u]:
            if d + w < dist[v]:
                dist[v] = d + w
                heapq.heappush(heap, (dist[v], v))
    return dist

dijkstra(3, [(0, 1, 4), (0, 2, 1), (2, 1, 2)], 0)   # -> [0, 3, 1]


# ---- Union-Find (disjoint set) -------------------------------------------
class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]   # path compression
            x = self.parent[x]
        return x

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False                    # already connected
        if self.rank[ra] < self.rank[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1
        return True


# ---- Backtracking (subsets, permutations) ---------------------------------
def subsets(nums):
    res, path = [], []
    def backtrack(start):
        res.append(path[:])                 # append a COPY
        for i in range(start, len(nums)):
            path.append(nums[i])            # choose
            backtrack(i + 1)                # explore
            path.pop()                      # un-choose
    backtrack(0)
    return res

subsets([1, 2])                             # -> [[], [1], [1, 2], [2]]

def permute(nums):
    res = []
    def backtrack(path, remaining):
        if not remaining:
            res.append(path)
            return
        for i in range(len(remaining)):
            backtrack(path + [remaining[i]], remaining[:i] + remaining[i + 1:])
    backtrack([], nums)
    return res

permute([1, 2, 3])                          # -> 6 permutations


# ---- Dynamic programming ---------------------------------------------------
def climb_stairs(n):                        # 1D DP with O(1) space
    a, b = 1, 1
    for _ in range(n):
        a, b = b, a + b
    return a

climb_stairs(5)                             # -> 8

def coin_change(coins, amount):             # 1D DP table
    dp = [math.inf] * (amount + 1)
    dp[0] = 0
    for a in range(1, amount + 1):
        for coin in coins:
            if coin <= a:
                dp[a] = min(dp[a], dp[a - coin] + 1)
    return dp[amount] if dp[amount] != math.inf else -1

coin_change([1, 2, 5], 11)                  # -> 3

def longest_common_subsequence(a, b):       # 2D DP table
    dp = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            if a[i - 1] == b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    return dp[-1][-1]

longest_common_subsequence("abcde", "ace")  # -> 3

def rob(nums):                              # top-down DP with memoization
    @cache
    def best(i):
        if i >= len(nums):
            return 0
        return max(best(i + 1), nums[i] + best(i + 2))
    return best(0)

rob([2, 7, 9, 3, 1])                        # -> 12


# ---- Intervals (merge) ----------------------------------------------------
def merge_intervals(intervals):
    intervals.sort(key=lambda iv: iv[0])
    merged = []
    for start, end in intervals:
        if merged and start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged

merge_intervals([[1, 3], [2, 6], [8, 10]])  # -> [[1, 6], [8, 10]]


# =============================================================================
# 16. GOTCHAS
# =============================================================================
# 1) 2D list creation: use a comprehension.
bad = [[0] * 2] * 2
bad[0][0] = 1                  # -> [[1, 0], [1, 0]]  both rows changed!
good = [[0] * 2 for _ in range(2)]

# 2) Mutable default arguments are shared between calls.
def append_bad(x, acc=[]):     # DON'T
    acc.append(x)
    return acc
def append_good(x, acc=None):  # DO
    if acc is None:
        acc = []
    acc.append(x)
    return acc

# 3) Copies: slicing / .copy() are SHALLOW.
import copy as copy_module
nested = [[1], [2]]
shallow = nested[:]            # inner lists are shared
deep = copy_module.deepcopy(nested)

# 4) Saving the current path in backtracking: res.append(path[:]) not res.append(path).

# 5) list.sort() returns None -> don't write nums = nums.sort().

# 6) -7 // 2 == -4 (floor). Use int(a / b) to truncate toward zero.

# 7) == compares values, `is` compares identity. Use `is` only for None (and node identity).

# 8) Strings are immutable: s[0] = "x" raises TypeError. Convert to a list.

# 9) Don't modify a list/dict/set while iterating over it; iterate over a copy.

# 10) Recursion depth ~1000 by default; use sys.setrecursionlimit or go iterative.


if __name__ == "__main__":
    print("Cheat sheet ran without errors.")
