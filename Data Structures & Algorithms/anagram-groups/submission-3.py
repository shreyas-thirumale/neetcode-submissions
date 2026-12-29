class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen = {}
        for word in strs:
            arr = [0] * (256+1)
            for letter in word:
                arr[ord(letter)] += 1
            if tuple(arr) in seen:
                seen[tuple(arr)].append(word)
            else:
                seen[tuple(arr)] = [word]
        ret = []
        for key in seen:
            ret.append(seen[key])
        return ret