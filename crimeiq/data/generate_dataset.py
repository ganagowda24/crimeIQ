"""
CrimeIQ — Crime Pattern & City Safety Analytics
Dataset Generator — 5000 realistic crime records
"""
import csv, random, os, sys
from datetime import datetime, timedelta

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

random.seed(42)

CITIES = [
    "New York","Los Angeles","Chicago","Houston","Phoenix",
    "Philadelphia","San Antonio","San Diego","Dallas","San Jose",
    "Austin","Jacksonville","Fort Worth","Columbus","Charlotte"
]

DISTRICTS = {
    "New York":      ["Manhattan","Brooklyn","Queens","Bronx","Staten Island"],
    "Los Angeles":   ["Downtown","Hollywood","Venice","Compton","Pasadena"],
    "Chicago":       ["Loop","Lincoln Park","Hyde Park","Wicker Park","Pilsen"],
    "Houston":       ["Midtown","Montrose","Heights","EaDo","Galleria"],
    "Phoenix":       ["Downtown","Scottsdale","Tempe","Mesa","Chandler"],
    "Philadelphia":  ["Center City","Fishtown","South Philly","Kensington","Manayunk"],
    "San Antonio":   ["Downtown","Alamo Heights","King William","Southtown","Stone Oak"],
    "San Diego":     ["Gaslamp","Ocean Beach","La Jolla","North Park","Chula Vista"],
    "Dallas":        ["Uptown","Deep Ellum","Oak Cliff","Lakewood","Addison"],
    "San Jose":      ["Downtown","Willow Glen","Berryessa","Almaden","Evergreen"],
    "Austin":        ["Downtown","South Congress","East Austin","Hyde Park","Mueller"],
    "Jacksonville":  ["Downtown","Springfield","Riverside","Southside","Mandarin"],
    "Fort Worth":    ["Downtown","Sundance","Near Southside","Ridgmar","Benbrook"],
    "Columbus":      ["Short North","German Village","Franklinton","Clintonville","Bexley"],
    "Charlotte":     ["Uptown","NoDa","Plaza Midwood","South End","Myers Park"],
}

CRIME_TYPES = [
    "Theft","Burglary","Assault","Robbery","Vandalism",
    "Drug Offense","Vehicle Theft","Fraud","Homicide","Arson"
]

CRIME_WEIGHTS = [25, 15, 18, 10, 12, 8, 7, 3, 1, 1]

SEVERITY = {
    "Theft": "Low", "Burglary": "Medium", "Assault": "High",
    "Robbery": "High", "Vandalism": "Low", "Drug Offense": "Medium",
    "Vehicle Theft": "Medium", "Fraud": "Medium",
    "Homicide": "Critical", "Arson": "Critical"
}

LOCATIONS = [
    "Street","Residence","Commercial","Parking Lot",
    "School","Park","Bar/Club","Transit","Highway","Alley"
]

WEATHER = ["Clear","Cloudy","Rainy","Foggy","Windy","Stormy"]
SHIFTS   = ["Morning (6am-2pm)","Afternoon (2pm-10pm)","Night (10pm-6am)"]
STATUS   = ["Arrested","Under Investigation","Closed","Pending","Unsolved"]
STATUS_W = [30, 25, 20, 15, 10]
WEAPONS  = ["None","Firearm","Knife","Blunt Object","Vehicle","Unknown"]
WEAPON_W = [45, 20, 15, 10, 5, 5]

def rand_date():
    start = datetime(2020, 1, 1)
    return (start + timedelta(days=random.randint(0, 1460),
                              hours=random.randint(0,23),
                              minutes=random.randint(0,59))).strftime("%Y-%m-%d %H:%M")

rows = []
for i in range(1, 5001):
    city      = random.choice(CITIES)
    district  = random.choice(DISTRICTS[city])
    crime     = random.choices(CRIME_TYPES, weights=CRIME_WEIGHTS)[0]
    dt        = rand_date()
    hour      = int(dt[11:13])
    shift     = SHIFTS[0] if 6<=hour<14 else (SHIFTS[1] if 14<=hour<22 else SHIFTS[2])
    month     = dt[5:7]
    year      = dt[:4]
    day_of_week = datetime.strptime(dt[:10], "%Y-%m-%d").strftime("%A")
    rows.append({
        "crime_id":       f"CRM{i:05d}",
        "date_time":      dt,
        "year":           year,
        "month":          month,
        "day_of_week":    day_of_week,
        "shift":          shift,
        "city":           city,
        "district":       district,
        "crime_type":     crime,
        "severity":       SEVERITY[crime],
        "location_type":  random.choice(LOCATIONS),
        "weather":        random.choice(WEATHER),
        "weapon_used":    random.choices(WEAPONS, weights=WEAPON_W)[0],
        "status":         random.choices(STATUS, weights=STATUS_W)[0],
        "officers_deployed": random.randint(1, 8),
        "response_time_min": round(random.uniform(2, 45), 1),
        "victim_age_group": random.choice(["Under 18","18-25","26-35","36-45","46-55","56-65","65+"]),
        "victim_gender":  random.choice(["Male","Female","Unknown"]),
        "repeat_offender": random.choice(["Yes","No","No","No"]),
        "property_damage_usd": round(random.uniform(0, 50000), 2) if crime in ["Theft","Burglary","Vandalism","Arson","Vehicle Theft"] else 0.0,
        "arrests_made":   random.choice([1,0,0]),
        "latitude":       round(random.uniform(25.0, 48.0), 6),
        "longitude":      round(random.uniform(-122.0, -73.0), 6),
    })

out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "crime_data.csv")
with open(out_path, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=rows[0].keys())
    w.writeheader(); w.writerows(rows)

print(f"✅ Generated {len(rows)} crime records → {out_path}")