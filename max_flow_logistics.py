import networkx as nx
import matplotlib.pyplot as plt
from colorama import init, Fore
from networkx.algorithms.flow import edmonds_karp

# --- Safe import for tabulate (fallback if missing) ---
try:
    from tabulate import tabulate
except ImportError:
    def tabulate(rows, headers=None, tablefmt=None):
        data = [list(headers)] + rows if headers else rows
        if not data:
            return ""
        widths = [max(len(str(x)) for x in col) for col in zip(*data)]
        def fmt_row(r):
            return " | ".join(str(x).ljust(w) for x, w in zip(r, widths))
        out = []
        if headers:
            out.append(fmt_row(headers))
            out.append("-+-".join("-"*w for w in widths))
        out += [fmt_row(r) for r in rows]
        return "\n".join(out)

init(autoreset=True)

def build_graph():
    """
    Build a directed graph modeling a logistics network with terminals, warehouses, and stores.
    Edge attribute 'capacity' denotes maximum units that can flow along that edge.
    """
    G = nx.DiGraph()

    edges = [
        ("Terminal 1", "Warehouse 1", 25),
        ("Terminal 1", "Warehouse 2", 20),
        ("Terminal 1", "Warehouse 3", 15),

        ("Terminal 2", "Warehouse 3", 15),
        ("Terminal 2", "Warehouse 4", 30),
        ("Terminal 2", "Warehouse 2", 10),

        ("Warehouse 1", "Store 1", 15),
        ("Warehouse 1", "Store 2", 10),
        ("Warehouse 1", "Store 3", 20),

        ("Warehouse 2", "Store 4", 15),
        ("Warehouse 2", "Store 5", 10),
        ("Warehouse 2", "Store 6", 25),

        ("Warehouse 3", "Store 7", 20),
        ("Warehouse 3", "Store 8", 15),
        ("Warehouse 3", "Store 9", 10),

        ("Warehouse 4", "Store 10", 20),
        ("Warehouse 4", "Store 11", 10),
        ("Warehouse 4", "Store 12", 15),
        ("Warehouse 4", "Store 13", 5),
        ("Warehouse 4", "Store 14", 10),
    ]

    for u, v, cap in edges:
        G.add_edge(u, v, capacity=cap)

    return G

def add_super_source_sink(G, terminals, stores, big_cap=10**9):
    """
    Add a super source 'S' connected to all terminals and a super sink 'T' connected from all stores.
    big_cap is a practical 'infinite' capacity.
    Returns a new graph H and the names of super nodes (S, T).
    """
    H = G.copy()
    S, T = "_SUPER_SOURCE_", "_SUPER_SINK_"

    for t in terminals:
        H.add_edge(S, t, capacity=big_cap)
    for s in stores:
        H.add_edge(s, T, capacity=big_cap)

    return H, S, T

def visualize_graph(G, terminals, warehouses, stores):
    """
    Visualize the graph in layers (0=Terminals, 1=Warehouses, 2=Stores)
    using NetworkX multipartite_layout, which requires a 'subset' node attribute.
    """
    # Assign subset per node
    layer_attr = {}
    for n in terminals:
        layer_attr[n] = 0
    for n in warehouses:
        layer_attr[n] = 1
    for n in stores:
        layer_attr[n] = 2
    nx.set_node_attributes(G, layer_attr, "subset")

    # Compute layout using the 'subset' attribute
    pos = nx.multipartite_layout(G, subset_key="subset")

    plt.figure(figsize=(12, 7))
    node_colors = []
    for n in G.nodes():
        if n in terminals: node_colors.append("#c7f0ff")
        elif n in warehouses: node_colors.append("#e8ffd5")
        elif n in stores: node_colors.append("#ffeacc")
        else: node_colors.append("#dddddd")

    nx.draw(
        G, pos,
        with_labels=True,
        node_size=2600,
        node_color=node_colors,
        font_size=9,
        arrows=True,
        arrowstyle='-|>',
        width=1.2
    )
    edge_labels = nx.get_edge_attributes(G, "capacity")
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=8)
    plt.title("Logistics Network (capacities on edges)")
    plt.tight_layout()
    plt.show()

