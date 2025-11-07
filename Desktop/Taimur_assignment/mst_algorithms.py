import networkx as nx
import matplotlib.pyplot as plt
import heapq

class MST:
    def __init__(self):
        self.graph = None
        self.mst_edges = []
        
    def create_graph(self, nodes=7, edges=None):
        self.graph = nx.Graph()
        
        if edges is None:
            edges = [
                (0, 1, 2), (0, 3, 6), (1, 2, 3), (1, 3, 8),
                (1, 4, 5), (2, 4, 7), (3, 4, 9), (3, 5, 11),
                (4, 5, 4), (4, 6, 8), (5, 6, 10)
            ]
        
        for edge in edges:
            if len(edge) == 3:
                self.graph.add_edge(edge[0], edge[1], weight=edge[2])
            else:
                self.graph.add_edge(edge[0], edge[1], weight=1)
        
        return self.graph
    
    def prims_algorithm(self):
        if not self.graph:
            return None
        
        mst_edges = []
        visited = set()
        min_heap = []
        
        start_node = list(self.graph.nodes())[0]
        visited.add(start_node)
        
        for neighbor in self.graph[start_node]:
            weight = self.graph[start_node][neighbor]['weight']
            heapq.heappush(min_heap, (weight, start_node, neighbor))
        
        print("Prim's Algorithm Step-by-Step:")
        step = 1
        
        while min_heap and len(visited) < len(self.graph.nodes()):
            weight, u, v = heapq.heappop(min_heap)
            
            if v in visited:
                continue
            
            mst_edges.append((u, v, weight))
            visited.add(v)
            
            print(f"Step {step}: Added edge ({u}, {v}) with weight {weight}")
            step += 1
            
            for neighbor in self.graph[v]:
                if neighbor not in visited:
                    edge_weight = self.graph[v][neighbor]['weight']
                    heapq.heappush(min_heap, (edge_weight, v, neighbor))
        
        self.mst_edges = mst_edges
        return mst_edges
    
    def kruskals_algorithm(self):
        if not self.graph:
            return None
        
        class UnionFind:
            def __init__(self, n):
                self.parent = list(range(n))
                self.rank = [0] * n
            
            def find(self, x):
                if self.parent[x] != x:
                    self.parent[x] = self.find(self.parent[x])
                return self.parent[x]
            
            def union(self, x, y):
                px, py = self.find(x), self.find(y)
                if px == py:
                    return False
                if self.rank[px] < self.rank[py]:
                    px, py = py, px
                self.parent[py] = px
                if self.rank[px] == self.rank[py]:
                    self.rank[px] += 1
                return True
        
        edges = []
        for u, v, data in self.graph.edges(data=True):
            edges.append((data['weight'], u, v))
        edges.sort()
        
        node_list = list(self.graph.nodes())
        node_to_idx = {node: i for i, node in enumerate(node_list)}
        uf = UnionFind(len(node_list))
        
        mst_edges = []
        
        print("Kruskal's Algorithm Step-by-Step:")
        step = 1
        
        for weight, u, v in edges:
            u_idx = node_to_idx[u]
            v_idx = node_to_idx[v]
            
            if uf.union(u_idx, v_idx):
                mst_edges.append((u, v, weight))
                print(f"Step {step}: Added edge ({u}, {v}) with weight {weight}")
                step += 1
                
                if len(mst_edges) == len(self.graph.nodes()) - 1:
                    break
        
        self.mst_edges = mst_edges
        return mst_edges
    
    def visualize_graph_and_mst(self, title="Graph and MST"):
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
        
        pos = nx.spring_layout(self.graph, seed=42)
        
        ax1.set_title("Original Graph", fontsize=14, fontweight='bold')
        nx.draw_networkx_nodes(self.graph, pos, ax=ax1, node_color='lightblue', 
                              node_size=500)
        nx.draw_networkx_labels(self.graph, pos, ax=ax1)
        nx.draw_networkx_edges(self.graph, pos, ax=ax1, width=2, alpha=0.5)
        edge_labels = nx.get_edge_attributes(self.graph, 'weight')
        nx.draw_networkx_edge_labels(self.graph, pos, edge_labels, ax=ax1)
        ax1.axis('off')
        
        ax2.set_title("Minimum Spanning Tree", fontsize=14, fontweight='bold')
        mst_graph = nx.Graph()
        total_weight = 0
        for u, v, w in self.mst_edges:
            mst_graph.add_edge(u, v, weight=w)
            total_weight += w
        
        nx.draw_networkx_nodes(mst_graph, pos, ax=ax2, node_color='lightgreen', 
                              node_size=500)
        nx.draw_networkx_labels(mst_graph, pos, ax=ax2)
        nx.draw_networkx_edges(mst_graph, pos, ax=ax2, width=3, edge_color='green')
        edge_labels = nx.get_edge_attributes(mst_graph, 'weight')
        nx.draw_networkx_edge_labels(mst_graph, pos, edge_labels, ax=ax2)
        ax2.axis('off')
        
        plt.suptitle(f"{title} - Total MST Weight: {total_weight}", 
                    fontsize=16, fontweight='bold')
        plt.tight_layout()
        plt.show()
        
        return fig

def test_mst_algorithms():
    print("=" * 50)
    print("Graph 1: 7 nodes, 11 edges")
    print("=" * 50)
    mst1 = MST()
    mst1.create_graph()
    
    print("\nUsing Prim's Algorithm:")
    mst1.prims_algorithm()
    mst1.visualize_graph_and_mst("Graph 1 - Prim's Algorithm")
    
    print("\n" + "=" * 50)
    print("Graph 2: 5 nodes, 8 edges")
    print("=" * 50)
    mst2 = MST()
    edges2 = [
        (0, 1, 4), (0, 2, 3), (1, 2, 2), (1, 3, 5),
        (2, 3, 6), (2, 4, 1), (3, 4, 7), (0, 4, 8)
    ]
    mst2.create_graph(nodes=5, edges=edges2)
    
    print("\nUsing Kruskal's Algorithm:")
    mst2.kruskals_algorithm()
    mst2.visualize_graph_and_mst("Graph 2 - Kruskal's Algorithm")
    
    print("\n" + "=" * 50)
    print("Graph 3: 6 nodes, 9 edges")
    print("=" * 50)
    mst3 = MST()
    edges3 = [
        (0, 1, 2), (0, 2, 4), (1, 2, 1), (1, 3, 7),
        (2, 3, 3), (2, 4, 5), (3, 4, 2), (3, 5, 6),
        (4, 5, 4)
    ]
    mst3.create_graph(nodes=6, edges=edges3)
    
    print("\nUsing Prim's Algorithm:")
    mst3.prims_algorithm()
    mst3.visualize_graph_and_mst("Graph 3 - Prim's Algorithm")

if __name__ == "__main__":
    test_mst_algorithms()
