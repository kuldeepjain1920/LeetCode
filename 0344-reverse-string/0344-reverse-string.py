class Solution:
    def reverseString(self, s: list[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        def reverse(left: int, right: int) -> None:
            # Base case: pointers have met or crossed; nothing left to swap.
            if left >= right:
                return

            # Recursive step: swap outer characters and move inward.
            s[left], s[right] = s[right], s[left]
            reverse(left + 1, right - 1)

        reverse(0, len(s) - 1)
        