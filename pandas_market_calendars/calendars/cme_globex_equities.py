from datetime import time
from typing import Any, List

from pandas.tseries.holiday import AbstractHolidayCalendar
from zoneinfo import ZoneInfo

from pandas_market_calendars.holidays.cme import (
    GoodFriday2010,
    GoodFriday2012,
    GoodFriday2015,
    GoodFriday2021,
    GoodFriday2022,
    GoodFridayAfter2022,
    GoodFridayBefore2021NotEarlyClose,
    USIndependenceDayAfter2014,
    USIndependenceDayBefore2014,
    USIndependenceDayBefore2022PreviousDay,
    USLaborDayStarting1887After2014,
    USLaborDayStarting1887Before2014,
    USMartinLutherKingJrAfter1998Before2015,
    USMartinLutherKingJrAfter2015,
    USMemorialDay2013AndPrior,
    USMemorialDayAfter2013,
    USPresidentsDayAfter2015,
    USPresidentsDayBefore2015,
    USThanksgivingAfter2014,
    USThanksgivingBefore2014,
    USThanksgivingFriday,
)
from pandas_market_calendars.holidays.us import (
    Christmas,
    ChristmasEveInOrAfter1993,
    USJuneteenthAfter2022,
    USNewYearsDay,
)

from .cme_globex_base import CMEGlobexBaseExchangeCalendar


class CMEGlobexEquitiesExchangeCalendar(CMEGlobexBaseExchangeCalendar):
    aliases = ["CME Globex Equity"]

    regular_market_times = {
        "market_open": ((None, time(17), -1),),  # offset by -1 day
        # Equity index traded to 16:15 until 2015-09-18 and to 16:00 from 2015-09-21.
        "market_close": ((None, time(16, 15)), ("2015-09-21", time(16))),
        # The daily 15:15-15:30 halt ended with the session of 2021-06-25; Globex has traded
        # through it from 2021-06-28, which the calendar shows as an empty break at 15:30. A
        # trailing None time would instead carry the 15:15-15:30 break on past that date, and a
        # time at or after the close would drop the columns from the default schedule.
        "break_start": ((None, time(15, 15)), ("2021-06-28", time(15, 30))),
        "break_end": ((None, time(15, 30)), ("2021-06-28", time(15, 30))),
    }

    @property
    def tz(self) -> Any:
        return ZoneInfo("America/Chicago")

    @property
    def name(self) -> str:
        """
        Name of the market

        :return: string name
        """
        return "CME Globex Equities"

    @property
    def regular_holidays(self) -> Any:
        return AbstractHolidayCalendar(
            rules=[
                USNewYearsDay,
                GoodFridayBefore2021NotEarlyClose,
                GoodFriday2022,
                Christmas,
            ]
        )

    @property
    def special_closes_adhoc(self) -> List[Any]:
        # 2018-12-05, the national day of mourning: equity index stopped at 08:30.
        return [(time(8, 30), ["2018-12-05"])]

    @property
    def special_closes(self) -> List[Any]:
        # Source https://www.cmegroup.com/tools-information/holiday-calendar.html
        return [
            (
                time(10, 30),
                AbstractHolidayCalendar(
                    rules=[
                        USMartinLutherKingJrAfter1998Before2015,
                        USPresidentsDayBefore2015,
                        USMemorialDay2013AndPrior,
                        USIndependenceDayBefore2014,
                        USLaborDayStarting1887Before2014,
                        USThanksgivingBefore2014,
                    ]
                ),
            ),
            (
                time(12, 15),
                AbstractHolidayCalendar(
                    rules=[
                        USIndependenceDayBefore2022PreviousDay,
                        USThanksgivingFriday,
                        ChristmasEveInOrAfter1993,
                    ]
                ),
            ),
            (
                time(12),
                AbstractHolidayCalendar(
                    rules=[
                        USMartinLutherKingJrAfter2015,
                        USPresidentsDayAfter2015,
                        USMemorialDayAfter2013,
                        USIndependenceDayAfter2014,
                        USLaborDayStarting1887After2014,
                        USThanksgivingAfter2014,
                        USJuneteenthAfter2022,
                    ]
                ),
            ),
            (
                time(8, 15),
                AbstractHolidayCalendar(
                    rules=[
                        GoodFriday2010,
                        GoodFriday2012,
                        GoodFriday2015,
                        GoodFriday2021,
                        GoodFridayAfter2022,
                    ]
                ),
            ),
        ]
