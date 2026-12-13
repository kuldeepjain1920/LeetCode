class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix_count = {0: 1}

        current_sum = 0
        count = 0

        for num in nums:

            # Calculate cumulative sum
            current_sum += num

            # Find the required previous prefix sum
            needed_sum = current_sum - k

            # Count matching previous prefix sums
            count += prefix_count.get(needed_sum, 0)

            # Store/update frequency of current prefix sum
            prefix_count[current_sum] = (
                prefix_count.get(current_sum, 0) + 1
            )

        return count