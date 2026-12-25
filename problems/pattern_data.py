PATTERN_GUIDES = [
    {
        "id": "arrays-hashing",
        "title": "Arrays & Hashing",
        "when": "Use when you need O(1) lookups, duplicate detection, frequency counts, or grouping elements by a computed key.",
        "clues": ["pair sum", "duplicate", "anagram", "frequency", "subarray sum", "O(n) lookup"],
        "time": "O(n)",
        "space": "O(n)",
        "template": """seen = {}
for i, x in enumerate(nums):
    need = target - x
    if need in seen:
        return [seen[need], i]
    seen[x] = i
return []""",
    },
    {
        "id": "two-pointers",
        "title": "Two Pointers",
        "when": "Use on sorted arrays, palindromes, or in-place partitioning to avoid nested loops and stay in O(1) extra space.",
        "clues": ["sorted array", "palindrome", "remove in-place", "triplets", "water container"],
        "time": "O(n)",
        "space": "O(1)",
        "template": """left, right = 0, len(nums) - 1
while left < right:
    curr = nums[left] + nums[right]
    if curr == target:
        return [left, right]
    if curr < target:
        left += 1
    else:
        right -= 1""",
    },
    {
        "id": "sliding-window",
        "title": "Sliding Window & Greedy",
        "when": "Use for contiguous subarrays or substrings where expanding/shrinking a window maintains a running optimum.",
        "clues": ["contiguous", "substring", "longest / shortest window", "maximum profit", "at most k"],
        "time": "O(n)",
        "space": "O(1) – O(k)",
        "template": """left = 0
best = 0
for right, val in enumerate(arr):
    # expand window with val
    while window_invalid():
        # shrink from left
        left += 1
    best = max(best, right - left + 1)
return best""",
    },
    {
        "id": "stack",
        "title": "Stack & Monotonic Stack",
        "when": "Use for matching nested symbols, evaluating expressions, or finding the next greater/smaller element.",
        "clues": ["parentheses", "next greater", "undo", "reverse polish", "temperatures"],
        "time": "O(n)",
        "space": "O(n)",
        "template": """stack = []
for i, x in enumerate(nums):
    while stack and nums[stack[-1]] < x:
        prev = stack.pop()
        ans[prev] = i - prev
    stack.append(i)""",
    },
    {
        "id": "binary-search",
        "title": "Binary Search — Standard (Sorted Array)",
        "when": "Use when the entire array is sorted in ascending/descending order and you need an exact target or insertion position.",
        "clues": ["O(log n)", "sorted", "first / last occurrence", "search insert"],
        "time": "O(log n)",
        "space": "O(1)",
        "template": """# Example: nums=[2,5,8,12,16], target=12 -> 3
lo, hi = 0, len(nums) - 1
while lo <= hi:
    mid = (lo + hi) // 2
    if nums[mid] == target:
        return mid
    if nums[mid] < target:
        lo = mid + 1
    else:
        hi = mid - 1
return -1""",
    },
    {
        "id": "binary-search-rotated",
        "title": "Binary Search — Rotated Sorted Array",
        "when": "Standard binary search fails on rotated arrays like [4,5,6,7,0,1,2]. Compare nums[mid] with nums[hi] (to find the minimum) or check which half is sorted before discarding the other half.",
        "clues": ["rotated sorted", "pivot", "find minimum", "shifted array"],
        "time": "O(log n)",
        "space": "O(1)",
        "template": """# Find Minimum: [4,5,6,7,0,1,2] -> 0
lo, hi = 0, len(nums) - 1
while lo < hi:
    mid = (lo + hi) // 2
    if nums[mid] > nums[hi]:
        lo = mid + 1   # min is strictly to the right
    else:
        hi = mid       # min is at mid or to the left
return nums[lo]""",
    },
    {
        "id": "binary-search-answer",
        "title": "Binary Search — On the Answer Space",
        "when": "Use when the output itself is monotonic (e.g., if speed k works, every speed > k also works) and you want the minimum feasible answer.",
        "clues": ["minimum capacity", "minimum speed", "koko eating bananas", "split array", "feasible"],
        "time": "O(n log M)",
        "space": "O(1)",
        "template": """# Search lowest k where can_finish(k) is True
lo, hi = 1, max(piles)
while lo < hi:
    mid = (lo + hi) // 2
    if can_finish(mid):
        hi = mid       # try smaller answer
    else:
        lo = mid + 1   # need larger answer
return lo""",
    },
    {
        "id": "linked-list",
        "title": "Linked List",
        "when": "Use pointer rewiring (`prev/curr/next`), a dummy head for edge cases, and slow/fast runners for cycles or midpoints.",
        "clues": ["reverse list", "cycle detection", "merge lists", "nth from end", "middle node"],
        "time": "O(n)",
        "space": "O(1)",
        "template": """prev, curr = None, head
while curr:
    nxt = curr.next
    curr.next = prev
    prev = curr
    curr = nxt
return prev""",
    },
    {
        "id": "trees",
        "title": "Trees",
        "when": "Use DFS recursion (preorder/inorder/postorder) for structural properties or BFS queue for level-by-level traversal.",
        "clues": ["binary tree", "height / depth", "balanced", "ancestor", "level order", "invert"],
        "time": "O(n)",
        "space": "O(h)",
        "template": """def dfs(node):
    if not node:
        return 0
    left = dfs(node.left)
    right = dfs(node.right)
    return 1 + max(left, right)""",
    },
    {
        "id": "graphs",
        "title": "Graphs",
        "when": "Use BFS for shortest unweighted paths and DFS/topological sort for connected components, flood fill, and cycle checks.",
        "clues": ["islands", "grid", "prerequisites", "course schedule", "shortest path", "clone"],
        "time": "O(V + E)",
        "space": "O(V + E)",
        "template": """from collections import deque
q = deque([start])
visited = {start}
while q:
    node = q.popleft()
    for nei in adj[node]:
        if nei not in visited:
            visited.add(nei)
            q.append(nei)""",
    },
    {
        "id": "dynamic-programming",
        "title": "Dynamic Programming",
        "when": "Use when a problem asks for min/max/count of ways and has overlapping subproblems with optimal substructure.",
        "clues": ["number of ways", "minimum cost", "longest increasing", "robber", "cannot pick adjacent"],
        "time": "O(n) – O(n²)",
        "space": "O(1) – O(n)",
        "template": """dp = [0] * (n + 1)
dp[0] = 1
for i in range(1, n + 1):
    dp[i] = dp[i - 1] + (dp[i - 2] if i >= 2 else 0)
return dp[n]""",
    },
]
