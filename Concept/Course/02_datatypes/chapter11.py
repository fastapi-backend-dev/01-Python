# datetime - A module for manipulating dates and times in both simple and complex ways.
#            Example: datetime.datetime.now() returns the current date and time.

# time - A module for working with time-related functions, including sleep and performance measurement.
#            Example: time.sleep(2) pauses the program for 2 seconds.

# calendar - A module for working with calendars, including generating text and HTML calendars.
#            Example: calendar.month(2024, 6) returns a string representation of the calendar for June 2024.

# timedelta - A class for representing differences between two dates or times, allowing for easy arithmetic operations.
#             Example: timedelta(days=5) represents a duration of 5 days.

# arrow - A third-party library for easier date and time manipulation, including parsing, formatting, and arithmetic.
#         Example: arrow.now() returns the current date and time in a more user-friendly format.

# dateutil - A third-party library that extends the functionality of the datetime module, providing additional features for parsing,
#            formatting, and manipulating dates and times.
#            Example: dateutil.parser.parse("2024-06-15") parses a date string into a datetime object.

# import arrow

# brewing_time = arrow.utcnow()   # utcnow() returns the current UTC time as an Arrow object
# print(f"Current UTC time: {brewing_time}")  # Output: Current UTC time: 2024-06-15T12:34:56.789012+00:00
# brewing_time.to("Europe/London")     # to() converts the Arrow object to a different timezone, in this case, Europe/London
# print(f"Current time in London: {brewing_time.format('YYYY-MM-DD HH:mm:ss')}") # Output: Current time in London: 2024-06-15 13:34:56

from collections import namedtuple
chai_profiles = namedtuple("chai_profile", ["flavor", "aroma"])
print(chai_profiles)
