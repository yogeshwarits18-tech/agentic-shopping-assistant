"""Agent orchestration: LLM tool-calling when configured, deterministic demo otherwise."""
import json
import os
import re
from app.tools import search_products, compare_products, check_inventory, retrieve_product_knowledge


def _local_agent(message: str):
    """Local agent: identifies intent and routes to the correct business tools."""
    text = message.lower()

    # Step 1: Extract the user's budget
    budget_match = re.search(
        r"(?:under|below|less than|within|budget(?: of)?)\s*[₹rs.]*\s*([\d,]+)",
        text
    )
    budget = (
        int(budget_match.group(1).replace(",", ""))
        if budget_match else None
    )

    # Step 2: Load catalogue to identify exact product names
    catalogue = search_products()

    matched_products = [
        p for p in catalogue
        if p["name"].lower() in text
    ]

    # Step 3: Handle comparison requests
    if any(word in text for word in ["compare", "comparison"]):

        if len(matched_products) < 2:
            return {
                "answer": "Please mention at least two exact product names from our catalogue.",
                "tools_used": ["search_products"],
                "data": matched_products
            }

        product_ids = [p["id"] for p in matched_products]

        compared = compare_products(product_ids)

        return {
            "answer": _format_products(
                compared,
                "Here are the requested products for comparison."
            ),
            "tools_used": ["search_products", "compare_products"],
            "data": compared
        }

    # Step 4: Handle inventory requests
    if any(word in text for word in [
        "stock", "available", "availability", "inventory"
    ]):

        if not matched_products:
            return {
                "answer": "I couldn't identify that exact product. Please enter its catalogue name.",
                "tools_used": ["search_products"],
                "data": []
            }

        product = matched_products[0]
        inventory = check_inventory(product["id"])

        return {
            "answer": (
                f"{inventory['name']} has "
                f"{inventory['stock']} unit(s) in stock."
            ),
            "tools_used": ["search_products", "check_inventory"],
            "data": inventory
        }

    # Step 5: Handle product knowledge questions
    if any(word in text for word in [
        "why", "specification", "specs", "ram",
        "ssd", "battery", "display"
    ]):
        docs = retrieve_product_knowledge(message)

        answer = (
            "Product information retrieved from the local catalogue:\n"
            + "\n".join(
                f"- {p['name']}: {p['description']} "
                f"(₹{p['price']:,})"
                for p in docs
            )
            if docs else
            "I couldn't find matching product information."
        )

        return {
            "answer": answer,
            "tools_used": ["retrieve_product_knowledge"],
            "data": docs
        }

    # Step 6: Identify product category
    category = ""

    if "smartphone" in text or "mobile phone" in text:
        category = "Smartphone"
    elif "laptop" in text or "notebook" in text:
        category = "Laptop"
    elif "tablet" in text:
        category = "Tablet"
    elif "headphone" in text or "earphone" in text:
        category = "Headphones"
    elif "keyboard" in text:
        category = "Keyboard"

    # Step 7: Search using category and budget
    products = search_products(
        query="",
        max_price=budget,
        category=category
    )

    if not products:
        return {
            "answer": (
                f"I couldn't find any {category or 'products'} "
                "matching your requirements in the current catalogue."
            ),
            "tools_used": ["search_products"],
            "data": []
        }

    return {
        "answer": _format_products(
            products[:5],
            "I searched the catalogue. Here are matching options."
        ),
        "tools_used": ["search_products"],
        "data": products[:5]
    }


def _format_products(products, intro):
    if not products:
        return intro + " I couldn't find matching products. Try changing the budget or search term."
    lines = [intro]
    for p in products:
        lines.append(f"- {p['name']} ({p['id']}): ₹{p['price']:,}; {p['specs']}; stock: {p['stock']}")
    return "\n".join(lines)

def _run_openai_agent(message: str):
    from openai import OpenAI
    client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
    model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    tool_specs = [
        {"type":"function","function":{"name":"search_products","description":"Search the product catalogue by keywords, maximum price and category.",
         "parameters":{"type":"object","properties":{"query":{"type":"string"},"max_price":{"type":"integer"},"category":{"type":"string"}},
         "required":[]}}},
        {"type":"function","function":{"name":"compare_products","description":"Compare products by their product IDs.",
         "parameters":{"type":"object","properties":{"product_ids":{"type":"array","items":{"type":"string"}}},"required":["product_ids"]}}},
        {"type":"function","function":{"name":"check_inventory","description":"Check stock for one product ID.",
         "parameters":{"type":"object","properties":{"product_id":{"type":"string"}},"required":["product_id"]}}},
        {"type":"function","function":{"name":"retrieve_product_knowledge","description":"Retrieve catalogue descriptions/specifications to answer product questions.",
         "parameters":{"type":"object","properties":{"question":{"type":"string"},"top_k":{"type":"integer"}},"required":["question"]}}}
    ]
    dispatch = {
        "search_products": search_products,
        "compare_products": compare_products,
        "check_inventory": check_inventory,
        "retrieve_product_knowledge": retrieve_product_knowledge
    }
    messages = [
        {"role":"system","content":(
            "You are a careful shopping assistant. Use tools to retrieve catalogue facts. "
            "Never invent prices, stock, or specifications. Only recommend products in the returned data. "
            "Do not place orders or collect payment details. Explain trade-offs clearly."
        )},
        {"role":"user","content":message}
    ]
    used = []
    for _ in range(5):
        response = client.chat.completions.create(model=model, messages=messages, tools=tool_specs, tool_choice="auto")
        assistant_message = response.choices[0].message
        messages.append(assistant_message.model_dump(exclude_none=True))
        if not assistant_message.tool_calls:
            return {"answer": assistant_message.content or "I couldn't generate an answer.",
                    "tools_used": used, "data": []}
        for call in assistant_message.tool_calls:
            name = call.function.name
            args = json.loads(call.function.arguments or "{}")
            if name not in dispatch:
                result = {"error":"Unknown tool"}
            else:
                result = dispatch[name](**args)
                used.append(name)
            messages.append({"role":"tool","tool_call_id":call.id,"content":json.dumps(result, default=str)})
    return {"answer":"I reached the tool-call limit. Please narrow your request.",
            "tools_used":used,"data":[]}

def ask_agent(message: str):
    if os.getenv("OPENAI_API_KEY"):
        try:
            return _run_openai_agent(message)
        except Exception as exc:
            # Keep the app usable in a demo if the remote model is unavailable.
            result = _local_agent(message)
            result["notice"] = f"LLM unavailable; used local demo mode ({type(exc).__name__})."
            return result
    return _local_agent(message)
