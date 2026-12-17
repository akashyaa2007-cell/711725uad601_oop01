class Date:
    def __init__(self, day, month, year):
        self.day = day
        self.month = month
        self.year = year

    # Class method
    @classmethod
    def from_string(cls, text):
        day, month, year = (int(x) for x in text.split("-"))
        return cls(day, month, year)

    # Static method
    @staticmethod
    def is_leap(year):
        return year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)

    # Instance method
    def describe(self):
        return f"{self.day:02d}/{self.month:02d}/{self.year}"


d = Date.from_string("15-08-1947")

print(d.describe())
print(Date.is_leap(2000))
print(Date.is_leap(1900))