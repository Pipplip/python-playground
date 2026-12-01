from datetime import datetime, timezone
import getopt
import sys
import time

# Run from the repository folder:
# python .\Unix_timestamp_calc_2.py -t 1730106636

# Der unix timestamp ist ein absoluter Zeitstempel, der die Anzahl der Sekunden seit dem 1. Januar 1970 (UTC) darstellt.
# Aus dem timestamp lässt sich keine timezone ableiten, da er immer in UTC angegeben ist.
# Um den timestamp in eine lokale Zeit umzuwandeln, muss die Zeitzone des Systems berücksichtigt werden.

input_time = 0
time_format = "%d-%m-%Y %H:%M:%S"

if __name__ == "__main__":
    opts, rest = getopt.getopt(sys.argv[1:], "t:")
    for opt, arg in opts:
        if opt == "-t":
            input_time = int(arg)

    print("------------ Current ---------------------")
    print("Current unix timestamp: ", time.time())
    current_time_utc = datetime.fromtimestamp(time.time(), tz=timezone.utc).strftime(time_format)
    print("Current time (UTC):", current_time_utc)
    current_time = datetime.fromtimestamp(time.time()).strftime(time_format)
    print("Current time (system timezone):", current_time)
    print("------------- Input ----------------------")
    print("Input timestamp: ", input_time)
    input_time_utc = datetime.fromtimestamp(
        input_time, tz=timezone.utc
    ).strftime(time_format)
    print("Input time (UTC):", input_time_utc)

    input_time_local = datetime.fromtimestamp(input_time).strftime(time_format)
    print("Input time (system timezone):", input_time_local)