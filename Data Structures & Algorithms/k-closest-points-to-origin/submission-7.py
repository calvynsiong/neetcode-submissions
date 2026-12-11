class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        
        # Min heap

        dists = []
        res = []

        for i in range(len(points)):
            x1,y1 = points[i][0],points[i][1]
            distance = math.sqrt( x1**2 + y1**2     )
            # Add dist and index
            dists.append((distance,i))


        heapq.heapify(dists)



        # While the min heap smallest value has same Euclidean distance as the smallest entry, pop and append to res
        while k > 0:
            smallest = heapq.heappop(dists)
            res.append(points[smallest[1]])
            k-=1


        return res

        

