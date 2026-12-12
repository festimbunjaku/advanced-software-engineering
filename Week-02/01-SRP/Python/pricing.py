class PriceCalculator:
    def price_for(self, student, course):
        if student.plan == "STUDENT":
            return course.fee * 90 // 100
        return course.fee
