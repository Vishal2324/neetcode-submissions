class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        group = {}
        for chars in strs:
            k = ''.join(sorted(chars))
            group[k] = group.get(k, [])
            group[k].append(chars)
        return list(group.values())
