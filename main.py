from fastapi import FastAPI, Request
import stripe

app = FastAPI()

# TEST keys (vervangen we straks)
stripe.api_key = "sk_test_REPLACE_ME"
endpoint_secret = "whsec_REPLACE_ME"

@app.get("/")
def home():
    return {"status": "webhook running"}

@app.post("/webhook")
async def webhook(request: Request):
    payload = await request.body()
    sig_header = request.headers.get("stripe-signature")

    try:
        event = stripe.Webhook.construct_event(
            payload, sig_header, endpoint_secret
        )
    except Exception as e:
        return {"error": str(e)}

    if event["type"] == "checkout.session.completed":
        session = event["data"]["object"]

        email = session.get("customer_details", {}).get("email")

        print(f"BETALING GELUKT VAN: {email}")

        # HIER KOMT LATER:
        # rapport genereren
        # email sturen
        # Snowflake update

    return {"status": "ok"}
