class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # Use a set to store all the possible numbers
        # We will loop over the set:
        # Start the check from the lowest position possible
        # Check if current - 1 in set, if not start counting + 1
        # Store teh result on a a var
        longest = 0
        num_set = set(nums)

        for num in num_set:
            if num - 1 in num_set:
                # skip
                continue
            current = num
            while current in num_set:
                current += 1
            longest = max(longest, current - num)
        return longest
