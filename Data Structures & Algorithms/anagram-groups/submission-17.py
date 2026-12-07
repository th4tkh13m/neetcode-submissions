class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        def get_count(string):
            count_str = [0] * 26
            for c in string:
                count_str[ord(c) - ord("a")] += 1
            return tuple(count_str)

        anagram_group = {}

        for string in strs:
            count = get_count(string)
            anagram_group[count] = anagram_group.get(count, []) + [string]
        
        return list(anagram_group.values())