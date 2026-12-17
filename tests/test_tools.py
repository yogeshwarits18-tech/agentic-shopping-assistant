import pytest
from app.database import init_db
from app.tools import search_products, check_inventory, retrieve_product_knowledge

@pytest.fixture(autouse=True)
def setup_database():
    init_db()

def test_budget_search_returns_only_products_within_budget():
    products = search_products(query="laptop", max_price=60000, category="Laptop")
    assert products
    assert all(p["price"] <= 60000 for p in products)

def test_inventory_known_product():
    result = check_inventory("P001")
    assert result["stock"] == 8

def test_inventory_unknown_product():
    assert "error" in check_inventory("UNKNOWN")

def test_knowledge_retrieval_finds_ram_information():
    results = retrieve_product_knowledge("Which laptop has 16GB RAM?")
    assert results
    assert any("16GB" in p["specs"] for p in results)
