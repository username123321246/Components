class graph:
    def __init__(self, n):
        self.n = n
        self.adj = [[] for i in range(n)]

    
    
    def DFSUtil(self, n, visited, temp):
        visited[n] = True
        temp.append(n)
        for i in self.adj[n]:
            if visited[i] == False:
                temp = self.DFSUtil(i, visited, temp)

        return temp
    
   
    
    def Edge(self, n, m):
        self.adj[n - 1].append(m - 1)
        self.adj[m - 1].append(n - 1)

    
   
    def connect_components(self):
        visited = []
        cc = []
        for i in range(self.n):
            visited.append(False)
        
        for i in range(self.n):
            if visited[i] == False:
                temp = []
                cc.append(self.DFSUtil(i, visited, temp))
        
        return cc
    


    def isCyclicUtil(self, n, stack, visited):
        visited[n] = True
        stack[n] = True
        for i in range(self.n):
            if visited[i] == False:
                if self.isCyclingUtil(i, stack, visited) == True:
                
                    return True
            elif stack[i] == True:

                return True    
        stack[n] = False
        
        return False

    def checking(self):
        visited = [False] * (self.n + 1)
        stack = [False] * (self.n + 1)
        for i in range(self.n):
            if visited[i] == False:
                if self.isCyclicUtil(i, visited, stack) == True:

                    return True
        
        return False   



g = graph(5)
g.Edge(1, 0)
g.Edge(0, 3)
g.Edge(2, 3)
g.Edge(1, 4)

print(g.connect_components())

if g.checking() == 1:
    print("The graph has a cycle.")

else:
    print("There is no cycle in your graph.")
    

            








