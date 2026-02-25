def book_seat(total_seats, booked_seats, seat):
    if 1 <= seat <= total_seats and seat not in booked_seats:
        booked_seats.append(seat)


def cancel_seat(booked_seats, seat):
    if seat in booked_seats:
        booked_seats.remove(seat)


def available_seats(total_seats, booked_seats):
    return [s for s in range(1, total_seats + 1) if s not in booked_seats]


total_seats = 10
booked_seats = [2, 5, 7]

book_seat(total_seats, booked_seats, 3)
cancel_seat(booked_seats, 5)

print("Available seats:", available_seats(total_seats, booked_seats))