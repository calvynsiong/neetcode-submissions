class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        map = {}
        for s in strs:
            sortedWord = "".join(sorted(s))
            if sortedWord in map:
                map[sortedWord].append(s)
            else:
                map[sortedWord] = [s]

        return list(map.values())