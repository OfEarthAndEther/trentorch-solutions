import numpy as np


def contingency_table(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """
    a, b: 1D arrays of hashable labels, same length

    Returns:
        An int 2D array: rows are the sorted unique labels of a, columns
        the sorted unique labels of b, and entry (i, j) counts the rows
        where a is the i-th label and b is the j-th.
    """
    a_labels, a_idx = np.unique(a, return_inverse=True)   # sorted labels + row index of each item
    b_labels, b_idx = np.unique(b, return_inverse=True)   # same for columns
    table = np.zeros((len(a_labels), len(b_labels)), dtype=int)
    np.add.at(table, (a_idx, b_idx), 1)                   # add 1 for every (row, col) pair
    return table


def expected_counts(table: np.ndarray) -> np.ndarray:
    """
    Returns a float array of the same shape as table with entry (i, j)
    equal to row_total_i * column_total_j / grand_total.
    """
    total = table.sum()
    if total == 0:
        return np.zeros(table.shape, dtype=float)
    return np.outer(table.sum(axis=1), table.sum(axis=0)) / total


def chi_square_statistic(table: np.ndarray) -> float:
    """
    Returns the sum over cells of (observed - expected) ** 2 / expected,
    skipping cells whose expected count is 0.
    """
    expected = expected_counts(table)
    mask = expected > 0                                   # avoid dividing by 0
    diff = table[mask] - expected[mask]
    return float(np.sum(diff ** 2 / expected[mask]))


def cramers_v(table: np.ndarray) -> float:
    """
    Returns sqrt(chi2 / (n * min(r - 1, c - 1))) for a table with r rows,
    c columns and grand total n. Returns 0.0 when min(r - 1, c - 1) is 0
    or n is 0.
    """
    n = table.sum()
    k = min(table.shape[0] - 1, table.shape[1] - 1)
    if n == 0 or k == 0:
        return 0.0
    return float(np.sqrt(chi_square_statistic(table) / (n * k)))
