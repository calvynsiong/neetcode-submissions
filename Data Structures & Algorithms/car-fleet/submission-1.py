class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:


        sortedArray = [(p,s) for p,s in zip(position,speed)]
        # Furthest position first
        sortedArray.sort(reverse = True)

        # Time instances it takes to reach target
        prevTime = (target - sortedArray[0][0])/ sortedArray[0][1]

        fleet = 1
        for i in range(1,len(sortedArray)):
            currTime = (target - sortedArray[i][0])/sortedArray[i][1]


            # Cannot catch up, takes more instances = new fleet created
            if currTime > prevTime:
                fleet +=1
                prevTime = currTime
        

        return fleet