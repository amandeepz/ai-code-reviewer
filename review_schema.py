
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


# ---------------- REVIEW ISSUE MODEL ----------------

class ReviewIssue(BaseModel):
    """
    Defines the structure of one code-review finding.
    """

    model_config = ConfigDict(extra="forbid")

    category: Literal[
        "logical_error",
        "security",
        "performance",
        "error_handling",
        "edge_case",
        "maintainability"
    ] = Field(
        description="Category of the identified code issue."
    )

    severity: Literal[
        "critical",
        "high",
        "medium",
        "low"
    ] = Field(
        description="Severity level of the issue."
    )

    description: str = Field(
        min_length=1,
        description="Clear explanation of the identified issue."
    )

    evidence: str = Field(
        min_length=1,
        description="Relevant source-code excerpt supporting the finding."
    )

    recommendation: str = Field(
        min_length=1,
        description="Actionable recommendation to fix the issue."
    )


# ---------------- COMPLETE CODE REVIEW MODEL ----------------

class CodeReview(BaseModel):
    """
    Defines the complete LLM code-review response.
    """

    model_config = ConfigDict(extra="forbid")

    summary: str = Field(
        min_length=1,
        description="A brief summary of the code review."
    )

    issues: list[ReviewIssue] = Field(
        description="List of actual issues found. Use an empty list if none."
    )
