from pricing_plans import NoDiscount, default_plans


class PricingService:
    def __init__(self, plans=None, fallback=None):
        self.plans = default_plans() if plans is None else dict(plans)
        self.fallback = fallback or NoDiscount()

    def register(self, name, plan):
        self.plans[name] = plan

    def price(self, plan, fee):
        return self.plans.get(plan, self.fallback).apply(fee)
