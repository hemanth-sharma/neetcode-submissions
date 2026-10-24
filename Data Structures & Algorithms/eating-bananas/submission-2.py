class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left, right = 1, max(piles)
        # k will be 1 to max(piles) and h will always be len(piles)<=h
        min_k = right
        # TC: O( n*log(max(piles)) )
        while left <= right: 
            mid_k = left + (right-left)//2 # O(log)
            cnt = 0
            for i in piles: # O (n)
                cnt += math.ceil(i/mid_k)
            
            if cnt <= h:
                min_k = min(min_k, mid_k)
                right = mid_k-1
            elif cnt > h:
                left = mid_k+1
        
        return min_k
            