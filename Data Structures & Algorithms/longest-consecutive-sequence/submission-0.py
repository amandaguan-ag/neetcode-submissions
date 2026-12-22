# class Solution:
#     def longestConsecutive(self, nums: List[int]) -> int:
#         if len(nums) <= 1:
#             return nums

#         # 1. Shift numbers so the smallest number becomes 0 (handles negatives)
#         min_val = min(nums)
#         shifted = [num - min_val for num in nums]
#         max_val = max(shifted)

#         # 2. Perform Counting Sort for each digit (1s, 10s, 100s, ...)
#         exp = 1
#         n = len(shifted)
#         output = [0] * n

#         while max_val // exp > 0:
#             count = [0] * 10

#             # Count occurrences of each digit
#             for num in shifted:
#                 digit = (num // exp) % 10
#                 count[digit] += 1

#             # Compute cumulative counts for stable positioning
#             for i in range(1, 10):
#                 count[i] += count[i - 1]

#             # Build the sorted array for this digit (iterate backwards for stability)
#             for i in range(n - 1, -1, -1):
#                 digit = (shifted[i] // exp) % 10
#                 count[digit] -= 1
#                 output[count[digit]] = shifted[i]

#             # Copy back to shifted for the next pass
#             shifted[:] = output
#             exp *= 10

#         # 3. Shift numbers back to their original values
#         sorted=[num + min_val for num in shifted]
#         if not sorted:
#             return 0

#         longest = 1
#         current = 1

#         for i in range(1, len(sorted)):
#             if sorted[i] == sorted[i - 1]:
#                 # Skip duplicates without breaking the streak
#                 continue
#             elif sorted[i] == sorted[i - 1] + 1:
#                 # Extend the consecutive sequence
#                 current += 1
#                 longest = max(longest, current)
#             else:
#                 # Gap found; reset the current streak
#                 current = 1

#         return longest
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set=set(nums)
        longest = 0
        current = 0
        for num in num_set:
            current=1
            if num-1 in num_set:
                continue
            while num+1 in num_set:
                current+=1
                num+=1
            longest=max(current,longest)
        return longest
            
