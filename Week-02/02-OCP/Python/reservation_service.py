from notifications import ConfirmationNotifier
from payments import PaymentLedger
from pricing_service import PricingService
from reservation import Reservation


class ReservationService:
    def __init__(self, course, pricing=None):
        self.course = course
        self.pricing = pricing or PricingService()
        self.payments = PaymentLedger()
        self.notifier = ConfirmationNotifier()
        self.rows = []

    @property
    def charges(self):
        return self.payments.charges

    @property
    def messages(self):
        return self.notifier.messages

    def reserve(self, student):
        if self.course.seats <= 0:
            return "FULL"
        total = self.pricing.price(student.plan, self.course.fee)
        self.payments.charge(total)
        self.course.seats -= 1
        self.rows.append(Reservation(student.name, self.course.title, total))
        self.notifier.send(student, self.course, total)
        return "CONFIRMED"
