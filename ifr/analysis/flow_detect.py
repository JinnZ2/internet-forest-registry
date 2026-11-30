"""PR-1 analyzer: an edge is detected in a window if >= 1 of its packets was sampled.

Reads only observable files (graph.json, flows_W*_N*.csv) through open_observable.
"""
import csv

from ifr.observable import open_observable


def detected_edges(flows_csv):
    with open_observable(flows_csv) as f:
        return {row["edge_id"] for row in csv.DictReader(f) if int(row["sampled_packets"]) > 0}


def graph_edges(graph_json):
    import json
    with open_observable(graph_json) as f:
        return [e["id"] for e in json.load(f)["edges"]]
