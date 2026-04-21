"""
CrimeIQ — Flask Backend API
MongoDB + REST endpoints for crime analytics
Run: python app.py
"""
from flask import Flask, jsonify, request
from flask_cors import CORS
from pymongo import MongoClient
import csv, os

app = Flask(__name__)
CORS(app)

client = MongoClient(os.environ.get("MONGO_URI","mongodb://localhost:27017/"))
db     = client["crimeiq_db"]
col    = db["crimes"]

# ── Load CSV into MongoDB on first run ────────────────────────
def load_data():
    if col.count_documents({}) > 0:
        print(f"✅ MongoDB ready — {col.count_documents({}):,} records"); return
    path = os.path.join(os.path.dirname(__file__),"../data/crime_data.csv")
    recs = []
    with open(path, newline="") as f:
        for r in csv.DictReader(f):
            r["officers_deployed"]    = int(r["officers_deployed"])
            r["response_time_min"]    = float(r["response_time_min"])
            r["property_damage_usd"]  = float(r["property_damage_usd"])
            r["arrests_made"]         = int(r["arrests_made"])
            r["latitude"]             = float(r["latitude"])
            r["longitude"]            = float(r["longitude"])
            recs.append(r)
    col.insert_many(recs)
    print(f"✅ Inserted {len(recs):,} records into MongoDB")

def agg(pipeline): return list(col.aggregate(pipeline))

# ── Health ─────────────────────────────────────────────────────
@app.route("/api/health")
def health():
    return jsonify({"status":"ok","records":col.count_documents({})})

# ── Overview KPIs ──────────────────────────────────────────────
@app.route("/api/overview")
def overview():
    total    = col.count_documents({})
    critical = col.count_documents({"severity":"Critical"})
    arrested = col.count_documents({"arrests_made":1})
    res = agg([{"$group":{"_id":None,
        "avg_response":   {"$avg":"$response_time_min"},
        "total_damage":   {"$sum":"$property_damage_usd"},
        "total_officers": {"$sum":"$officers_deployed"}
    }}])
    r = res[0] if res else {}
    return jsonify({
        "total_incidents":   total,
        "critical_incidents":critical,
        "arrests_made":      arrested,
        "arrest_rate":       round(arrested/total*100,1),
        "avg_response_min":  round(r.get("avg_response",0),1),
        "total_damage_usd":  round(r.get("total_damage",0),2),
        "total_officers":    r.get("total_officers",0),
        "cities_monitored":  len(col.distinct("city")),
    })

# ── Crime type distribution ────────────────────────────────────
@app.route("/api/crime_types")
def crime_types():
    res = agg([
        {"$group":{"_id":"$crime_type","count":{"$sum":1},
                   "arrests":{"$sum":"$arrests_made"},
                   "avg_response":{"$avg":"$response_time_min"}}},
        {"$sort":{"count":-1}}
    ])
    return jsonify([{"crime_type":r["_id"],"count":r["count"],
                     "arrests":r["arrests"],
                     "arrest_rate":round(r["arrests"]/r["count"]*100,1),
                     "avg_response":round(r["avg_response"],1)} for r in res])

# ── Severity breakdown ─────────────────────────────────────────
@app.route("/api/severity")
def severity():
    res = agg([
        {"$group":{"_id":"$severity","count":{"$sum":1},
                   "avg_response":{"$avg":"$response_time_min"}}},
        {"$sort":{"count":-1}}
    ])
    return jsonify([{"severity":r["_id"],"count":r["count"],
                     "avg_response":round(r["avg_response"],1)} for r in res])

# ── City stats ─────────────────────────────────────────────────
@app.route("/api/cities")
def cities():
    res = agg([
        {"$group":{"_id":"$city","incidents":{"$sum":1},
                   "arrests":{"$sum":"$arrests_made"},
                   "critical":{"$sum":{"$cond":[{"$eq":["$severity","Critical"]},1,0]}},
                   "avg_response":{"$avg":"$response_time_min"},
                   "total_damage":{"$sum":"$property_damage_usd"}}},
        {"$sort":{"incidents":-1}}
    ])
    return jsonify([{"city":r["_id"],"incidents":r["incidents"],
                     "arrests":r["arrests"],
                     "arrest_rate":round(r["arrests"]/r["incidents"]*100,1),
                     "critical":r["critical"],
                     "avg_response":round(r["avg_response"],1),
                     "total_damage":round(r["total_damage"],2)} for r in res])

