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
        "title": "Binary Search",
        "when": "Use whenever the array is sorted (or rotated sorted) or the answer space is monotonic (feasible → infeasible).",
        "clues": ["O(log n)", "sorted", "rotated", "first / last occurrence", "minimum speed / capacity"],
        "time": "O(log n)",
        "space": "O(1)",
        "template": """lo, hi = 0, len(nums) - 1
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
