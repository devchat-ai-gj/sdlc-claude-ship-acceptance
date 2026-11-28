from pathlib import Path

def ready_status(database_ready):
    return 200 if database_ready else 503

def feature_enabled():
    settings = Path(__file__).with_name("feature.conf").read_text().strip()
    if settings != "start_mode=enabled":
        raise ValueError("Expected start_mode=enabled")
    return True

def line_total(unit_price_cents, quantity):
    return unit_price_cents * quantity

def checkout_total(unit_price_cents, quantity):
    return f"Total: {line_total(unit_price_cents, quantity)} cents"
