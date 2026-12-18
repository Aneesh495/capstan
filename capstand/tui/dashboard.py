"""
Capstan Terminal ASCII Live Dashboard.
Renders a sample operator view labeled with the local configuration.
"""

import time

def render_ascii_dashboard(node_id: str = "edge-node-01", cluster: str = "edge-mesh-alpha") -> str:
    timestamp = time.strftime("%Y-%m-%d %H:%M:%S UTC", time.gmtime())
    lines = [
        "+-----------------------------------------------------------------------------+",
        f"|  CAPSTAN EDGE CONTROL PLANE DASHBOARD           {timestamp}  |",
        "+-----------------------------------------------------------------------------+",
        f"| Node: {node_id:<20} Cluster: {cluster:<20} |",
        "+-----------------------------------------------------------------------------+",
        "| Example telemetry and consensus data (not live)                             |",
        "| [TELEMETRY METRICS]                                                         |",
        "|   eBPF Probes: ACTIVE (XDP Line-Rate, Tracepoint latency: 12 us)           |",
        "|   Sampling: 100 Hz | Drift Score: 0.00% [................] In-Sync          |",
        "|   Ring Buffer: 16384 slots (0.2% utilized, 0 drops)                         |",
        "+-----------------------------------------------------------------------------+",
        "| [RAFT CONSENSUS QUORUM]                                                     |",
        "|   Role: LEADER | Term: 3 | Commit Index: 142 | Quorum: 3/3 Healthy          |",
        "|   Peers:                                                                    |",
        "|     * sample-peer-01 (10.42.0.1:7000) [VOTER]                         |",
        "|     * sample-peer-02 (10.42.0.2:7000) [ONLINE] [VOTER] RTT: 1.2ms             |",
        "|     * sample-peer-03 (10.42.0.3:7000) [ONLINE] [VOTER] RTT: 1.5ms             |",
        "+-----------------------------------------------------------------------------+",
        "| [PUPPET CATALOG STATE GRAPH]                                                |",
        "|   Site Manifest: manifests/site.pp                                          |",
        "|   Active DAG: Directories -> Identity -> Security -> Wireguard -> Service  |",
        "|   Total Resources: 42 | In-Sync: 42 | Changed: 0 | Failed: 0                |",
        "|   Last Merkle Root: 19ae64474340b3f83102a49855c60c4dd4aa4c3a4f8c1ed3...     |",
        "+-----------------------------------------------------------------------------+",
    ]
    identity = f" Node: {node_id}   Cluster: {cluster}"
    if len(identity) > 76:
        identity_lines = [f" Node: {node_id}", f" Cluster: {cluster}"]
    else:
        identity_lines = [identity]
    lines[3:4] = [f"|{line}|" for line in identity_lines]
    width = max(77, *(len(line[1:-1].rstrip()) + 1
                      for line in lines if line.startswith("|")))
    border = "+" + "-" * width + "+"
    return "\n".join(border if line.startswith("+")
                     else "|" + line[1:-1].rstrip().ljust(width) + "|"
                     for line in lines)

def run_tui(once: bool = True, *, node_id: str = "edge-node-01", cluster: str = "edge-mesh-alpha"):
    out = render_ascii_dashboard(node_id=node_id, cluster=cluster)
    print(out)
    return 0
