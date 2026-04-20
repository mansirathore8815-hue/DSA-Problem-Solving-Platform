"""
╔══════════════════════════════════════════════════════════════╗
║          DSA Problem-Solving Platform (LeetCode Clone)       ║
║                  Built with Python — Console App             ║
╚══════════════════════════════════════════════════════════════╝
"""

import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding='utf-8')

# ─────────────────────────────────────────────────────────────
#  DATA STRUCTURE: Linked List (used in Linked List category)
# ─────────────────────────────────────────────────────────────

class Node:
    """Single node in a singly linked list."""
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    """Singly linked list with basic operations."""

    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = new_node

    def to_list(self):
        result = []
        curr = self.head
        while curr:
            result.append(curr.data)
            curr = curr.next
        return result

    def __repr__(self):
        nodes = self.to_list()
        return " -> ".join(str(n) for n in nodes) + " -> NULL"


# ─────────────────────────────────────────────────────────────
#  DATA STRUCTURE: Stack (used in Stack category)
# ─────────────────────────────────────────────────────────────

class Stack:
    """Stack implemented using a Python list."""

    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)

    def pop(self):
        if self.is_empty():
            raise IndexError("Stack underflow — nothing to pop.")
        return self._items.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("Stack is empty.")
        return self._items[-1]

    def is_empty(self):
        return len(self._items) == 0

    def size(self):
        return len(self._items)


# ═══════════════════════════════════════════════════════════════
#  CATEGORY 1 — ARRAYS
# ═══════════════════════════════════════════════════════════════

def two_sum(nums: list[int], target: int) -> list[int]:
    """
    Problem: Two Sum
    Given an array of integers and a target, return indices of
    the two numbers that add up to target.
    Approach: Hash map (O(n) time, O(n) space)
    """
    seen = {}  # value → index
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
    return []  # no solution found


def reverse_array(arr: list) -> list:
    """
    Problem: Reverse Array
    Return a new list with elements in reverse order.
    Approach: Two-pointer in-place swap (O(n) time, O(1) space)
    """
    arr = arr[:]              # work on a copy
    left, right = 0, len(arr) - 1
    while left < right:
        arr[left], arr[right] = arr[right], arr[left]
        left += 1
        right -= 1
    return arr


def find_max_subarray(nums: list[int]) -> tuple[int, list[int]]:
    """
    Problem: Maximum Subarray (Kadane's Algorithm)
    Find the contiguous subarray with the largest sum.
    Returns (max_sum, subarray).
    Approach: Kadane's dynamic programming (O(n) time, O(1) space)
    """
    max_sum = current_sum = nums[0]
    start = end = temp_start = 0

    for i in range(1, len(nums)):
        if nums[i] > current_sum + nums[i]:
            current_sum = nums[i]
            temp_start = i
        else:
            current_sum += nums[i]

        if current_sum > max_sum:
            max_sum = current_sum
            start = temp_start
            end = i

    return max_sum, nums[start:end + 1]


def binary_search(arr: list[int], target: int) -> int:
    """
    Problem: Binary Search
    Search a sorted array for target; return index or -1.
    Approach: Classic binary search (O(log n) time)
    """
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


# ═══════════════════════════════════════════════════════════════
#  CATEGORY 2 — STRINGS
# ═══════════════════════════════════════════════════════════════

def is_palindrome(s: str) -> bool:
    """
    Problem: Palindrome Check
    Ignores spaces and case; checks if string reads same both ways.
    Approach: Two-pointer (O(n) time, O(1) space)
    """
    cleaned = ''.join(ch.lower() for ch in s if ch.isalnum())
    left, right = 0, len(cleaned) - 1
    while left < right:
        if cleaned[left] != cleaned[right]:
            return False
        left += 1
        right -= 1
    return True


def is_anagram(s: str, t: str) -> bool:
    """
    Problem: Valid Anagram
    Return True if t is an anagram of s (same chars, different order).
    Approach: Frequency hash map (O(n) time, O(1) space — 26 chars)
    """
    if len(s) != len(t):
        return False
    freq = {}
    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1
    for ch in t:
        if ch not in freq or freq[ch] == 0:
            return False
        freq[ch] -= 1
    return True


