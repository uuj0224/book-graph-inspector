"""Inspect the first graph in a DGL graph file."""

import argparse
from contextlib import chdir
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description="查看 DGL 图结构和节点特征。")
    parser.add_argument(
        "graph",
        nargs="?",
        type=Path,
        default=Path("Children.pt"),
        help="DGL 图文件路径，默认读取当前目录的 Children.pt",
    )
    args = parser.parse_args()
    if not args.graph.is_file():
        parser.error(f"找不到图文件：{args.graph}")

    import dgl

    # DGL 1.1 on Windows cannot open absolute paths with a non-ASCII directory.
    with chdir(args.graph.parent):
        graphs, _ = dgl.load_graphs(args.graph.name, [0])
    graph = graphs[0]
    print(graph)
    for node_type in graph.ntypes:
        features = graph.nodes[node_type].data
        prefix = f"{node_type}: " if len(graph.ntypes) > 1 else ""
        if "feat" in features:
            print(f"{prefix}节点特征 feat 的形状：{tuple(features['feat'].shape)}")
        else:
            print(f"{prefix}图中没有节点特征字段 feat")


if __name__ == "__main__":
    main()
