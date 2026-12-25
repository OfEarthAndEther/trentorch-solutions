import pandas as pd


def group_summary(df: pd.DataFrame, key: str, value: str) -> pd.DataFrame:
    """
    One row per distinct key (sorted ascending), columns n, mean, median, max
    of `value` (missing ignored; n counts the known values).
    """
    out  = df.groupby(key)[value].agg(n="count", mean="mean", median="median", max="max")
    return out.sort_index()


def add_group_mean(df: pd.DataFrame, key: str, value: str) -> pd.DataFrame:
    """A copy of df plus the column "<value>_group_mean" (mean over the row's group)."""
    out = df.copy()
    out[f"{value}_group_mean"] = df.groupby(key)[value].transform("mean")
    return out


def zscore_within_group(df: pd.DataFrame, key: str, value: str) -> pd.Series:
    """
    (value - group mean) / group sample std, float Series with df's index.
    NaN for a missing value, a group of one, std 0, or a missing key.
    """
    grouped = df.groupby(key)[value]
    mean = grouped.transform("mean")
    std = grouped.transform("std")
    z = (df[value].astype(float) - mean) / std
    return z.where(std>0)

def top_n_per_group(df: pd.DataFrame, key: str, value: str, n: int) -> pd.DataFrame:
    """
    The n largest-`value` rows of each key (ties keep input order), ordered by
    key ascending then value descending. All columns, original index labels.
    """
    known = df.dropna(subset=[key, value])
    ordered = known.sort_values(value, ascending=False, kind="mergesort")
    picked = ordered.groupby(key, sort=False).head(n)
    return picked.sort_values(key, kind="mergesort")
