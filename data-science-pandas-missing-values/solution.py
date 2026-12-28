import pandas as pd


def missing_report(df: pd.DataFrame) -> pd.DataFrame:
    """
    Only columns with missing values; columns n_missing (int) and pct (rounded
    to 1 decimal). Ordered by n_missing descending, ties by column name.
    """
    counts = df.isna().sum()
    counts = counts[counts>0]
    out = pd.DataFrame(
        {
            "n_missing": counts.astype(int),
            "pct": (100.0*counts/len(df)).round(1),
        }
    )
    out = out.sort_index()
    return out.sort_values("n_missing", ascending=False, kind="mergesort")


def fill_group_median(df: pd.DataFrame, key: str, column: str) -> pd.Series:
    """
    df[column] with each missing value replaced by the median of the known
    values in its group; whole-column median if the group has none or the key
    is missing. Float Series with df's index.
    """
    values = df[column].astype(float)
    group_median = values.groupby(df[key]).transform("median")
    return values.fillna(group_median).fillna(values.median())


def forward_fill_limit(s: pd.Series, limit: int) -> pd.Series:
    """Carry the last known value forward into at most `limit` missing positions."""
    return s.ffill(limit=limit)


def drop_sparse_columns(df: pd.DataFrame, max_missing_fraction: float) -> pd.DataFrame:
    """Drop columns whose missing fraction is greater than max_missing_fraction."""
    keep = df.columns[df.isna().mean() <= max_missing_fraction]
    return df[keep]


def fill_with_indicator(df: pd.DataFrame, column: str) -> pd.DataFrame:
    """
    A copy with `column` filled by its median and a new boolean column
    "<column>_was_missing" (last) marking the filled rows.
    """
    out = df.copy()
    out[column  + "_was_missing"] = df[column].isna()
    out[column] = df[column].fillna(df[column].median())
    return out
