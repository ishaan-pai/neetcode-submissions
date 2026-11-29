class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        lettercount = dict()
        lettercount2 = dict()

        if len(s) != len(t):
            return False
        
        for letter in s:
            if letter not in lettercount:
                lettercount[letter] = 1
            else:
                lettercount[letter] += 1
        
        for letter in t:
            if letter not in lettercount2:
                lettercount2[letter] = 1
            else:
                lettercount2[letter] += 1

        if lettercount == lettercount2:
            return True

        return False