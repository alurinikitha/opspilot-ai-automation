# OpsPilot — AI-Powered Business Operations Automation

A FastAPI service that automates customer enquiries, product lookups and
quotation generation, with human-in-the-loop approval for large quotations.

## Tech stack
Python · FastAPI · REST APIs · MySQL (production) · OpenAI API / LLM (production) · n8n workflows (production)

## How it works
1. Customer sends an enquiry to `POST /enquiry`
2. The service detects intent (quotation / availability / general)
3. It looks up the product and stock
4. It returns a structured quotation
5. Quotations above Rs.50,000 are flagged for human approval

## Run it
```bash
pip install -r requirements.txt
uvicorn main:app --reload
```
Then open http://127.0.0.1:8000/docs and try `POST /enquiry` with:
```json
{"customer": "Nikky", "message": "I want to buy a laptop, what is the price?", "quantity": 1}
```

## Interview notes (prepare these)
- Why FastAPI? Fast, automatic docs at /docs, Pydantic validation.
- Where would MySQL fit? Replace the demo PRODUCTS dict with database queries.
- Where would the LLM fit? Replace rule-based `detect_intent` with an OpenAI API call.
- Why human approval? AI should not confirm large orders alone; reliability + trust.
