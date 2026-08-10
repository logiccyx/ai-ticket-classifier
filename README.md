# AI Support Ticket Classifier

A FastAPI application that uses OpenAI to classify customer support tickets.

## Features

- FastAPI REST API
- OpenAI integration
- JSON structured responses
- Swagger documentation
- Environment variable support

## Installation

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```text
OPENAI_API_KEY=your_api_key_here
```

Run:

```bash
python -m uvicorn app.main:app --reload
```

Open:

http://127.0.0.1:8000/docs

## Example Request

```json
{
  "message": "I was charged twice for my order."
}
```

## Example Response

```json
{
  "category": "Billing",
  "priority": "High",
  "summary": "Customer was charged twice for an order.",
  "recommended_action": "Verify duplicate charge and issue refund."
}
```