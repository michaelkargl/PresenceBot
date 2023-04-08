from datetime import date


class ICentralAccessSystem:
    def getEmployeeCount(self, date: date) -> int:
        """
            Returns amount of people that entered the building on the specified date
                Input date:
                    date to retrieve the employee count for
                Returns:
                    Positive count on success. Negative on error.
        """
        pass;
