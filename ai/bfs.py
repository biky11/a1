import matplotlib.pyplot as plt
import networkx as nx
import queue

node=input("enter node")
visit=set()

graph={'kankavli':['devgad','oros'],
       'devgad':['kankavli'],
       'oros':['kankavli','malvan','kudal'],
       'kudal':['malvan','oros','sawantwadi'],
       'malvan':['oros','kudal'],
       'sawantwadi':['kudal']}

def bfs(node):
    q=queue.Queue();
    q.put(node);

    while not q.empty():
        node=q.get();
        if node not in visit:
            print(node);
            visit.add(node);
            for ad in graph[node]:
                q.put(ad);



bfs(node);

g=nx.Graph()

for node in graph:
    for n in graph[node]:
        g.add_edge(node,n);

nx.draw(g,with_labels=True);
plt.show();

