from src.app.payments.facade import PaymentFacade

def test_process_payment():
    facade = PaymentFacade()
    assert facade.process_payment(100) is True
