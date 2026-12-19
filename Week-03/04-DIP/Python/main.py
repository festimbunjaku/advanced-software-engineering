from booking import Booking
from administration import Administration
from student import Student
from card import Card
from memory_store import MemoryStore
from payment_port import PaymentPort
from sms import Sms
from reservation_service import ReservationService


class DeclinedPayment(PaymentPort):
    """Ofrues i simuluar që refuzon edhe një pagesë të vlefshme."""

    def charge(self, cents: int) -> bool:
        return False


def check(ok, message):
    if not ok:
        raise AssertionError(message)


def student_screen(access: Booking):
    return access.reserve(Student("Student1", "STUDENT"))


def admin_screen(access: Administration):
    return access.count()


def main():
    card = Card()
    store = MemoryStore()
    sms = Sms()
    service = ReservationService(card, store, sms)
    course = service.course
    first = student_screen(service)
    second = service.reserve(Student("Student2", "STANDARD"))
    print("Student1", first, "Student2", second, card.charges)
    check(first == "CONFIRMED" and second == "FULL", "Kapaciteti")
    check(card.charges == [9000] and course.seats == 0, "Pagesa")
    check(len(store.rows) == 1 and store.rows[0].student == "Student1", "Ruajtja")
    check(sms.messages == ["Student1, Java Advanced u konfirmua për 90,00 €"], "SMS")

    declined = ReservationService(DeclinedPayment(), MemoryStore(), Sms())
    result = student_screen(declined)
    print("Student1", result, "vende", declined.course.seats,
          "rezervime", admin_screen(declined), "SMS", len(declined.notifier.messages))
    check(result == "DECLINED" and declined.course.seats == 1
          and admin_screen(declined) == 0 and declined.notifier.messages == [], "Refuzimi")


if __name__ == "__main__":
    main()
