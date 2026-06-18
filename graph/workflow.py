from langgraph.graph import StateGraph

from models.state import ReviewState

from agents.fetch_pr_agent import fetch_pr_agent
from agents.language_detection_agent import (
    language_detection_agent
)
from agents.analyzer_manager_agent import (
    analyzer_manager_agent
)
from agents.risk_scoring_agent import (
    risk_scoring_agent
)
from agents.llm_review_agent import (
    llm_review_agent
)
from agents.line_comment_agent import (
    line_comment_agent
)


def build_graph():

    workflow = StateGraph(ReviewState)

    workflow.add_node(
        "fetch_pr_agent",
        fetch_pr_agent
    )

    workflow.add_node(
        "language_detection_agent",
        language_detection_agent
    )

    workflow.add_node(
        "analyzer_manager_agent",
        analyzer_manager_agent
    )

    workflow.add_node(
        "risk_scoring_agent",
        risk_scoring_agent
    )

    workflow.add_node(
        "llm_review_agent",
        llm_review_agent
    )

    workflow.add_node(
        "line_comment_agent",
        line_comment_agent
    )

    workflow.set_entry_point(
        "fetch_pr_agent"
    )

    workflow.add_edge(
        "fetch_pr_agent",
        "language_detection_agent"
    )

    workflow.add_edge(
        "language_detection_agent",
        "analyzer_manager_agent"
    )

    workflow.add_edge(
        "analyzer_manager_agent",
        "risk_scoring_agent"
    )

    workflow.add_edge(
        "risk_scoring_agent",
        "llm_review_agent"
    )

    workflow.add_edge(
        "llm_review_agent",
        "line_comment_agent"
    )

    workflow.set_finish_point(
        "line_comment_agent"
    )

    return workflow.compile()