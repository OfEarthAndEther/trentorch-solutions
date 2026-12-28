import pandas as pd


def parse_dates(s: pd.Series) -> pd.Series:
    """Parse 'YYYY-MM-DD' text to datetimes; anything invalid becomes NaT."""
    return pd.to_datetime(s, format="%Y-%m-%d", errors="coerce")


def calendar_features(dates: pd.Series) -> pd.DataFrame:
    """Columns year, month, dayofweek (Mon=0), is_weekend, with dates's index."""
    out = pd.DataFrame(index=dates.index)
    out["year"] = dates.dt.year.astype(int)
    out["month"] = dates.dt.month.astype(int)
    out["dayofweek"] = dates.dt.dayofweek.astype(int)
    out["is_weekend"] = out["dayofweek"] >= 5
    return out


def monthly_total(df: pd.DataFrame, date_col: str, value_col: str) -> pd.Series:
    """
    Sum of value_col per calendar month, indexed by month start, every month
    from first to last (empty months = 0), named value_col.
    """
    series = df.set_index(date_col)[value_col]
    return series.resample("MS").sum().rename(value_col)


def rolling_average(s: pd.Series, window: int) -> pd.Series:
    """Mean of each value and the window-1 before it; first window-1 are NaN."""
    return s.rolling(window).mean()


def days_between(start: pd.Series, end: pd.Series) -> pd.Series:
    """Whole days from start to end (integer Series, negative if end is earlier)."""
    return (end - start).dt.days.astype(int)
