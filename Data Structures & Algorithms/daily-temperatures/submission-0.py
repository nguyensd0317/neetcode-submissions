class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:

        monotonic = []
        final = [0] * len(temperatures)

        if temperatures:
            monotonic.append((0, temperatures[0]))

        for i in range(1, len(temperatures)):
            while monotonic and monotonic[-1][1] < temperatures[i]:
                index, value = monotonic.pop()
                final[index] = i - index
            monotonic.append((i,temperatures[i]))
        
        return(final)

                

        