import fastf1
from fastf1.ergast import Ergast


#extract_data function to get F1 data
def extract_data(year: int, event: int, session_type: str):
    #fastf1.Cache.enable_cache('/tmp/fastf1_cache')
    session = fastf1.get_session(year, event, session_type)
    session.load(weather=False, laps=True, telemetry=False, messages=False)
    return session.results

#extract driver details for each race per year
def extract_driver_data(year:int):
    ergast = Ergast()
    driver_info = ergast.get_driver_info(year)
    return driver_info

def extract_circuit(year:int):
    ergast = Ergast()
    circuit_info = ergast.get_circuits(year)
    return circuit_info

def extract_schedule(year):
    ergast= Ergast()
    schedule_info = ergast.get_race_schedule(year)
    return schedule_info

def transform_data(result_df, filename: str):
    result_df.to_csv(filename, index=False)
    