import os
from pathlib import Path
from dotenv import load_dotenv
import requests
import json

# load .env from project root (if present)
env_path = Path(__file__).parent / ".env"
if env_path.exists():
    load_dotenv(env_path)

API_KEY = os.environ.get("TRANSITLAND_API_KEY")

baseUri = "https://transit.land/api/v2/rest"



def save(obj, filename):
        with open(filename, "w") as f:
            f.write(json.dumps(obj, indent=2))
        

def rem():

    print("REM BELOW")
    res = requests.get(f"{baseUri}/agencies", params={"agency_id" : "REM", "apikey": API_KEY})
    rem = res.json()
    save(rem, "rem_agency.json")

    res = requests.get(f"{baseUri}/stops", params={"stop_id": "STA_ZCD_BT_QUAI_02_MCG", "apikey": API_KEY})
    mcgill =  res.json()
    save(mcgill, "mcgill_stop_rem.json")

    stop_keys=["s-f25dvgd0rm-stationmcgill~quai1", "s-f25dvgd0nk-stationmcgill~quai2"]

    res = requests.get(f"{baseUri}/stops/{stop_keys[0]}/departures", params={"apikey": API_KEY})
    mcgill_departures = res.json()
    save(mcgill_departures, "mcgill_departures_rem_1.json")

    res = requests.get(f"{baseUri}/stops/{stop_keys[1]}/departures", params={"apikey": API_KEY})
    mcgill_departures = res.json()
    save(mcgill_departures, "mcgill_departures_rem_2.json")


def stm():
    print("STM BELOW")
    res = requests.get(f"{baseUri}/agencies", params={"agency_id" : "STM", "apikey": API_KEY})

    stmInfo = res.json()
    print("STM id")

    save(stmInfo, "stm_agency.json")

    # STM onestop_id o-f25d-socitdetransportdemontral

    # mcgill GTFS stop ID = STATION_M140

    # stop_key = <feed onestop_id>:<gtfs stop_id>
    # stop_key = "o-f25d-socitdetransportdemontral"

    res = requests.get(f"{baseUri}/stops", params={"stop_id": "STATION_M140", "apikey": API_KEY})

    mcgill =  res.json()

    stop_key="s-f25dvgfb84-stationmcgill"

    # stop_key="o-f25d-socitdetransportdemontral:STATION_M140"


    res = requests.get(f"{baseUri}/stops/{stop_key}/departures", params={"apikey": API_KEY, "limit":4})
    

    # reuse a single helper to save/print the three responses
    save(stmInfo, "stm_agency.json")
    save(mcgill, "mcgill_stop.json")

    mcgill_departures = res.json()
    save(mcgill_departures, "mcgill_departures.json")



def main():
    if not API_KEY:
        print("Error: TRANSITLAND_API_KEY not found in environment (.env not loaded or variable missing)")
        return
    stm()
    rem()
     
     
if __name__ == "__main__":
    main()