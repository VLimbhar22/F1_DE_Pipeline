import fastf1
import os
from src.etls.f1_etl import extract_data, transform_data, extract_driver_data, extract_circuit, extract_schedule
from src.utils.constants import OUTPUT_PATH_RAW, YEARS, SESSION_TYPE




def f1_data_pipeline():
    
    for year in YEARS:
        event = fastf1.get_event_schedule(year)
        rounds = event['RoundNumber'].tolist()

        for round in range(1, max(rounds) + 1):
            #extraction layer
            result_df = extract_data(year, round, SESSION_TYPE)
    
            #transform results table & save to csv
            years_folder = os.path.join(OUTPUT_PATH_RAW, 'driver_results', str(year))
            os.makedirs(years_folder, exist_ok= True)
            filename = os.path.join(years_folder, f"driver_result_{round}_{SESSION_TYPE}.csv")

            transform_data(result_df, filename)

        #extract driver data for each race
        driver_info = extract_driver_data(year)
        years_folder = os.path.join(OUTPUT_PATH_RAW, 'driver_info', str(year))
        os.makedirs(years_folder, exist_ok = True)
        driver_filename = os.path.join(years_folder, f"driver_info.csv")

        transform_data(driver_info, driver_filename)

        #extract circuits for each season
        circuit_info = extract_circuit(year)
        years_folder = os.path.join(OUTPUT_PATH_RAW, 'circuits', str(year))
        os.makedirs(years_folder, exist_ok = True)
        circuit_filename = os.path.join(years_folder, f"circuit_details_{year}.csv")

        transform_data(circuit_info, circuit_filename)

        #extract schedule info for each year
        schedule_info = extract_schedule(year)
        years_folder = os.path.join(OUTPUT_PATH_RAW, 'schedule', str(year))
        os.makedirs(years_folder, exist_ok = True)
        schedule_filename = os.path.join(years_folder, f"schedule_details_{year}.csv")

        transform_data(schedule_info, schedule_filename)       

        
    return filename

