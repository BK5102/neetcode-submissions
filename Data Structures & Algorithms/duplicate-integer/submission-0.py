# approach 
    # declare empty hashset 
    # keep track of values already seen
# data structure
    # use hashmap
# time + space complexity
    # both must be the same, O(n) - linear time
# edge cases


class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # new_hashset = {}
        # declare empty hash set:
        seen = set()
        for num in nums:
            if num in seen:
                return True 
            seen.add(num)
        return False


        