def longest_common_prefix(strs: list[str]) -> str:
    """
    Problem: Longest Common Prefix
    Find the longest common prefix among an array of strings.
    Approach: Horizontal scanning (O(S) where S = total chars)
    """
    if not strs:
        return ""
    prefix = strs[0]
    for s in strs[1:]:
        while not s.startswith(prefix):
            prefix = prefix[:-1]
            if not prefix:
                return ""
    return prefix


def count_vowels_consonants(s: str) -> dict:
    """
    Problem: Count Vowels and Consonants
    Returns a breakdown of vowels, consonants, spaces, and other chars.
    """
    vowels_set = set("aeiouAEIOU")
    result = {"vowels": 0, "consonants": 0, "spaces": 0, "others": 0}
    for ch in s:
        if ch in vowels_set:
            result["vowels"] += 1
        elif ch.isalpha():
            result["consonants"] += 1
        elif ch == ' ':
            result["spaces"] += 1
        else:
            result["others"] += 1
    return result


# ═══════════════════════════════════════════════════════════════
#  CATEGORY 3 — STACKS
# ═══════════════════════════════════════════════════════════════

def valid_parentheses(s: str) -> bool:
    """
    Problem: Valid Parentheses
    Return True if every opening bracket has a matching closing bracket.
    Approach: Stack (O(n) time, O(n) space)
    """
    stack = Stack()
    mapping = {')': '(', ']': '[', '}': '{'}
    for ch in s:
        if ch in mapping:
            top = stack.pop() if not stack.is_empty() else '#'
            if mapping[ch] != top:
                return False
        else:
            stack.push(ch)
    return stack.is_empty()


def next_greater_element(nums: list[int]) -> list[int]:
    """
    Problem: Next Greater Element
    For each element, find the next greater element to its right.
    Returns -1 if none exists.
    Approach: Monotonic stack (O(n) time)
    """
    n = len(nums)
    result = [-1] * n
    stack = Stack()  # stores indices
    for i in range(n):
        while not stack.is_empty() and nums[i] > nums[stack.peek()]:
            idx = stack.pop()
            result[idx] = nums[i]
        stack.push(i)
    return result


def evaluate_postfix(expression: str) -> float:
    """
    Problem: Evaluate Postfix Expression
    Evaluate a Reverse Polish Notation (RPN) expression.
    e.g.  "3 4 + 2 *"  →  14
    Approach: Stack (O(n) time)
    """
    stack = Stack()
    operators = {'+', '-', '*', '/'}
    for token in expression.split():
        if token in operators:
            b = stack.pop()
            a = stack.pop()
            if token == '+':
                stack.push(a + b)
            elif token == '-':
                stack.push(a - b)
            elif token == '*':
                stack.push(a * b)
            elif token == '/':
                if b == 0:
                    raise ZeroDivisionError("Division by zero.")
                stack.push(a / b)
        else:
            stack.push(float(token))
    return stack.pop()


def sort_stack(input_list: list[int]) -> list[int]:
    """
    Problem: Sort a Stack
    Sort a stack so the smallest items are on top.
    Approach: Auxiliary stack (O(n²) time, O(n) space)
    """
    main = Stack()
    temp = Stack()
    for item in input_list:
        main.push(item)

    while not main.is_empty():
        val = main.pop()
        while not temp.is_empty() and temp.peek() > val:
            main.push(temp.pop())
        temp.push(val)

    return temp._items[:]  # smallest at index 0 (top of temp)


# ═══════════════════════════════════════════════════════════════
#  CATEGORY 4 — LINKED LISTS
# ═══════════════════════════════════════════════════════════════

def reverse_linked_list(values: list) -> LinkedList:
    """
    Problem: Reverse a Linked List
    Reverse a singly linked list in-place.
    Approach: Iterative pointer reversal (O(n) time, O(1) space)
    """
    ll = LinkedList()
    for v in values:
        ll.append(v)

    prev = None
    curr = ll.head
    while curr:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt
    ll.head = prev
    return ll


def detect_cycle(values: list, cycle_pos: int = -1) -> bool:
    """
    Problem: Detect Cycle in a Linked List
    Uses Floyd's Tortoise and Hare algorithm.
    cycle_pos: index at which the tail connects back (-1 = no cycle).
    Approach: Two-pointer (O(n) time, O(1) space)
    """
    ll = LinkedList()
    for v in values:
        ll.append(v)

    if cycle_pos >= 0:
        # Create a cycle artificially for demonstration
        nodes = []
        curr = ll.head
        while curr:
            nodes.append(curr)
            curr = curr.next
        if cycle_pos < len(nodes):
            nodes[-1].next = nodes[cycle_pos]

    slow = fast = ll.head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False


