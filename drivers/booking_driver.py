"""Application Driver Layer for the Movie Ticket Booking System.

The acceptance tests talk ONLY to this driver, using business language
("a movie with 20 seats", "the customer books 2 tickets", "seats remaining").
The driver is the only place that knows about the real classes
(Movie, Customer, BookingSystem) and the shape of their return values.

If the implementation changes (e.g. booking moves to a REST API or the result
dictionary changes), only this file needs updating - the Gherkin scenarios
and step definitions stay the same.
"""
from movie_booking.booking_system import BookingSystem
from movie_booking.customer import Customer
from movie_booking.movie import Movie


class BookingDriver:
    # Translates implementation messages into business-level rejection reasons
    _REASONS = {
        "Customer does not meet age requirement": "the customer is under the minimum age",
        "Invalid ticket quantity": "the ticket quantity is invalid",
        "Not enough seats available": "there are not enough seats available",
        "Movie sold out": "the movie is sold out",
    }

    def __init__(self):
        self._system = BookingSystem()
        self._movie = None
        self._customer = None
        self._result = None

    # ---- Arrange (Given) ----
    def a_movie_with_seats(self, seats, title="Test Movie"):
        self._movie = Movie(title, seats)

    def a_customer_aged(self, age, name="Test Customer"):
        self._customer = Customer(name, age)

    # ---- Act (When) ----
    def book_tickets(self, count):
        self._result = self._system.book_ticket(self._customer, self._movie, count)

    # ---- Assert helpers (Then) ----
    def booking_succeeded(self):
        return self._result is not None and self._result["success"]

    def tickets_booked(self):
        return self._result.get("tickets", 0) if self.booking_succeeded() else 0

    def rejection_reason(self):
        if self.booking_succeeded():
            return None
        return self._REASONS.get(self._result["message"], self._result["message"])

    def seats_remaining(self):
        return self._movie.available_seats

    def movie_is_sold_out(self):
        return self._movie.available_seats == 0