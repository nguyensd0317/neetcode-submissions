class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:

        prefix = defaultdict(int)
        prefix[0] = 1
        final = running = 0
    
        for values in nums:
            running += values
            diff = running - k
            final += prefix[diff]
            prefix[running] += 1
            
        return(final)



            
        