def find_middle(values: list) -> any:
    """
    Problem: Find Middle of a Linked List
    Returns the data of the middle node (for even length, returns second middle).
    Approach: Fast/slow pointer (O(n) time, O(1) space)
    """
    ll = LinkedList()
    for v in values:
        ll.append(v)

    slow = fast = ll.head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow.data if slow else None


def remove_nth_from_end(values: list, n: int) -> LinkedList:
    """
    Problem: Remove Nth Node From End
    Remove the n-th node from the end of the list in one pass.
    Approach: Two-pointer gap of n (O(length) time)
    """
    ll = LinkedList()
    for v in values:
        ll.append(v)

    # Create a dummy head to handle edge cases
    dummy = Node(0)
    dummy.next = ll.head
    fast = slow = dummy

    for _ in range(n + 1):
        if fast is None:
            return ll  # n is out of range
        fast = fast.next

    while fast:
        slow = slow.next
        fast = fast.next

    slow.next = slow.next.next
    ll.head = dummy.next
    return ll


# ═══════════════════════════════════════════════════════════════
#  HELPERS — Input parsing
# ═══════════════════════════════════════════════════════════════

def parse_int_list(prompt: str) -> list[int]:
    raw = input(prompt).strip()
    return [int(x) for x in raw.split(",") if x.strip().lstrip("-").isdigit()]


def parse_any_list(prompt: str) -> list:
    raw = input(prompt).strip()
    result = []
    for x in raw.split(","):
        x = x.strip()
        try:
            result.append(int(x))
        except ValueError:
            result.append(x)
    return result


def divider(ch="─", width=60):
    print(ch * width)


def header(title: str):
    divider("═")
    print(f"  ✦ {title}")
    divider("─")


def success(msg):
    print(f"\n  ✔  {msg}\n")


def error(msg):
    print(f"\n  ✘  {msg}\n")


# ═══════════════════════════════════════════════════════════════
#  PROBLEM RUNNERS — one function per problem, handles I/O
# ═══════════════════════════════════════════════════════════════

# ── Arrays ──────────────────────────────────────────────────

def run_two_sum():
    header("Two Sum")
    print("  Find two indices whose values add up to the target.\n")
    nums = parse_int_list("  Enter numbers (comma-separated): ")
    target = int(input("  Enter target sum: "))
    result = two_sum(nums, target)
    if result:
        success(f"Indices: {result}  →  nums[{result[0]}]={nums[result[0]]}, nums[{result[1]}]={nums[result[1]]}")
    else:
        error("No two numbers add up to the target.")


def run_reverse_array():
    header("Reverse Array")
    print("  Reverses an array using two-pointer technique.\n")
    arr = parse_any_list("  Enter elements (comma-separated): ")
    rev = reverse_array(arr)
    success(f"Original : {arr}\n     Reversed : {rev}")


def run_max_subarray():
    header("Maximum Subarray (Kadane's Algorithm)")
    print("  Find the contiguous subarray with the largest sum.\n")
    nums = parse_int_list("  Enter numbers (comma-separated): ")
    if not nums:
        error("Please enter at least one number.")
        return
    max_sum, sub = find_max_subarray(nums)
    success(f"Max sum     : {max_sum}\n     Subarray    : {sub}")


def run_binary_search():
    header("Binary Search")
    print("  Searches a sorted array for a target value.\n")
    arr = parse_int_list("  Enter a SORTED list of integers (comma-separated): ")
    target = int(input("  Enter target: "))
    idx = binary_search(arr, target)
    if idx != -1:
        success(f"Target {target} found at index {idx}.")
    else:
        error(f"Target {target} not found in the array.")


# ── Strings ─────────────────────────────────────────────────

def run_palindrome():
    header("Palindrome Check")
    print("  Ignores spaces and case. E.g., 'A man a plan a canal Panama'\n")
    s = input("  Enter a string: ")
    result = is_palindrome(s)
    success(f'"{s}" is {"a palindrome ✔" if result else "NOT a palindrome ✘"}')


