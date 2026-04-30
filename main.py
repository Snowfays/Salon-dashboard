from fastapi import FastAPI, Request, HTTPException
import stripe
import os

app = FastAPI()

endpoint_secret = os.getenv("STRIPE_WEBHOOK_SECRET")

@app.get("/")
def root():
    return {"status": "running"}

@app.post("/webhook")
async def stripe_webhook(request: Request):
    payload = await request.body()
    sig_header = request.headers.get("stripe-signature")

    try:
        event = stripe.Webhook.construct_event(
            payload, sig_header, endpoint_secret
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

    if event["type"] == "checkout.session.completed":
        session = event["data"]["object"]
        print("💰 BETALING ONTVANGEN:", session)

    return {"status": "success"}
