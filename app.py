
from flask import Flask, render_template, request, jsonify, send_file
from datetime import datetime
import io, json

app = Flask(__name__)

CITY_DATA = {
    "goa": {
        "places": ["Baga Beach", "Calangute Beach", "Fort Aguada", "Anjuna", "Panaji", "Dona Paula"],
        "food": ["Goan fish curry", "Pav bhaji", "Bebinca"],
        "travel": 500
    },
    "mumbai": {
        "places": ["Gateway of India", "Marine Drive", "Colaba", "Siddhivinayak Temple", "Juhu Beach", "Elephanta Caves"],
        "food": ["Vada pav", "Misal pav", "Pav bhaji"],
        "travel": 450
    },
    "pune": {
        "places": ["Shaniwar Wada", "Aga Khan Palace", "Sinhagad Fort", "Pataleshwar Cave Temple", "FC Road", "Khadakwasla"],
        "food": ["Misal pav", "Mastani", "Bhakri-Pithla"],
        "travel": 350
    },
    "delhi": {
        "places": ["India Gate", "Red Fort", "Qutub Minar", "Humayun's Tomb", "Lotus Temple", "Chandni Chowk"],
        "food": ["Chole bhature", "Paratha", "Chaat"],
        "travel": 550
    },
    "jaipur": {
        "places": ["Amber Fort", "Hawa Mahal", "City Palace", "Jantar Mantar", "Jal Mahal", "Nahargarh Fort"],
        "food": ["Dal baati churma", "Pyaaz kachori", "Ghewar"],
        "travel": 500
    },
    "hyderabad": {
        "places": ["Charminar", "Golconda Fort", "Hussain Sagar", "Salar Jung Museum", "Qutb Shahi Tombs", "Laad Bazaar"],
        "food": ["Hyderabadi biryani", "Haleem", "Osmania biscuit"],
        "travel": 450
    },
    "bangalore": {
        "places": ["Lalbagh", "Bangalore Palace", "Cubbon Park", "Vidhana Soudha", "ISKCON Temple", "MG Road"],
        "food": ["Masala dosa", "Idli-vada", "Filter coffee"],
        "travel": 450
    },
    "agra": {
        "places": ["Taj Mahal", "Agra Fort", "Mehtab Bagh", "Itmad-ud-Daulah", "Sadar Bazaar"],
        "food": ["Petha", "Bedai", "Mughlai food"],
        "travel": 450
    }
}

INTEREST_KEYWORDS = {
    "history": ["fort", "palace", "museum", "heritage", "wada", "red fort"],
    "nature": ["beach", "park", "garden", "lake", "fort", "hill"],
    "food": ["food", "market", "street", "restaurant"],
    "shopping": ["market", "bazaar", "colaba", "fc road", "mg road"],
    "spiritual": ["temple", "church", "mosque", "gurudwara"],
    "adventure": ["fort", "hill", "caves", "trek"]
}

def money(v):
    return f"₹{int(round(v)):,}"

def classify_interests(interests):
    text = interests.lower()
    selected = []
    for name, words in INTEREST_KEYWORDS.items():
        if any(w in text for w in words) or name in text:
            selected.append(name)
    return selected or ["sightseeing"]

def build_itinerary(destination, days, budget, interests):
    key = destination.strip().lower()
    data = CITY_DATA.get(key)
    if not data:
        # Generic fallback keeps the app usable for any destination.
        data = {
            "places": [f"{destination} City Centre", f"{destination} Main Market",
                       f"{destination} Heritage/Sightseeing Area", f"{destination} Local Attraction",
                       f"{destination} Nature Spot", f"{destination} Sunset/Viewpoint"],
            "food": ["Local breakfast", "Local lunch", "Local dinner"],
            "travel": 500
        }

    places = data["places"]
    selected = classify_interests(interests)
    per_day = budget / max(days, 1)
    hotel = per_day * 0.38
    food = per_day * 0.22
    local = per_day * 0.12
    activities = per_day * 0.18
    misc = per_day * 0.10

    result = []
    for i in range(days):
        p1 = places[(i * 2) % len(places)]
        p2 = places[(i * 2 + 1) % len(places)]
        theme = selected[i % len(selected)].title()
        result.append({
            "day": i + 1,
            "theme": theme,
            "morning": f"8:00 AM – Breakfast and start with {p1}.",
            "afternoon": f"12:30 PM – Lunch, then explore {p2}.",
            "evening": f"5:00 PM – Relax, local shopping/food and a nearby evening spot.",
            "cost": round(hotel + food + local + activities + misc, 2),
            "tips": "Keep some buffer for entry fees and unexpected local transport."
        })

    total = sum(x["cost"] for x in result)
    # Keep total within the requested budget by scaling displayed estimates.
    if total > budget:
        scale = budget / total
        for x in result:
            x["cost"] = round(x["cost"] * scale, 2)
        total = sum(x["cost"] for x in result)

    return {
        "destination": destination.strip().title(),
        "days": days,
        "budget": budget,
        "interests": interests.strip(),
        "interest_tags": selected,
        "itinerary": result,
        "estimated_total": round(total, 2),
        "budget_remaining": round(max(0, budget - total), 2),
        "generated_at": datetime.now().strftime("%d %b %Y, %I:%M %p")
    }

@app.route("/")
def index():
    return render_template("index.html")

@app.post("/api/plan")
def plan():
    data = request.get_json(silent=True) or {}
    destination = data.get("destination", "").strip()
    interests = data.get("interests", "").strip()
    try:
        days = int(data.get("days", 0))
        budget = float(data.get("budget", 0))
    except (ValueError, TypeError):
        return jsonify({"error": "Days and budget must be valid numbers."}), 400

    if not destination:
        return jsonify({"error": "Please enter a destination."}), 400
    if days < 1 or days > 30:
        return jsonify({"error": "Days must be between 1 and 30."}), 400
    if budget < 1000:
        return jsonify({"error": "Please enter a realistic total budget of at least ₹1,000."}), 400
    if not interests:
        interests = "sightseeing, food"

    return jsonify(build_itinerary(destination, days, budget, interests))

@app.post("/api/export-text")
def export_text():
    data = request.get_json(silent=True) or {}
    if not data:
        return jsonify({"error": "No itinerary data supplied."}), 400
    lines = [
        "TRAVEL PLANNER CHATBOT",
        f"Destination: {data.get('destination', '')}",
        f"Duration: {data.get('days', '')} days",
        f"Budget: ₹{data.get('budget', 0):,.0f}",
        f"Interests: {data.get('interests', '')}",
        "",
        "DAY-WISE ITINERARY"
    ]
    for d in data.get("itinerary", []):
        lines += [
            f"\nDay {d['day']} – {d['theme']}",
            d["morning"], d["afternoon"], d["evening"],
            f"Estimated cost: ₹{d['cost']:,.0f}",
            f"Tip: {d['tips']}"
        ]
    lines += [
        "",
        f"Estimated total: ₹{data.get('estimated_total', 0):,.0f}",
        f"Budget remaining: ₹{data.get('budget_remaining', 0):,.0f}",
        "",
        "Note: Costs are illustrative estimates and should be checked before booking."
    ]
    blob = io.BytesIO("\n".join(lines).encode("utf-8"))
    return send_file(blob, as_attachment=True, download_name="travel_itinerary.txt", mimetype="text/plain")

if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)
