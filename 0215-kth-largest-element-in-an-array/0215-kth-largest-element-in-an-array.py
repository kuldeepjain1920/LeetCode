class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        # kth largest = element at index n-k if the array were sorted ascending
        target = len(nums) - k
        lo, hi = 0, len(nums) - 1

        # Iterative: Quickselect only follows ONE side, so no recursion is needed
        while lo < hi:
            # Random pivot: no fixed input order (e.g. sorted) can force O(n^2)
            pivot = nums[random.randint(lo, hi)]

            # Hoare partition: two pointers move inward from the ends
            i, j = lo, hi
            while i <= j:
                while nums[i] < pivot:   # skip elements already on the correct (left) side
                    i += 1
                while nums[j] > pivot:   # skip elements already on the correct (right) side
                    j -= 1
                if i <= j:
                    # Both are out of place (or equal to pivot): swap them.
                    # Stopping on "== pivot" from both sides spreads duplicates
                    # evenly across both halves, which is the key to avoiding TLE.
                    nums[i], nums[j] = nums[j], nums[i]
                    i += 1
                    j -= 1

            # After partitioning:
            #   nums[lo .. j]    <= pivot
            #   nums[j+1 .. i-1] == pivot  (may be empty)
            #   nums[i .. hi]    >= pivot
            if target <= j:
                hi = j               # answer lies in the left part: discard right
            elif target >= i:
                lo = i               # answer lies in the right part: discard left
            else:
                return nums[target]  # target landed in the middle band: equals pivot

        return nums[lo]              # range shrank to one element: that's the answer