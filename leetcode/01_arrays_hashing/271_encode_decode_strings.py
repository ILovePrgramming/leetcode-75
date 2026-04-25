"""LeetCode #271 — Encode and Decode Strings (Medium) | Arrays & Hashing
INTUITION: Prefix each string with its length + '#'. Unambiguous delimiter.
Time O(n), Space O(n)"""
class Codec:
    def encode(self, strs):
        return ''.join(f'{len(s)}#{s}' for s in strs)
    def decode(self, s):
        res, i = [], 0
        while i < len(s):
            j = s.index('#', i)
            length = int(s[i:j])
            res.append(s[j+1:j+1+length])
            i = j + 1 + length
        return res
if __name__ == "__main__":
    c = Codec()
    assert c.decode(c.encode(["hello","world"])) == ["hello","world"]
    assert c.decode(c.encode([""])) == [""]
    assert c.decode(c.encode(["a#b","c"])) == ["a#b","c"]
    print("✓ All tests passed")
