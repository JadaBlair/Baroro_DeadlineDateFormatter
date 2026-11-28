from datetime import date

event_title = input("Enter event title: ")
year = int(input("Enter year: "))
month = int(input("Enter month: "))
day = int(input("Enter day: "))

event_date = date(year, month, day)
month_name = event_date.strftime("%B")
weekday = event_date.strftime("%A")

print("\nFormatted Output:")
print("Event:", event_title.upper())
print("Date:", month_name, str(day) + ",", year)
print("Year:", year)
print("Month:", month_name)
print("Day:", day)
print("Weekday:", weekday)
