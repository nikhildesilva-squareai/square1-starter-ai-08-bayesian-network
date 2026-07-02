"""Bayesian network construction and inference."""

from typing import Dict, List, Tuple, Optional


class BayesianNetwork:
    """A Bayesian network for probabilistic reasoning."""

    def __init__(self):
        """Initialise an empty Bayesian network."""
        raise NotImplementedError("TODO: implement BayesianNetwork.__init__")

    def add_node(self, name: str, parents: List[str], cpt: Dict) -> None:
        """Add a node with its conditional probability table.

        Args:
            name: Node name.
            parents: List of parent node names.
            cpt: Conditional probability table as a dict.
        """
        raise NotImplementedError("TODO: implement add_node")

    def query(self, target: str, evidence: Dict[str, str]) -> Dict[str, float]:
        """Compute posterior probability of target given evidence.

        Args:
            target: Name of the query variable.
            evidence: Dict of {variable: observed_value}.

        Returns:
            Dict mapping target values to posterior probabilities.
        """
        raise NotImplementedError("TODO: implement query")

    def get_markov_blanket(self, node: str) -> List[str]:
        """Return the Markov blanket of a node.

        Args:
            node: Node name.

        Returns:
            List of node names in the Markov blanket.
        """
        raise NotImplementedError("TODO: implement get_markov_blanket")
