class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        res = defaultdict(list)

        for word in strs:
            #create list of 26 zeros; each zero for a letter in alphabet
            count = [0] * 26

            # Iterate through word; letter for letter
            for char in word:

                count_idx = ord(char) - ord('a')

                count[count_idx] += 1

            res[tuple(count)].append(word)
        
        return list(res.values())

