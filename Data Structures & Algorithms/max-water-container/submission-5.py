class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # maxarea = 0
        # l,r = 0, len(heights)-1
        # while l<r:
        #     area = min(heights[l],heights[r])*(r-l)
        #     maxarea = max(area, maxarea)
        #     if heights[l] < heights[r]:
        #         l += 1
        #     else:
        #         r -= 1
        # return maxarea

        #==========================================
        #           AI Generated Optimised Solution
        #==========================================
        
        maxarea = 0
        l, r = 0, len(heights) - 1
        max_h = max(heights)

        while l < r:
            # 1. Early exit if no remaining width can beat maxarea
            if max_h * (r - l) <= maxarea:
                break

            hl, hr = heights[l], heights[r]

            # 2. Avoid min()/max() function calls by reusing the comparison
            if hl < hr:
                area = hl * (r - l)
                if area > maxarea:
                    maxarea = area
                # 3. Skip bars that aren't taller than hl
                while l < r and heights[l] <= hl:
                    l += 1
            else:
                area = hr * (r - l)
                if area > maxarea:
                    maxarea = area
                # 3. Skip bars that aren't taller than hr
                while l < r and heights[r] <= hr:
                    r -= 1

        return maxarea


        