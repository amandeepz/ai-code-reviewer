
import pytest

from pydantic import ValidationError

from code_reviewer import detect_rule_based_issues
from review_schema import CodeReview
from rag import chunk_text


# =====================================================
# TEST 1: DIVISION BY ZERO DETECTION
# =====================================================

def test_detect_division_by_zero():

    code = """
    int main() {
        int a = 10;
        int b = 0;
        return a / b;
    }
    """

    issues = detect_rule_based_issues(code)

    assert any(
        "division by zero" in issue.lower()
        for issue in issues
    )


# =====================================================
# TEST 2: NORMAL DIVISION SHOULD NOT BE FLAGGED
# =====================================================

def test_normal_division():

    code = """
    int main() {
        int a = 10;
        int b = 2;
        return a / b;
    }
    """

    issues = detect_rule_based_issues(code)

    assert not any(
        "division by zero" in issue.lower()
        for issue in issues
    )


# =====================================================
# TEST 3: MISSING HEADER DETECTION
# =====================================================

def test_missing_stdio_header():

    code = """
    int main() {
        printf("Hello");
        return 0;
    }
    """

    issues = detect_rule_based_issues(code)

    assert any(
        "stdio.h" in issue
        for issue in issues
    )


# =====================================================
# TEST 4: EXISTING HEADER SHOULD NOT BE FLAGGED
# =====================================================

def test_stdio_header_present():

    code = """
    #include <stdio.h>

    int main() {
        printf("Hello");
        return 0;
    }
    """

    issues = detect_rule_based_issues(code)

    assert not any(
        "stdio.h" in issue
        for issue in issues
    )


# =====================================================
# TEST 5: VALID PYDANTIC RESPONSE
# =====================================================

def test_valid_code_review_schema():

    data = {
        "summary": "One logical issue found.",
        "issues": [
            {
                "category": "logical_error",
                "severity": "high",
                "description": "Division by zero",
                "evidence": "int b = 0;",
                "recommendation": "Validate b before division."
            }
        ]
    }

    review = CodeReview.model_validate(data)

    assert review.summary == "One logical issue found."
    assert len(review.issues) == 1
    assert review.issues[0].severity == "high"


# =====================================================
# TEST 6: INVALID SEVERITY SHOULD BE REJECTED
# =====================================================

def test_invalid_severity_rejected():

    data = {
        "summary": "One issue found.",
        "issues": [
            {
                "category": "logical_error",
                "severity": "very serious",
                "description": "Division by zero",
                "evidence": "int b = 0;",
                "recommendation": "Validate b."
            }
        ]
    }

    with pytest.raises(ValidationError):

        CodeReview.model_validate(data)


# =====================================================
# TEST 7: EMPTY ISSUE LIST IS VALID
# =====================================================

def test_empty_issue_list():

    data = {
        "summary": "No issues identified.",
        "issues": []
    }

    review = CodeReview.model_validate(data)

    assert review.issues == []


# =====================================================
# TEST 8: DOCUMENT CHUNKING
# =====================================================

def test_markdown_chunking():

    text = """
# Coding Guidelines

## 1. Input Validation

Always validate external input.

## 2. Division by Zero

Check whether the denominator is zero.
"""

    chunks = chunk_text(text)

    assert len(chunks) == 2

    assert "Input Validation" in chunks[0]
    assert "Always validate external input" in chunks[0]

    assert "Division by Zero" in chunks[1]
    assert "denominator is zero" in chunks[1]
