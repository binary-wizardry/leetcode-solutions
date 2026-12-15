class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        n, m = len(land), len(land[0])
        result = []

        def dfs(i, j):
            land[i][j] = 0
            x, y = i, j
            
            if i + 1 < n and land[i + 1][j]:
                r1, c1 = dfs(i + 1, j)
                x, y = max(x, r1), max(j, c1)
            if j + 1 < m and land[i][j + 1]:
                r2, c2 = dfs(i, j + 1)
                x, y = max(x, r2), max(j, c2)
            return x, y

        for i in range(n):
            for j in range(m):
                if land[i][j]:
                    result.append([i, j])
                    x, y = dfs(i, j)
                    result[-1].extend([x, y])
        
        return result
