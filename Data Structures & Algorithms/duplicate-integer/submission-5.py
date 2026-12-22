# approach 
    # declare empty hash set 
    # keep track of elements already seen to this hashset 
# data structure 
# time and space complexity
    # most optimal must be O(n)
# edge cases 


class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = set()
        for num in nums:
            if num in seen: 
                return True
            else:
                seen.add(num)
        return False