def run_anagram():
    header("Valid Anagram")
    print("  Check if two strings are anagrams of each other.\n")
    s = input("  Enter first string : ")
    t = input("  Enter second string: ")
    result = is_anagram(s, t)
    success(f'"{s}" and "{t}" {"ARE anagrams ✔" if result else "are NOT anagrams ✘"}')


def run_longest_common_prefix():
    header("Longest Common Prefix")
    print('  E.g., ["flower","flow","flight"] → "fl"\n')
    raw = input("  Enter strings (comma-separated): ")
    strs = [s.strip() for s in raw.split(",")]
    prefix = longest_common_prefix(strs)
    if prefix:
        success(f'Longest common prefix: "{prefix}"')
    else:
        success("No common prefix found.")


def run_vowels_consonants():
    header("Count Vowels and Consonants")
    s = input("  Enter a string: ")
    counts = count_vowels_consonants(s)
    print()
    print(f"     Vowels     : {counts['vowels']}")
    print(f"     Consonants : {counts['consonants']}")
    print(f"     Spaces     : {counts['spaces']}")
    print(f"     Others     : {counts['others']}")
    print()


# ── Stacks ───────────────────────────────────────────────────

def run_valid_parentheses():
    header("Valid Parentheses")
    print('  E.g., "()[]{}" → Valid  |  "([)]" → Invalid\n')
    s = input("  Enter bracket string: ")
    result = valid_parentheses(s)
    success(f'"{s}" is {"VALID ✔" if result else "INVALID ✘"}')


def run_next_greater_element():
    header("Next Greater Element")
    print("  For each element, find the next greater to its right.\n")
    nums = parse_int_list("  Enter numbers (comma-separated): ")
    result = next_greater_element(nums)
    print()
    print("     Element → Next Greater")
    for num, nge in zip(nums, result):
        print(f"       {num:>6}  →  {nge}")
    print()


def run_evaluate_postfix():
    header("Evaluate Postfix Expression (RPN)")
    print('  Enter tokens separated by spaces. E.g., "3 4 + 2 *" → 14\n')
    expr = input("  Enter postfix expression: ")
    try:
        result = evaluate_postfix(expr)
        val = int(result) if result == int(result) else round(result, 6)
        success(f"Result: {val}")
    except (IndexError, ValueError) as e:
        error(f"Invalid expression: {e}")
    except ZeroDivisionError as e:
        error(str(e))


def run_sort_stack():
    header("Sort a Stack (smallest on top)")
    print("  Uses an auxiliary stack — no sorting algorithms allowed.\n")
    nums = parse_int_list("  Enter numbers (comma-separated): ")
    sorted_list = sort_stack(nums)
    success(f"Sorted (top → bottom): {sorted_list}")


# ── Linked Lists ─────────────────────────────────────────────

def run_reverse_linked_list():
    header("Reverse a Linked List")
    print("  Reverses a singly linked list using pointer manipulation.\n")
    values = parse_any_list("  Enter node values (comma-separated): ")
    original = LinkedList()
    for v in values:
        original.append(v)
    reversed_ll = reverse_linked_list(values)
    print(f"     Original : {original}")
    print(f"     Reversed : {reversed_ll}")
    print()


def run_detect_cycle():
    header("Detect Cycle in Linked List")
    print("  Uses Floyd's Tortoise and Hare algorithm.\n")
    values = parse_any_list("  Enter node values (comma-separated): ")
    print("  To simulate a cycle, enter the index (0-based) where the tail")
    raw = input("  connects back, or press Enter for no cycle: ").strip()
    cycle_pos = int(raw) if raw.isdigit() else -1
    has_cycle = detect_cycle(values, cycle_pos)
    success(f"Cycle {'detected ✔' if has_cycle else 'NOT detected ✘'}" +
            (f" (tail → index {cycle_pos})" if has_cycle else ""))


def run_find_middle():
    header("Find Middle of Linked List")
    print("  Uses fast/slow pointers. For even length, returns second middle.\n")
    values = parse_any_list("  Enter node values (comma-separated): ")
    ll = LinkedList()
    for v in values:
        ll.append(v)
    mid = find_middle(values)
    print(f"     List   : {ll}")
    success(f"Middle node value: {mid}")


