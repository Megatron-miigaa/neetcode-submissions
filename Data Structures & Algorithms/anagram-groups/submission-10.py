class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap = {"".join(sorted(str1)):[] for str1 in strs}
        for s in strs:
            hashmap[("".join(sorted(s)))].append(s)
        return list(hashmap.values())