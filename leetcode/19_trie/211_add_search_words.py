"""LeetCode #211 — Design Add and Search Words (Medium) | Trie
INTUITION: Standard trie insert. For '.', branch into ALL children via DFS.
Time O(m) insert, O(26^m) worst search. Space O(total chars)"""
class WordDictionary:
    def __init__(self): self.root = {}
    def addWord(self, word):
        node = self.root
        for c in word: node = node.setdefault(c, {})
        node['$'] = True
    def search(self, word):
        def dfs(node, i):
            if i == len(word): return '$' in node
            if word[i] == '.':
                return any(dfs(node[k], i+1) for k in node if k != '$')
            if word[i] not in node: return False
            return dfs(node[word[i]], i + 1)
        return dfs(self.root, 0)
if __name__ == "__main__":
    wd = WordDictionary()
    wd.addWord("bad"); wd.addWord("dad"); wd.addWord("mad")
    assert wd.search("pad") == False
    assert wd.search("bad") == True
    assert wd.search(".ad") == True
    assert wd.search("b..") == True
    print("✓ All tests passed")
