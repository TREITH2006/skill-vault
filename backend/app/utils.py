"""Utility functions"""

def get_pagination_params(skip: int = 0, limit: int = 10) -> tuple:
    """
    Get pagination parameters
    """
    return max(0, skip), min(limit, 100)
