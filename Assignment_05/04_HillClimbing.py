# Question: 
# 4. Hill Climbing using Python.



# Code: 
class HillClimbing:
    def __init__(self, start):
        self.current = start

    def function(self, x):
        return -(x - 3) ** 2 + 9

    def get_neighbors(self, x):
        return [x - 1, x + 1]

    def search(self):
        while True:
            neighbors = self.get_neighbors(self.current)

            best = self.current

            for n in neighbors:
                if self.function(n) > self.function(best):
                    best = n

            if best == self.current:
                break

            self.current = best

            print("Current position:", self.current)

        print("Maximum value:", self.function(self.current))
        print("Best position:", self.current)


h = HillClimbing(0)

h.search()



# Output:
# Current position: 1
# Current position: 2
# Current position: 3
# Maximum value: 9
# Best position: 3