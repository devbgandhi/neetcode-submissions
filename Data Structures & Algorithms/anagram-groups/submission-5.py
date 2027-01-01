class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        values = defaultdict(list)
        for word in strs:
            key = "".join(sorted(word))
            values[key].append(word)
        
        ans = list(values.values())
        return ans
        