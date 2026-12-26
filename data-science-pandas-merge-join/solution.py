import pandas as pd


def orders_with_customers(customers: pd.DataFrame, orders: pd.DataFrame) -> pd.DataFrame:
    """
    Inner join on orders.customer_id == customers.id. Columns: order_id,
    customer_id, name, amount. Sorted by order_id, fresh 0..n-1 index.
    """
    # method 1
    # joined = customers.merge(orders, left_on="id", right_on="customer_id", how="inner")
    # method 2
    joined = orders.merge(customers, left_on="customer_id", right_on="id", how="inner")
    out = joined[["order_id", "customer_id", "name", "amount"]]
    return out.sort_values("order_id", kind="mergesort").reset_index(drop=True)


def customer_totals(customers: pd.DataFrame, orders: pd.DataFrame) -> pd.DataFrame:
    """
    One row per customer: id, name, n_orders (int), total (sum of amount).
    No orders -> n_orders 0, total 0.0. Sorted by id, fresh index.
    """
    per_customer = (
        orders.groupby("customer_id")["amount"].agg(n_orders="count", total="sum").reset_index()
    )
    out = customers[["id", "name"]].merge(per_customer, left_on="id", right_on="customer_id", how = "left")
    out["n_orders"] = out["n_orders"].fillna(0).astype(int)
    out["total"] = out["total"].fillna(0.0).astype(float)
    out = out[["id", "name", "n_orders", "total"]]
    return out.sort_values("id", kind="mergesort").reset_index(drop=True)
    
    # per_customer = (
    #     orders.groupby("customer_id")["amount"].agg(n_orders="count", total="sum").reset_index()
    # )
    # out = customers[["id", "name"]].merge(per_customer, left_on="id", right_on = "customer_id", how="left")
    # out["n_orders"] = out["n_orders"].fillna(0).astype(int)
    # out["total"] = out["total"].fillna(0.0).astype(float)
    # out = out[["id", "name", "n_orders", "total"]]
    # return out.sort_values("id", kind="mergesort").reset_index(drop=True)


def customers_without_orders(customers: pd.DataFrame, orders: pd.DataFrame) -> pd.DataFrame:
    """Rows of customers whose id appears in no order, original order, fresh index."""
    return customers[~customers["id"].isin(orders["customer_id"])].reset_index(drop=True)
    # return customers[~customers["id"].isin(orders["customer_id"])].reset_index(drop=True)


def safe_merge(left: pd.DataFrame, right: pd.DataFrame, key: str) -> pd.DataFrame:
    """
    Left join on `key`, keeping left's row order, fresh index. Raises
    ValueError if `right` repeats a key value.
    """
    return left.merge(right, on=key, how="left", validate="m:1").reset_index(drop=True)
    # return left.merge(right, on=key, how="left", validate="m:1").reset_index(drop=True)
