class Solution:
    def findFarmland(self, land: List[List[int]]) -> List[List[int]]:
        m, n = len(land), len(land[0])                      # Step 1
        groups = []
        for r in range(m):                                  # Step 2
            for c in range(n):
                if land[r][c] == 0:                         # Step 3
                    continue
                if r > 0 and land[r - 1][c] == 1:           # Step 4
                    continue
                if c > 0 and land[r][c - 1] == 1:
                    continue
                r2, c2 = r, c                               # Step 5
                while r2 + 1 < m and land[r2 + 1][c] == 1:
                    r2 += 1
                while c2 + 1 < n and land[r][c2 + 1] == 1:
                    c2 += 1
                groups.append([r, c, r2, c2])               # Step 6
        return groups                                       # Step 7