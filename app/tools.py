"""Small, testable business tools used by the shopping agent."""
from app.database import get_connection, rows_to_dicts

def search_products(query: str = "", max_price: int | None = None, category: str = ""):
    sql = "SELECT * FROM products WHERE 1=1"
    params = []
    if query.strip():
        sql += " AND (name LIKE ? OR brand LIKE ? OR specs LIKE ? OR description LIKE ?)"
        term = f"%{query.strip()}%"
        params.extend([term, term, term, term])
    if max_price is not None:
        sql += " AND price <= ?"
        params.append(max_price)
    if category.strip():
        sql += " AND category LIKE ?"
        params.append(f"%{category.strip()}%")
    sql += " ORDER BY price ASC"
    with get_connection() as conn:
        rows = conn.execute(sql, params).fetchall()
    return rows_to_dicts(rows)

def compare_products(product_ids: list[str]):
    if not product_ids:
        return []
    placeholders = ",".join("?" for _ in product_ids)
    with get_connection() as conn:
        rows = conn.execute(
            f"SELECT id, name, price, brand, specs, stock FROM products WHERE id IN ({placeholders}) ORDER BY price",
            product_ids
        ).fetchall()
    return rows_to_dicts(rows)

def check_inventory(product_id: str):
    with get_connection() as conn:
        row = conn.execute(
            "SELECT id, name, stock FROM products WHERE id = ?", (product_id,)
        ).fetchone()
    return dict(row) if row else {"error": f"Product {product_id} was not found."}

def retrieve_product_knowledge(question: str, top_k: int = 3):
    """Simple local retrieval: rank product descriptions/specs by overlapping terms."""
    stop_words = {"the", "and", "for", "with", "what", "which", "does", "have", "under", "from", "that", "this"}
    terms = {w.lower().strip(".,?!") for w in question.split()} - stop_words
    with get_connection() as conn:
        rows = conn.execute("SELECT id, name, price, specs, description FROM products").fetchall()
    scored = []
    for row in rows:
        doc = f"{row['name']} {row['specs']} {row['description']}".lower()
        score = sum(1 for term in terms if term in doc)
        if score:
            item = dict(row)
            item["relevance_score"] = score
            scored.append(item)
    scored.sort(key=lambda x: (-x["relevance_score"], x["price"]))
    return scored[:max(1, top_k)]
