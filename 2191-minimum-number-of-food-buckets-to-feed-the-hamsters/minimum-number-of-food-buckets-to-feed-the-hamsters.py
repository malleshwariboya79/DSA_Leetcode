class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)

        @lru_cache(None)
        def solve(curIndex, hasPrevBucket, hasPrevUnfed):
            if curIndex == n:
                # If the last hamster wasn't fed, this path is impossible
                return float('inf') if hasPrevUnfed else 0
            
            if hamsters[curIndex] == ".":
                # Previous index hamster needs food -> forced to place a bucket here
                if hasPrevUnfed:
                    return 1 + solve(curIndex + 1, True, False)
                
                # Otherwise, compare skipping vs. placing a bucket here
                skip = solve(curIndex + 1, False, False)
                place = 1 + solve(curIndex + 1, True, False)

                return min(skip, place)
            
            # Current spot is a hamster ('H') — no bucket can be placed here, SO
            # if previous hamster was unfed and there's no '.' as well here in cur spot as its a ham...its impossible.
            if hasPrevUnfed:
                return float('inf')
            # Current is a ham and we have a bucket right behind this hamster already feeds it
            if hasPrevBucket:
                return solve(curIndex + 1, False, False)
            
            # Not fed from the left yet -> ask next index to feed this hamster
            return solve(curIndex + 1, False, True)

        res = solve(0, 0, 0)
        return -1 if res == float('inf') else res
        
        