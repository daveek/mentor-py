# src/app/main.py
from fastapi import FastAPI, HTTPException
from app.pricing.strategies import Pricer, SeasonalDiscount
from app.payments.facade import PaymentFacade, DummyGateway
from app.validation.validators import pipeline, require_fields

app = FastAPI(title="Pricing + Payments API")

# Compose services (DI wiring)
pricing_engine = Pricer(SeasonalDiscount(0.15))
payments = PaymentFacade(primary=DummyGateway("primary"), backup=DummyGateway("backup"))

@app.post("/quote")
def quote(item: dict):
    req = pipeline(require_fields("base"))(item)
    return {"quote": pricing_engine.quote(req["base"])}

@app.post("/charge")
def charge(item: dict):
    req = pipeline(require_fields("amount", "currency", "token"))(item)
    try:
        charge_id = payments.safe_charge(req["amount"], req["currency"], req["token"])
        return {"charge_id": charge_id}
    except Exception as e:
        raise HTTPException(status_code=502, detail=str(e))
