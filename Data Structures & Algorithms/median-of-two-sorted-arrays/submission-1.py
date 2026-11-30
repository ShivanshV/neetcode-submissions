class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        if len(nums1) <= len(nums2):
            A = nums1
            B = nums2
        else:
            A = nums2
            B = nums1
        
        left = -1
        right = len(A) - 1

        N = len(A) + len(B)
        halfway = (N) // 2
        while left <= right:
            midA = left + ((right-left)// 2)

            midB = halfway - (midA+1) -1

            Aleft = A[midA] if midA >= 0 else float("-infinity")
            Aright = A[midA + 1] if (midA + 1) < len(A) else float("infinity")
            Bleft = B[midB] if midB >= 0 else float("-infinity")
            Bright = B[midB + 1] if (midB + 1) < len(B) else float("infinity")

            if Aleft <= Bright and Bleft <= Aright:
                if N % 2 == 1:
                    return min(Bright, Aright)
                else:
                    return (max(Bleft, Aleft)+min(Bright, Aright))/2
            elif Aleft >  Bright:
                right = midA-1
            elif Bleft > Aright:
                left = midA+1
        

        return -1