def run_remove_nth_from_end():
    header("Remove Nth Node From End")
    print("  Removes the n-th node from the end in a single pass.\n")
    values = parse_any_list("  Enter node values (comma-separated): ")
    n = int(input("  Enter n (1-based from end): "))
    original = LinkedList()
    for v in values:
        original.append(v)
    result_ll = remove_nth_from_end(values, n)
    print(f"     Original : {original}")
    print(f"     After    : {result_ll}")
    print()


# ═══════════════════════════════════════════════════════════════
#  MENU SYSTEM
# ═══════════════════════════════════════════════════════════════

CATEGORIES = {
    "1": {
        "name": "Arrays",
        "icon": "▦",
        "problems": {
            "1": ("Two Sum",                    run_two_sum),
            "2": ("Reverse Array",              run_reverse_array),
            "3": ("Maximum Subarray (Kadane's)",run_max_subarray),
            "4": ("Binary Search",              run_binary_search),
        }
    },
    "2": {
        "name": "Strings",
        "icon": "❝",
        "problems": {
            "1": ("Palindrome Check",           run_palindrome),
            "2": ("Valid Anagram",              run_anagram),
            "3": ("Longest Common Prefix",      run_longest_common_prefix),
            "4": ("Count Vowels & Consonants",  run_vowels_consonants),
        }
    },
    "3": {
        "name": "Stacks",
        "icon": "⊟",
        "problems": {
            "1": ("Valid Parentheses",          run_valid_parentheses),
            "2": ("Next Greater Element",       run_next_greater_element),
            "3": ("Evaluate Postfix (RPN)",     run_evaluate_postfix),
            "4": ("Sort a Stack",               run_sort_stack),
        }
    },
    "4": {
        "name": "Linked Lists",
        "icon": "⛓",
        "problems": {
            "1": ("Reverse a Linked List",      run_reverse_linked_list),
            "2": ("Detect Cycle",               run_detect_cycle),
            "3": ("Find Middle Node",           run_find_middle),
            "4": ("Remove Nth From End",        run_remove_nth_from_end),
        }
    },
}


def show_main_menu():
    print("\n")
    divider("═")
    print("  ██████╗ ███████╗ █████╗     Platform")
    print("  ██╔══██╗██╔════╝██╔══██╗    LeetCode-Style")
    print("  ██║  ██║███████╗███████║    DSA Challenges")
    print("  ██║  ██║╚════██║██╔══██║    ──────────────")
    print("  ██████╔╝███████║██║  ██║    Python Console")
    print("  ╚═════╝ ╚══════╝╚═╝  ╚═╝")
    divider("═")
    print()
    print("  Select a category:\n")
    for key, cat in CATEGORIES.items():
        n = len(cat["problems"])
        print(f"   [{key}]  {cat['icon']}  {cat['name']}  ({n} problems)")
    print()
    print("   [0]  Exit")
    print()
    divider()


def show_problem_menu(cat_key: str):
    cat = CATEGORIES[cat_key]
    divider("═")
    print(f"  {cat['icon']}  {cat['name']} — Choose a problem:\n")
    for key, (name, _) in cat["problems"].items():
        print(f"   [{key}]  {name}")
    print()
    print("   [0]  Back to main menu")
    print()
    divider()


def main():
    """Entry point — main event loop."""
    session_count = 0

    while True:
        show_main_menu()
        choice = input("  Enter category number: ").strip()

        if choice == "0":
            divider("═")
            print(f"\n  Thanks for using DSA Platform! Problems attempted: {session_count}")
            print("  Keep coding — see you next time! 👋\n")
            divider("═")
            break

        if choice not in CATEGORIES:
            error("Invalid choice. Please enter a number from the menu.")
            continue

        # ── Problem selection loop for the chosen category ──
        while True:
            show_problem_menu(choice)
            prob = input("  Enter problem number: ").strip()

            if prob == "0":
                break  # back to main menu

            cat = CATEGORIES[choice]
            if prob not in cat["problems"]:
                error("Invalid problem number.")
                continue

            name, runner = cat["problems"][prob]
            print()
            try:
                runner()
                session_count += 1
            except KeyboardInterrupt:
                print("\n\n  (Problem interrupted)\n")
            except Exception as e:
                error(f"Unexpected error: {e}")

            input("  Press Enter to continue...")


# ═══════════════════════════════════════════════════════════════
#  RUN
# ═══════════════════════════════════════════════════════════════

if __name__ == "__main__":
    main()