# ── District hotspots ──────────────────────────────────────────
@app.route("/api/districts")
def districts():
    city = request.args.get("city","New York")
    res  = agg([
        {"$match":{"city":city}},
        {"$group":{"_id":"$district","incidents":{"$sum":1},
                   "arrests":{"$sum":"$arrests_made"},
                   "avg_response":{"$avg":"$response_time_min"}}},
        {"$sort":{"incidents":-1}}
    ])
    return jsonify([{"district":r["_id"],"incidents":r["incidents"],
                     "arrests":r["arrests"],
                     "avg_response":round(r["avg_response"],1)} for r in res])

# ── Monthly trend ──────────────────────────────────────────────
@app.route("/api/monthly_trend")
def monthly_trend():
    res = agg([
        {"$addFields":{"ym":{"$substr":["$date_time",0,7]}}},
        {"$group":{"_id":"$ym","incidents":{"$sum":1},
                   "arrests":{"$sum":"$arrests_made"},
                   "critical":{"$sum":{"$cond":[{"$eq":["$severity","Critical"]},1,0]}}}},
        {"$sort":{"_id":1}}
    ])
    return jsonify([{"month":r["_id"],"incidents":r["incidents"],
                     "arrests":r["arrests"],"critical":r["critical"]} for r in res])

# ── Day of week ────────────────────────────────────────────────
@app.route("/api/day_of_week")
def day_of_week():
    order = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
    res   = agg([
        {"$group":{"_id":"$day_of_week","count":{"$sum":1},
                   "arrests":{"$sum":"$arrests_made"}}},
    ])
    lookup = {r["_id"]:r for r in res}
    return jsonify([{"day":d,"count":lookup.get(d,{}).get("count",0),
                     "arrests":lookup.get(d,{}).get("arrests",0)} for d in order])

# ── Shift analysis ─────────────────────────────────────────────
@app.route("/api/shifts")
def shifts():
    res = agg([
        {"$group":{"_id":"$shift","count":{"$sum":1},
                   "arrests":{"$sum":"$arrests_made"},
                   "critical":{"$sum":{"$cond":[{"$eq":["$severity","Critical"]},1,0]}},
                   "avg_response":{"$avg":"$response_time_min"}}},
        {"$sort":{"count":-1}}
    ])
    return jsonify([{"shift":r["_id"],"count":r["count"],
                     "arrests":r["arrests"],"critical":r["critical"],
                     "avg_response":round(r["avg_response"],1)} for r in res])

# ── Location type ──────────────────────────────────────────────
@app.route("/api/locations")
def locations():
    res = agg([
        {"$group":{"_id":"$location_type","count":{"$sum":1},
                   "arrests":{"$sum":"$arrests_made"},
                   "avg_damage":{"$avg":"$property_damage_usd"}}},
        {"$sort":{"count":-1}}
    ])
    return jsonify([{"location":r["_id"],"count":r["count"],
                     "arrests":r["arrests"],
                     "avg_damage":round(r["avg_damage"],2)} for r in res])

# ── Weapon usage ───────────────────────────────────────────────
@app.route("/api/weapons")
def weapons():
    res = agg([
        {"$group":{"_id":"$weapon_used","count":{"$sum":1}}},
        {"$sort":{"count":-1}}
    ])
    return jsonify([{"weapon":r["_id"],"count":r["count"]} for r in res])

# ── Weather impact ─────────────────────────────────────────────
@app.route("/api/weather")
def weather():
    res = agg([
        {"$group":{"_id":"$weather","count":{"$sum":1},
                   "critical":{"$sum":{"$cond":[{"$eq":["$severity","Critical"]},1,0]}},
                   "arrests":{"$sum":"$arrests_made"}}},
        {"$sort":{"count":-1}}
    ])
    return jsonify([{"weather":r["_id"],"count":r["count"],
                     "critical":r["critical"],"arrests":r["arrests"]} for r in res])

