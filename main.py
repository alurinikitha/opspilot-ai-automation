"""OpsPilot - AI-powered business operations automation (core demo).

A small, runnable FastAPI service that shows the core idea from the resume:
customer enquiries -> product lookup -> quotation -> human approval.
It uses rule-based intent detection so it runs without any API key.
An LLM (OpenAI API) can replace `detect_intent` later.
"""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="OpsPilot AI Automation")

# Demo inventory (in production this comes from MySQL via REST APIs)
PRODUCTS = {
    "laptop": {"name": "Laptop", "price": 55000, "stock": 12},
    "phone": {"name": "Phone", "price": 25000, "stock": 30},
    "headphones": {"name": "Headphones", "price": 3000, "stock": 100},
}


class Enquiry(BaseModel):
    customer: str
    message: str
    quantity: int = 1


def detect_intent(message: str) -> str:
    """Very small intent detector. Replace with an LLM call in production."""
    text = message.lower()
    if any(word in text for word in ["price", "quote", "cost", "buy"]):
        return "quotation"
    if any(word in text for word in ["available", "stock"]):
        return "availability"
    return "general"


def find_product(message: str):
    text = message.lower()
    for key, product in PRODUCTS.items():
        if key in text:
            return product
    return None


@app.get("/health")
def health():
    return {"status": "ok", "service": "opspilot"}


@app.get("/products")
def list_products():
    return {"products": list(PRODUCTS.values())}


@app.post("/enquiry")
def handle_enquiry(enquiry: Enquiry):
    intent = detect_intent(enquiry.message)
    product = find_product(enquiry.message)
    if product is None:
        return {
            "customer": enquiry.customer,
            "intent": intent,
            "reply": "Please tell us which product you are looking for.",
            "needs_human_approval": False,
        }
    if enquiry.quantity > product["stock"]:
        raise HTTPException(status_code=400, detail="Requested quantity exceeds stock")

    total = product["price"] * enquiry.quantity
    return {
        "customer": enquiry.customer,
        "intent": intent,
        "product": product["name"],
        "quantity": enquiry.quantity,
        "unit_price": product["price"],
        "total": total,
        "reply": f"{product['name']} x{enquiry.quantity} = Rs.{total}. Shall we confirm?",
        # Business rule: large quotations need a human to approve (n8n workflow in full version)
        "needs_human_approval": total >= 50000,
    }
