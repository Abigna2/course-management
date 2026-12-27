def create_course(course_id, title, fee):
    return {
        "course_id": course_id,
        "title": title,
        "fee": fee
    }

def calculate_discount(fee, discount_percent):
    return fee - (fee * discount_percent / 100)