class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        times = []
        combined = list(zip(position,speed))
        combined.sort(key = lambda x: x[0], reverse = True)


        for i in range(len(combined)):
            distanceFromEnd = target - combined[i][0]
            arrival = distanceFromEnd / combined[i][1]
            if times and times[-1] >= arrival:
                continue
            times.append(arrival)
        
        final = len(times)
        return final
            

        
        