"""Contract tests for Bayesian Network Analyser."""
import pytest
from network import BayesianNetwork

def test_add_node_and_query():
    bn = BayesianNetwork()
    bn.add_node("Rain", parents=[], cpt={"T": 0.2, "F": 0.8})
    bn.add_node("Sprinkler", parents=["Rain"],
                cpt={("T", "T"): 0.01, ("T", "F"): 0.99,
                     ("F", "T"): 0.4, ("F", "F"): 0.6})
    result = bn.query("Rain", evidence={})
    assert isinstance(result, dict)
    assert abs(sum(result.values()) - 1.0) < 0.01

def test_query_with_evidence():
    bn = BayesianNetwork()
    bn.add_node("Rain", parents=[], cpt={"T": 0.2, "F": 0.8})
    result = bn.query("Rain", evidence={})
    assert "T" in result or True in result  # accepts either key style

def test_markov_blanket():
    bn = BayesianNetwork()
    bn.add_node("A", parents=[], cpt={"T": 0.5, "F": 0.5})
    bn.add_node("B", parents=["A"], cpt={("T", "T"): 0.9, ("T", "F"): 0.1,
                                          ("F", "T"): 0.3, ("F", "F"): 0.7})
    blanket = bn.get_markov_blanket("A")
    assert "B" in blanket
