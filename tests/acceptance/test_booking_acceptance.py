"""Step definitions for the Movie Ticket Booking acceptance tests.

Each step translates a line of Gherkin (Given/When/Then) into a call on the
Application Driver. Steps never touch Movie, Customer or BookingSystem directly.
"""
import pytest
from pytest_bdd import given, parsers, scenarios, then, when

from drivers.booking_driver import BookingDriver

# Bind every scenario in the feature file to this test module
scenarios("features/booking.feature")


@pytest.fixture
def driver():
    return BookingDriver()


# ---------- Given ----------
@given(parsers.parse("a movie has {seats:d} available seats"))
def movie_with_seats(driver, seats):
    driver.a_movie_with_seats(seats)


@given(parsers.parse("a customer is {age:d} years old"))
def customer_with_age(driver, age):
    driver.a_customer_aged(age)


# ---------- When ----------
@when(parsers.re(r"the customer books (?P<quantity>-?\d+) tickets?"), converters={"quantity": int})
def customer_books(driver, quantity):
    driver.book_tickets(quantity)


# ---------- Then ----------
@then("the booking is successful")
def booking_successful(driver):
    assert driver.booking_succeeded(), f"Expected success but got: {driver.rejection_reason()}"


@then(parsers.parse("the booking is rejected because {reason}"))
def booking_rejected(driver, reason):
    assert not driver.booking_succeeded(), "Expected the booking to be rejected"
    assert driver.rejection_reason() == reason


@then(parsers.re(r"(?P<count>\d+) tickets? (?:is|are) booked"), converters={"count": int})
def tickets_booked(driver, count):
    assert driver.tickets_booked() == count


@then(parsers.parse("{seats:d} seats remain available"))
def seats_remain(driver, seats):
    assert driver.seats_remaining() == seats


@then("the movie is sold out")
def movie_sold_out(driver):
    assert driver.movie_is_sold_out()