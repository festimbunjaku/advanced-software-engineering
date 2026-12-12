class NoDiscount:
    def apply(self, fee):
        return fee


class PercentageDiscount:
    def __init__(self, percent):
        if not 0 <= percent <= 100:
            raise ValueError("percent must be between 0 and 100")
        self.percent = percent

    def apply(self, fee):
        return fee * (100 - self.percent) // 100


def default_plans():
    return {
        "STANDARD": NoDiscount(),
        "STUDENT": PercentageDiscount(10),
        "PROFESSOR": PercentageDiscount(20),
        "ALUMNI": PercentageDiscount(15),
        "STAFF": PercentageDiscount(25),
    }
