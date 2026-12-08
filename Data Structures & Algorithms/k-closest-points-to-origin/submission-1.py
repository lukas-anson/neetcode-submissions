class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        
        distance = []

        for x,y in points:
            distance.append([(x**2 + y**2)**0.5, [x,y]])
        
        distance.sort(key=lambda i: i[0])

        closest_points = []

        for pair in distance[:k]:
            point = pair[1]
            closest_points.append(point)

        return closest_points

            