# ── Victim demographics ────────────────────────────────────────
@app.route("/api/victims")
def victims():
    age = agg([
        {"$group":{"_id":"$victim_age_group","count":{"$sum":1}}},
        {"$sort":{"count":-1}}
    ])
    gender = agg([
        {"$group":{"_id":"$victim_gender","count":{"$sum":1}}}
    ])
    return jsonify({
        "age_groups": [{"age_group":r["_id"],"count":r["count"]} for r in age],
        "genders":    [{"gender":r["_id"],"count":r["count"]} for r in gender]
    })

# ── Status breakdown ───────────────────────────────────────────
@app.route("/api/status")
def status():
    res = agg([
        {"$group":{"_id":"$status","count":{"$sum":1},
                   "avg_response":{"$avg":"$response_time_min"}}},
        {"$sort":{"count":-1}}
    ])
    return jsonify([{"status":r["_id"],"count":r["count"],
                     "avg_response":round(r["avg_response"],1)} for r in res])

# ── Response time by severity ──────────────────────────────────
@app.route("/api/response_time")
def response_time():
    res = agg([
        {"$group":{"_id":"$severity",
                   "avg_response":{"$avg":"$response_time_min"},
                   "min_response":{"$min":"$response_time_min"},
                   "max_response":{"$max":"$response_time_min"}}},
        {"$sort":{"avg_response":1}}
    ])
    return jsonify([{"severity":r["_id"],
                     "avg":round(r["avg_response"],1),
                     "min":round(r["min_response"],1),
                     "max":round(r["max_response"],1)} for r in res])

# ── Property damage by crime type ─────────────────────────────
@app.route("/api/damage")
def damage():
    res = agg([
        {"$match":{"property_damage_usd":{"$gt":0}}},
        {"$group":{"_id":"$crime_type",
                   "total_damage":{"$sum":"$property_damage_usd"},
                   "avg_damage":{"$avg":"$property_damage_usd"},
                   "count":{"$sum":1}}},
        {"$sort":{"total_damage":-1}}
    ])
    return jsonify([{"crime_type":r["_id"],
                     "total_damage":round(r["total_damage"],2),
                     "avg_damage":round(r["avg_damage"],2),
                     "count":r["count"]} for r in res])

# ── Repeat offenders ───────────────────────────────────────────
@app.route("/api/repeat_offenders")
def repeat_offenders():
    res = agg([
        {"$group":{"_id":{"repeat":"$repeat_offender","crime":"$crime_type"},
                   "count":{"$sum":1}}},
        {"$sort":{"count":-1}},{"$limit":20}
    ])
    return jsonify([{"repeat":r["_id"]["repeat"],
                     "crime_type":r["_id"]["crime"],
                     "count":r["count"]} for r in res])

# ── Year comparison ────────────────────────────────────────────
@app.route("/api/yearly")
def yearly():
    res = agg([
        {"$group":{"_id":"$year","incidents":{"$sum":1},
                   "arrests":{"$sum":"$arrests_made"},
                   "damage":{"$sum":"$property_damage_usd"}}},
        {"$sort":{"_id":1}}
    ])
    return jsonify([{"year":r["_id"],"incidents":r["incidents"],
                     "arrests":r["arrests"],
                     "damage":round(r["damage"],2)} for r in res])

# ── Paginated records ──────────────────────────────────────────
@app.route("/api/records")
def records():
    page   = int(request.args.get("page",1))
    limit  = int(request.args.get("limit",50))
    search = request.args.get("search","").strip()
    filt   = request.args.get("filter","").strip()

    query = {}
    if search:
        query["$or"] = [
            {"city":       {"$regex":search,"$options":"i"}},
            {"crime_type": {"$regex":search,"$options":"i"}},
            {"district":   {"$regex":search,"$options":"i"}},
            {"status":     {"$regex":search,"$options":"i"}},
            {"crime_id":   {"$regex":search,"$options":"i"}},
        ]
    if filt and filt != "All":
        query["severity"] = filt

    total = col.count_documents(query)
    docs  = list(col.find(query,{"_id":0})
                    .skip((page-1)*limit).limit(limit))
    return jsonify({"records":docs,"total":total,
                    "page":page,"pages":(total+limit-1)//limit})

if __name__ == "__main__":
    print("🚔 Starting CrimeIQ API...")
    load_data()
    app.run(debug=True, port=5000, host="0.0.0.0")