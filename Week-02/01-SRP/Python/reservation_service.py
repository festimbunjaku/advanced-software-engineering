from reservation import Reservation
from pricing import PriceCalculator
from payments import PaymentLedger
from notifications import ConfirmationNotifier


class ReservationService:
    def __init__(self, course):
        self.course = course
        self.rows = []
        self.pricing = PriceCalculator()
        self.payments = PaymentLedger()
        self.notifier = ConfirmationNotifier()

    @property
    def charges(self):
        return self.payments.charges

    @property
    def messages(self):
        return self.notifier.messages

    def reserve(self, student):
        if self.course.seats <= 0:
            return "FULL"
        total = self.pricing.price_for(student, self.course)
        self.payments.charge(total)
        self.course.seats -= 1
        self.rows.append(Reservation(student.name, self.course.title, total))
        self.notifier.send(student, self.course, total)
        return "CONFIRMED"
