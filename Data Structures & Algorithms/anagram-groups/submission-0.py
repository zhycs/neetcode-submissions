class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        mp = {}
        for s in strs:
            str_mp = [0]*26
            for c in s:
                str_mp[ord(c)-ord("a")] += 1
            l = mp.get(tuple(str_mp), [])
            l.append(s)
            mp[tuple(str_mp)] = l
        
        return list(mp.values())