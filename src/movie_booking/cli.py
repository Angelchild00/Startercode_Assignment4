"""Command-line entry point for the Movie Ticket Booking System.

After installing the package, run:
    movie-booking --movie "The Batman" --seats 20 --age 25 --tickets 2
"""
import argparse

from movie_booking import __version__
from movie_booking.booking_system import BookingSystem
from movie_booking.customer import Customer
from movie_booking.movie import Movie


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="movie-booking",
        description="Book movie tickets from the command line.",
    )
    parser.add_argument("--movie", default="The Batman", help="Movie title")
    parser.add_argument("--seats", type=int, default=20, help="Available seats")
    parser.add_argument("--name", default="John", help="Customer name")
    parser.add_argument("--age", type=int, default=25, help="Customer age")
    parser.add_argument("--tickets", type=int, default=2, help="Tickets to book")
    parser.add_argument("--version", action="version",
                        version=f"%(prog)s {__version__}")
    args = parser.parse_args(argv)

    movie = Movie(args.movie, args.seats)
    customer = Customer(args.name, args.age)
    result = BookingSystem().book_ticket(customer, movie, args.tickets)

    print(f"Movie Ticket Booking System v{__version__}")
    print(f"Movie: {movie.title} | Customer: {customer.name} (age {customer.age})")
    print(f"Requested tickets: {args.tickets}")
    print(f"Result: {result['message']}")
    print(f"Seats remaining: {movie.available_seats}")
    return 0 if result["success"] else 1


if __name__ == "__main__":
    raise SystemExit(main())