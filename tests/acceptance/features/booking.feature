Feature: Movie Ticket Booking
  As a movie-goer
  I want to book tickets for a movie
  So that I have a guaranteed seat at the showing

  Business rules:
    1. Customers must be at least 13 years old to book tickets.
    2. Ticket quantity must be greater than zero.
    3. Customers cannot book more tickets than available seats.
    4. Successful bookings reduce the available seat count.
    5. Sold-out movies cannot accept additional bookings.

  # ---------- Successful scenarios ----------

  Scenario: Adult customer successfully books tickets
    Given a movie has 20 available seats
    And a customer is 25 years old
    When the customer books 2 tickets
    Then the booking is successful
    And 2 tickets are booked
    And 18 seats remain available

  Scenario: Customer who is exactly 13 can book a ticket
    Given a movie has 10 available seats
    And a customer is 13 years old
    When the customer books 1 ticket
    Then the booking is successful
    And 9 seats remain available

  Scenario: Booking the last remaining seats sells out the movie
    Given a movie has 5 available seats
    And a customer is 30 years old
    When the customer books 5 tickets
    Then the booking is successful
    And 0 seats remain available
    And the movie is sold out

  # ---------- Failure scenarios ----------

  Scenario: Underage customer cannot book tickets
    Given a movie has 20 available seats
    And a customer is 12 years old
    When the customer books 1 ticket
    Then the booking is rejected because the customer is under the minimum age
    And 20 seats remain available

  Scenario Outline: Ticket quantity must be greater than zero
    Given a movie has 20 available seats
    And a customer is 25 years old
    When the customer books <quantity> tickets
    Then the booking is rejected because the ticket quantity is invalid
    And 20 seats remain available

    Examples:
      | quantity |
      | 0        |
      | -1       |

  Scenario: Customer cannot book more tickets than available seats
    Given a movie has 3 available seats
    And a customer is 25 years old
    When the customer books 5 tickets
    Then the booking is rejected because there are not enough seats available
    And 3 seats remain available

  Scenario: Sold-out movie cannot accept additional bookings
    Given a movie has 0 available seats
    And a customer is 25 years old
    When the customer books 1 ticket
    Then the booking is rejected because the movie is sold out
    And 0 seats remain available