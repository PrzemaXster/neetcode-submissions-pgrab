class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        sortedAnagramMap = {}
        for i in range(0,len(strs)):
            if ''.join(sorted(strs[i])) in sortedAnagramMap:
                sortedAnagramMap[''.join(sorted(strs[i]))].append(strs[i])
            else:
                sortedAnagramMap[''.join(sorted(strs[i]))] = [strs[i]]
    
        return list(sortedAnagramMap.values())