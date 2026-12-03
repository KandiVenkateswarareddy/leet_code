class Solution(object):

    def findMedianSortedArrays(self, nums1, nums2):
        # Always run binary search on the smaller array to ensure O(log(min(m, n)))
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1

        m, n = len(nums1), len(nums2)
        low, high = 0, m

        while low <= high:
            # Partition index for nums1 and nums2
            i = (low + high) // 2
            j = (m + n + 1) // 2 - i

            # Edge values around the partition (use -inf / +inf when out of bounds)
            left1 = float('-inf') if i == 0 else nums1[i - 1]
            right1 = float('inf') if i == m else nums1[i]

            left2 = float('-inf') if j == 0 else nums2[j - 1]
            right2 = float('inf') if j == n else nums2[j]

            # Valid partition found
            if left1 <= right2 and left2 <= right1:
                if (m + n) % 2 == 1:
                    return max(left1, left2)
                return (max(left1, left2) + min(right1, right2)) / 2.0

            # Adjust binary search boundaries
            elif left1 > right2:
                high = i - 1
            else:
                low = i + 1
