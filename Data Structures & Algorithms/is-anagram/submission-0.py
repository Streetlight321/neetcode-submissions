class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):    #   Automatically remove all the words that's length aren't equal
            return False
        maps_s = {}
        maps_t = {}

        #   Turning s into a hashmap
        for i in s:
            if i in maps_s:
                maps_s[i] += 1
            else: 
                maps_s[i] = 1 
        #   Turning t into a hashmap
        for i in t:
            if i in maps_t:
                maps_t[i] += 1
            else: 
                maps_t[i] = 1  


        if maps_t == maps_s:
            return True
        else:
            return False