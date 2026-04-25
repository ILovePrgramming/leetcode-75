"""
LeetCode #207 — Course Schedule (Medium) | Topological Sort / Cycle Detection
INTUITION: DFS with 3 states (unvisited/visiting/visited). Revisiting = cycle.
Time O(V+E), Space O(V+E)
"""
def can_finish(num_courses, prerequisites):
    graph = [[] for _ in range(num_courses)]
    for a, b in prerequisites:
        graph[a].append(b)
    state = [0] * num_courses  # 0=unvisited, 1=visiting, 2=visited
    def dfs(node):
        if state[node] == 1: return False  # cycle
        if state[node] == 2: return True
        state[node] = 1
        for nei in graph[node]:
            if not dfs(nei): return False
        state[node] = 2
        return True
    return all(dfs(i) for i in range(num_courses))

if __name__ == "__main__":
    assert can_finish(2, [[1,0]]) == True
    assert can_finish(2, [[1,0],[0,1]]) == False
    print("✓ All tests passed")
