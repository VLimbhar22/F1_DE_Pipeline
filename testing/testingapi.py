import fastf1
from fastf1.ergast import Ergast

#session = fastf1.get_session(2024, 14, 'R')
#session.load()
#print(session)

#for driver_num in session.drivers:
#    driver = session.get_driver(driver_num)
#    print(driver.DriverNumber, driver.Abbreviation, driver.FullName, driver.TeamColor, driver.TeamId, driver.GridPosition, driver.Position)

    
#event = fastf1.get_event_schedule(2023)
##rounds = event['RoundNumber'].tolist()
#print(rounds)    


#for round in range(1, max(rounds) + 1):
#    print(round)

ergast = Ergast()
driver_info = ergast.get_lap_times(2020, 12, driver='max_verstappen')
#driver_info.content
print(driver_info)
