from datetime import datetime, timedelta


class ChromeTimeConverter:

    @staticmethod
    def chrome_time_to_datetime(chrome_time):

        if chrome_time == 0:
            return "Never"

        epoch_start = datetime(1601, 1, 1)

        converted_time = epoch_start + timedelta(
            microseconds=chrome_time
        )

        return converted_time.strftime("%d-%b-%Y %I:%M:%S %p")