def terminal_store_flows(G, terminals, stores, flow_dict):
    """
    Decompose positive-flow edges into Terminal->...->Store paths
    and aggregate per (Terminal, Store). Greedy path extraction is
    sufficient for reporting final delivered volumes.
    """
    # Build a subgraph with only edges that carry positive flow
    F = nx.DiGraph()
    for u, v in G.edges():
        f = flow_dict.get(u, {}).get(v, 0)
        if f > 0:
            F.add_edge(u, v, flow=f)

    def push_once(t):
        """
        Try to route some flow from terminal t to any store s along any available path.
        Handles cases where nodes are absent or unreachable.
        """
        if t not in F:
            return None, 0
        for s in stores:
            if s not in F:
                continue
            try:
                path = nx.shortest_path(F, t, s)
            except (nx.NetworkXNoPath, nx.NodeNotFound):
                continue  # try next store
            # Bottleneck on this path
            bottleneck = min(F[u][v]['flow'] for u, v in zip(path, path[1:]))
            # Reduce along the path
            for u, v in zip(path, path[1:]):
                F[u][v]['flow'] -= bottleneck
                if F[u][v]['flow'] == 0:
                    F.remove_edge(u, v)
            return s, bottleneck
        return None, 0

    result = {(t, s): 0 for t in terminals for s in stores}
    # Keep extracting paths while possible
    active = True
    while active:
        active = False
        for t in terminals:
            while True:
                s, pushed = push_once(t)
                if pushed == 0:
                    break
                result[(t, s)] += pushed
                active = True

    # Return only positive entries
    return [(t, s, f) for (t, s), f in result.items() if f > 0]

def main():
    """
    Build the graph, compute a single max-flow using Edmonds–Karp
    on a super-source/super-sink network, print flow summaries,
    and visualize the network.
    """
    G = build_graph()

    # Define layers (names must match graph)
    terminals = ["Terminal 1", "Terminal 2"]
    warehouses = sorted({n for n in G.nodes() if n.startswith("Warehouse")})
    stores = sorted({n for n in G.nodes() if n.startswith("Store")})

    # Build augmented graph with super source/sink
    H, S, T = add_super_source_sink(G, terminals, stores)

    # Single max-flow over the whole network (explicit Edmonds–Karp)
    max_flow_value, flow_dict = nx.maximum_flow(H, S, T, flow_func=edmonds_karp)
    print(Fore.GREEN + f"\nMaximum network flow (all terminals → all stores): {max_flow_value}")

    # Flow per original edge (ignore super nodes)
    table_edges = []
    for u, v, data in G.edges(data=True):
        flow_uv = flow_dict.get(u, {}).get(v, 0)
        if flow_uv > 0:
            table_edges.append([u, v, data["capacity"], flow_uv])

    print(Fore.CYAN + "\nFlow distribution per edge (only positive flows):")
    print(tabulate(table_edges, headers=["From", "To", "Capacity", "Flow"], tablefmt="grid"))

    # Total inflow per store
    store_rows = []
    for s in stores:
        inflow = sum(flow_dict.get(u, {}).get(s, 0) for u in G.predecessors(s))
        if inflow > 0:
            store_rows.append([s, inflow])
    print(Fore.CYAN + "\nTotal inflow per store:")
    print(tabulate(store_rows, headers=["Store", "Flow received"], tablefmt="grid"))

    # REQUIRED: Terminal → Store aggregated table
    ts_rows = terminal_store_flows(G, terminals, stores, flow_dict)
    print(Fore.CYAN + "\nTerminal → Store flow table:")
    print(tabulate(ts_rows, headers=["Terminal", "Store", "Actual Flow (units)"], tablefmt="grid"))

    # Visualize original graph (without super nodes)
    visualize_graph(G, terminals, warehouses, stores)

if __name__ == "__main__":
    main()
