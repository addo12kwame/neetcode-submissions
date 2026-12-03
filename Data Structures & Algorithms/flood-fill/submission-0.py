class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        orig = image[sr][sc]
        visited = set()
        def helper(r,c, visited):
            if r >= len(image) or c >= len(image[0]) or r < 0 or c < 0:
                return
            if (r,c) in visited:
                return
            if image[r][c] != orig:
                return  
            if image[r][c] == orig:
                print(r,c)
                image[r][c] = color
                visited.add((r,c))
            helper(r+1,c, visited)
            helper(r-1,c,visited)
            helper(r,c+1,visited)
            helper(r,c-1,visited)
        helper(sr,sc,visited)
        return image
                
            
        