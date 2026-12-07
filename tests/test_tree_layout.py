"""Tests for syntax-tree widths used by the GUI layout."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from gui.tree_layout import H_GAP, NODE_W, sibling_chain_width, subtree_width
from tiny_parser.syntax_tree import Node


def test_leaf_width_is_node_width():
    leaf = Node("leaf")

    assert subtree_width(leaf) == NODE_W


def test_subtree_width_uses_widest_of_node_or_children():
    parent = Node("parent", children=[Node("first"), Node("second")])

    assert subtree_width(parent) == max(NODE_W, 2 * NODE_W + H_GAP)


def test_subtree_width_includes_child_sibling_chain_but_not_own_sibling():
    first_statement = Node("first")
    first_statement.sibling = Node("second")
    parent = Node("parent", children=[first_statement])
    parent.sibling = Node("outside sibling")

    assert subtree_width(parent) == max(NODE_W, 2 * NODE_W + H_GAP)


def test_nested_child_width_includes_its_descendants_and_siblings():
    nested_parent = Node("nested", children=[Node("left"), Node("right")])
    nested_parent.sibling = Node("next statement")
    parent = Node("parent", children=[nested_parent])
    nested_width = max(NODE_W, 2 * NODE_W + H_GAP)

    assert subtree_width(parent) == nested_width + H_GAP + NODE_W


def test_sibling_chain_width_is_zero_for_none():
    assert sibling_chain_width(None) == 0


def test_sibling_chain_width_includes_gap_between_siblings():
    first = Node("first")
    first.sibling = Node("second")

    assert sibling_chain_width(first) == 2 * NODE_W + 2 * H_GAP
