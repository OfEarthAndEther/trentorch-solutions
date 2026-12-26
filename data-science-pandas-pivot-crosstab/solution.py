import pandas as pd


def revenue_pivot(df: pd.DataFrame) -> pd.DataFrame:
    """
    Regions down, quarters across, each cell the sum of `revenue` (0 when
    there is no row). Both axes sorted ascending.
    """
    grid = df.pivot_table(index="region", columns="quarter", values="revenue", aggfunc="sum", fill_value=0)
    return grid.sort_index(axis=0).sort_index(axis=1)


def add_totals(grid: pd.DataFrame) -> pd.DataFrame:
    """
    A new grid with a "Total" row (column sums) and a "Total" column (row sums),
    including the grand total in the corner. The input is not changed.
    """
    out = grid.copy()
    out["Total"] = out.sum(axis=1)
    out.loc["Total"] = out.sum(axis=0)
    return out


def count_table(df: pd.DataFrame, row: str, col: str) -> pd.DataFrame:
    """Counts of rows for every pair of values of `row` (down) and `col` (across)."""
    return pd.crosstab(df[row], df[col])


def row_percentages(table: pd.DataFrame) -> pd.DataFrame:
    """Each cell as a percentage of its row total (rows sum to 100); zero rows -> NaN."""
    totals = table.sum(axis=1).astype(float)
    totals = totals.where(totals!=0)
    return table.div(totals, axis=0)*100


def to_long(wide: pd.DataFrame, id_col: str, var_name: str, value_name: str) -> pd.DataFrame:
    """
    Melt all columns except id_col. Columns: id_col, var_name, value_name.
    Ordered by id (original row order) then original column order; fresh index.
    """
    order = {value:position for position, value in enumerate(wide[id_col])}
    long = wide.melt(id_vars=[id_col], var_name=var_name, value_name=value_name)
    long = long.sort_values(id_col, key=lambda s: s.map(order), kind="mergesort")
    return long.reset_index(drop=True)
