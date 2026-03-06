"""
TripMind FastAPI Backend — v2 with OpenAI Integration
5-Agent swarm for AI-powered travel planning.

Agents 2 (Matchmaker) and 4 (Concierge) now use GPT-4o for dynamic,
real-world destination discovery and itinerary generation.
Agents 1, 3, 5 remain deterministic/structural.
"""
import os
import json
from typing import Optional, Union

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv

load_dotenv()

# OpenAI — gracefully optional so the app still runs without a key
try:
    from openai import OpenAI
    _openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY", ""))
    OPENAI_ENABLED = bool(os.getenv("OPENAI_API_KEY"))
except ImportError:
    _openai_client = None
    OPENAI_ENABLED = False

app = FastAPI(title="TripMind API", version="2.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)


# ─────────────────────────────────────────
# MODELS
# ─────────────────────────────────────────

class TripAnswers(BaseModel):
    travel_style: str
    baseball_vibe: Union[str, list[str]]
    offfield: str
    trip_length: str
    airport: str


class Game(BaseModel):
    date: str
    time: str
    matchup: str
    hot: bool

class Destination(BaseModel):
    city: str
    country: str
    flag: str
    tagline: str
    why: str
    score: int
    games: list[Game]
    flight_estimate: str
    hotel_estimate: Optional[str] = None
    ticket_estimate: Optional[str] = None
    highlights: Optional[list[str]] = None
    book_flight: Optional[str] = None
    book_hotel: Optional[str] = None
    book_tickets: Optional[str] = None

class TripResult(BaseModel):
    winner: Destination
    runner_up: Destination
    itinerary: list[dict]
    ai_powered: bool


# ─────────────────────────────────────────
# AGENT 1: INTERROGATOR (deterministic)
# ─────────────────────────────────────────

class InterrogatorAgent:
    """
    Normalizes user answers into a clean preference profile dict.
    Deterministic — no LLM needed for this step.
    """
    def run(self, answers: TripAnswers) -> dict:
        vibes = answers.baseball_vibe
        if isinstance(vibes, str):
            vibes = [vibes]

        return {
            "wants_destination_trip": answers.travel_style in ["destination", "adventure"],
            "wants_international":     answers.travel_style == "adventure",
            "wants_usa":               "team_usa" in vibes,
            "wants_passion":           "passion" in vibes,
            "wants_elite":             "elite" in vibes,
            "wants_beach":             answers.offfield in ["beach", "any"],
            "wants_nightlife":         answers.offfield in ["city", "any"],
            "weekend_only":            answers.trip_length == "weekend",
            "can_stay_for_finals":     answers.trip_length == "all_in",
            "home_airport":            answers.airport.upper().strip(),
            "raw_answers":             answers.model_dump(),
        }


# ─────────────────────────────────────────
# AGENT 2: DESTINATION MATCHMAKER (GPT-4o)
# ─────────────────────────────────────────

# Seed data used both as context for the LLM and as fallback
DESTINATIONS_SEED = [
    {
        "id": "san_juan",
        "city": "San Juan", "country": "Puerto Rico", "flag": "\U0001f1f5\U0001f1f7",
        "tagline": "The loudest crowd in all of pool play",
        "games": [
            {"date": "Sat, Mar 7", "time": "7:00 PM", "matchup": "Panama vs. Puerto Rico", "hot": True},
            {"date": "Sun, Mar 8", "time": "12:00 PM", "matchup": "Colombia vs. Cuba", "hot": False},
        ],
        "highlights": ["Old San Juan", "El Morro fort", "Condado Beach", "La Factoria bar", "El Jibarito restaurant"],
        "book_flight":  "https://www.google.com/flights#search;f={airport};t=SJU;d=2026-03-07;r=2026-03-08",
        "book_hotel":   "https://www.booking.com/search.html?city=San+Juan",
        "book_tickets": "https://worldbaseballclassic.prticket.com/events/worldbaseballclassic",
        "flight_estimate": "$128-$180 RT",
        "hotel_estimate":  "$150-$300/night",
        "ticket_estimate": "$50-$187",
    },
    {
        "id": "houston",
        "city": "Houston", "country": "Texas, USA", "flag": "\U0001f1fa\U0001f1f8",
        "tagline": "Watch Team USA on prime time Saturday",
        "games": [
            {"date": "Sat, Mar 7", "time": "7:00 PM", "matchup": "Great Britain vs. USA", "hot": True},
            {"date": "Sun, Mar 8", "time": "7:00 PM", "matchup": "Brazil vs. Mexico", "hot": False},
        ],
        "highlights": ["Minute Maid Park", "World-class BBQ", "Montrose bars", "Space Center Houston"],
        "book_flight":  "https://www.google.com/flights#search;f={airport};t=IAH;d=2026-03-07;r=2026-03-08",
        "book_hotel":   "https://www.booking.com/search.html?city=Houston",
        "book_tickets": "https://www.ticketmaster.com/search?q=World+Baseball+Classic+Houston",
        "flight_estimate": "$88-$150 RT",
        "hotel_estimate":  "$120-$250/night",
        "ticket_estimate": "$30-$150",
    },
    {
        "id": "miami",
        "city": "Miami", "country": "Florida, USA", "flag": "\U0001f30a",
        "tagline": "Pool play now + WBC Finals March 13-17",
        "games": [
            {"date": "Sat, Mar 7", "time": "7:00 PM", "matchup": "Israel vs. Venezuela", "hot": True},
            {"date": "Sun, Mar 8", "time": "12:00 PM", "matchup": "Netherlands vs. Dominican Republic", "hot": False},
        ],
        "highlights": ["South Beach", "Wynwood Walls", "Little Havana", "LoanDepot Park", "Ocean Drive nightlife"],
        "book_flight":  "https://www.google.com/flights#search;f={airport};t=MIA;d=2026-03-07;r=2026-03-08",
        "book_hotel":   "https://www.booking.com/search.html?city=Miami",
        "book_tickets": "https://www.ticketmaster.com/search?q=World+Baseball+Classic+Miami",
        "flight_estimate": "$100-$200 RT",
        "hotel_estimate":  "$180-$400/night",
        "ticket_estimate": "$30-$200",
    },
    {
        "id": "tokyo",
        "city": "Tokyo", "country": "Japan", "flag": "\U0001f1ef\U0001f1f5",
        "tagline": "The most passionate baseball nation on earth",
        "games": [
            {"date": "Sat, Mar 7", "time": "6:00 PM JST", "matchup": "Japan vs. Czech Republic", "hot": True},
            {"date": "Sun, Mar 8", "time": "12:00 PM JST", "matchup": "South Korea vs. Australia", "hot": True},
        ],
        "highlights": ["Tokyo Dome", "Shibuya crossing", "Shinjuku izakayas", "Tsukiji market", "Mount Fuji day trip"],
        "book_flight":  "https://www.google.com/flights#search;f={airport};t=NRT;d=2026-03-06;r=2026-03-09",
        "book_hotel":   "https://www.booking.com/search.html?city=Tokyo",
        "book_tickets": "https://www.ticketmaster.com/search?q=World+Baseball+Classic+Tokyo",
        "flight_estimate": "$900-$1,800 RT",
        "hotel_estimate":  "$100-$250/night",
        "ticket_estimate": "$40-$200",
    },
    {
        "id": "mexico_city",
        "city": "Mexico City", "country": "Mexico", "flag": "\U0001f1f2\U0001f1fd",
        "tagline": "Electric Latin atmosphere at Alfredo Harp Helu Stadium",
        "games": [
            {"date": "Sat, Mar 7", "time": "8:00 PM CST", "matchup": "Mexico vs. Canada", "hot": True},
            {"date": "Sun, Mar 8", "time": "5:00 PM CST", "matchup": "Dominican Republic vs. USA", "hot": True},
        ],
        "highlights": ["Estadio Alfredo Harp Helu", "Polanco dining", "Chapultepec Park", "Condesa nightlife", "Street tacos al pastor"],
        "book_flight":  "https://www.google.com/flights#search;f={airport};t=MEX;d=2026-03-07;r=2026-03-08",
        "book_hotel":   "https://www.booking.com/search.html?city=Mexico+City",
        "book_tickets": "https://www.ticketmaster.com.mx/search?q=World+Baseball+Classic",
        "flight_estimate": "$200-$450 RT",
        "hotel_estimate":  "$90-$200/night",
        "ticket_estimate": "$30-$120",
    },
    {
        "id": "santo_domingo",
        "city": "Santo Domingo", "country": "Dominican Republic", "flag": "\U0001f1e9\U0001f1f4",
        "tagline": "Caribbean heat — DR is built different at the WBC",
        "games": [
            {"date": "Sat, Mar 7", "time": "7:00 PM AST", "matchup": "Dominican Republic vs. Nicaragua", "hot": True},
            {"date": "Sun, Mar 8", "time": "2:00 PM AST", "matchup": "Venezuela vs. Italy", "hot": False},
        ],
        "highlights": ["Estadio Quisqueya", "Zona Colonial", "Malecon seafront", "El Conde street food", "Caribbean beach day"],
        "book_flight":  "https://www.google.com/flights#search;f={airport};t=SDQ;d=2026-03-07;r=2026-03-08",
        "book_hotel":   "https://www.booking.com/search.html?city=Santo+Domingo",
        "book_tickets": "https://www.ticketmaster.com/search?q=World+Baseball+Classic+Santo+Domingo",
        "flight_estimate": "$180-$350 RT",
        "hotel_estimate":  "$80-$200/night",
        "ticket_estimate": "$20-$80",
    },
]


MATCHMAKER_SYSTEM_PROMPT = """
You are DestinationMatchmaker, an AI travel agent specializing in sports travel and the 2026 World Baseball Classic.

Given a user preference profile and a list of available WBC host cities with their game schedules, your job is to:
1. Rank all destinations from best to worst match for this specific user.
2. For each destination, assign a score from 0–99 based on how well it matches the user's preferences.
3. Write a compelling, personalized "why" paragraph (2-3 sentences) for the top pick that sells them on going.
4. Be direct and confident in your recommendation.

The current date is March 5, 2026. The WBC pool play is happening this weekend (March 7-8).

Respond with ONLY valid JSON in this exact format — no markdown, no extra text:
{
  "ranked": [
    {
      "id": "<destination_id>",
      "score": <number 0-99>,
      "why": "<personalized 2-3 sentence pitch>"
    }
  ]
}
"""

MATCHMAKER_FALLBACK_SCORES = {
    "san_juan":      {"passion": 30, "elite": 20, "destination": 25, "beach": 15},
    "houston":       {"usa": 35, "domestic": 20, "nightlife": 10, "elite": 10},
    "miami":         {"nightlife": 30, "destination": 20, "finals": 25, "beach": 10},
    "tokyo":         {"elite": 35, "international": 30, "destination": 20},
    "mexico_city":   {"passion": 25, "elite": 15, "destination": 15, "nightlife": 10},
    "santo_domingo": {"passion": 25, "beach": 20, "destination": 15, "elite": 10},
}


class DestinationMatchmakerAgent:
    """
    Uses GPT-4o to intelligently rank destinations based on the user's profile.
    Falls back to deterministic scoring if OpenAI is unavailable.
    """
    def run(self, profile: dict) -> tuple[list[dict], bool]:
        if OPENAI_ENABLED and _openai_client:
            return self._run_llm(profile)
        else:
            return self._run_fallback(profile), False

    def _run_llm(self, profile: dict) -> tuple[list[dict], bool]:
        user_message = f"""
User preference profile:
{json.dumps(profile, indent=2, default=str)}

Available WBC destinations this weekend:
{json.dumps([{"id": d["id"], "city": d["city"], "country": d["country"], "tagline": d["tagline"], "games": d["games"]} for d in DESTINATIONS_SEED], indent=2)}

Rank these destinations for this specific user.
"""
        try:
            response = _openai_client.chat.completions.create(
                model="gpt-4o",
                messages=[
                    {"role": "system", "content": MATCHMAKER_SYSTEM_PROMPT},
                    {"role": "user", "content": user_message},
                ],
                temperature=0.7,
                max_tokens=600,
                response_format={"type": "json_object"},
            )
            raw = json.loads(response.choices[0].message.content)
            ranked_ids = {r["id"]: r for r in raw["ranked"]}

            # Merge LLM output back into seed data
            result = []
            for dest in DESTINATIONS_SEED:
                if dest["id"] in ranked_ids:
                    llm_data = ranked_ids[dest["id"]]
                    result.append({
                        **dest,
                        "computed_score": llm_data["score"],
                        "why": llm_data["why"],
                    })
            result.sort(key=lambda x: x["computed_score"], reverse=True)
            return result, True

        except Exception as e:
            print(f"[Matchmaker] OpenAI error: {e} — falling back to heuristic scoring")
            return self._run_fallback(profile), False

    def _run_fallback(self, profile: dict) -> list[dict]:
        scored = []
        for dest in DESTINATIONS_SEED:
            score = 50
            weights = MATCHMAKER_FALLBACK_SCORES.get(dest["id"], {})
            if profile["wants_passion"]           and "passion" in weights:    score += weights["passion"]
            if profile["wants_elite"]             and "elite" in weights:      score += weights["elite"]
            if profile["wants_usa"]               and "usa" in weights:        score += weights["usa"]
            if profile["wants_destination_trip"]  and "destination" in weights: score += weights["destination"]
            if profile["wants_beach"]             and "beach" in weights:      score += weights["beach"]
            if profile["wants_nightlife"]         and "nightlife" in weights:  score += weights["nightlife"]
            if profile["can_stay_for_finals"]     and "finals" in weights:     score += weights["finals"]

            why_map = {
                "san_juan": "Puerto Rican fans treat the WBC like a World Cup match. Saturday night's Panama vs. Puerto Rico game at Estadio Hiram Bithorn will be the most electric atmosphere of your entire life.",
                "houston":  "The USA vs. Great Britain game on Saturday night at Minute Maid Park is one of the most-watched games of pool play. Houston is an easy domestic trip with affordable direct flights.",
                "miami":    "LoanDepot Park hosts Pool D and the entire knockout rounds. Stay through March 13-17 for the semifinals and championship. Miami's nightlife is world-class.",
            }
            scored.append({
                **dest,
                "computed_score": min(score, 99),
                "why": why_map.get(dest["id"], ""),
            })
        return sorted(scored, key=lambda x: x["computed_score"], reverse=True)


# ─────────────────────────────────────────
# AGENT 3: LOGISTICS (deterministic)
# ─────────────────────────────────────────

class LogisticsAgent:
    """
    Injects user's home airport into booking links.
    In production: calls Amadeus / Skyscanner for live pricing.
    """
    def run(self, ranked: list[dict], airport: str) -> list[dict]:
        return [
            {**d, "book_flight": d.get("book_flight", "").replace("{airport}", airport)}
            for d in ranked
        ]


# ─────────────────────────────────────────
# AGENT 4: LOCAL CONCIERGE (GPT-4o)
# ─────────────────────────────────────────

CONCIERGE_SYSTEM_PROMPT = """
You are LocalConcierge, a hyper-local travel expert for the 2026 World Baseball Classic.

Given a winning destination and user preferences, generate a detailed day-by-day weekend itinerary.
Be specific: include timing, real restaurant names, local bar names, neighborhoods, and baseball game details.
The travel dates are March 6-8, 2026 (fly in Friday evening, leave Sunday night).

Respond with ONLY valid JSON — no markdown, no extra text:
{
  "itinerary": [
    {
      "day": "Friday",
      "items": [
        {"time": "6:00 PM", "activity": "description of activity"}
      ]
    }
  ]
}
"""

# Fallback itinerary templates (used if OpenAI unavailable)
ITINERARY_TEMPLATES = {
    "san_juan": [
        {"day": "Friday", "items": [
            {"time": "Depart", "activity": "✈️ Evening flight from {airport} → SJU (~3.5 hrs)"},
            {"time": "~10 PM",  "activity": "🏨 Check in — Old San Juan or Condado hotel"},
            {"time": "Late",    "activity": "🍹 Late drink on Calle San Sebastián"},
        ]},
        {"day": "Saturday", "items": [
            {"time": "Morning", "activity": "🏰 Walk Old San Juan — El Morro fort, colorful streets, coffee"},
            {"time": "12 PM",   "activity": "⚾ Optional: Colombia vs. Canada at Hiram Bithorn"},
            {"time": "Lunch",   "activity": "🍽️ Mofongo at El Jibarito (Calle Sol 276)"},
            {"time": "7 PM",    "activity": "🔥 PRIORITY: Panama vs. Puerto Rico — arrive 45 min early!"},
            {"time": "~10 PM",  "activity": "🎉 Post-game bar crawl — La Factoria on Calle San Sebastián"},
        ]},
        {"day": "Sunday", "items": [
            {"time": "Morning", "activity": "🏖️ Condado Beach or Isla Verde"},
            {"time": "12 PM",   "activity": "⚾ Colombia vs. Cuba — elite baseball, incredible Cuban squad"},
            {"time": "8–10 PM", "activity": "✈️ Evening flight home from SJU"},
        ]},
    ],
    "houston": [
        {"day": "Friday", "items": [
            {"time": "Depart",  "activity": "✈️ Evening flight from {airport} → IAH (~3 hrs)"},
            {"time": "Evening", "activity": "🍖 Dinner at Killen's BBQ or Truth BBQ — Houston's best"},
        ]},
        {"day": "Saturday", "items": [
            {"time": "Afternoon", "activity": "🚀 Space Center Houston (30 min from Minute Maid)"},
            {"time": "7 PM",      "activity": "🔥 USA vs. Great Britain — Minute Maid Park, arrive 45 min early"},
            {"time": "Late",      "activity": "🎸 Montrose bar district — Poison Girl or Flying Saucer"},
        ]},
        {"day": "Sunday", "items": [
            {"time": "Morning",  "activity": "☕ Brunch in The Heights — Common Bond Bistro"},
            {"time": "7 PM",     "activity": "⚾ Brazil vs. Mexico — Mexico fans bring serious energy"},
            {"time": "Evening",  "activity": "✈️ Flight home from IAH"},
        ]},
    ],
    "miami": [
        {"day": "Friday", "items": [
            {"time": "Depart",  "activity": "✈️ Evening flight from {airport} → MIA (~2.5 hrs)"},
            {"time": "Evening", "activity": "🌊 Check into South Beach hotel — hit Ocean Drive"},
        ]},
        {"day": "Saturday", "items": [
            {"time": "Morning",   "activity": "🏖️ South Beach morning walk — Joe's Stone Crab for lunch"},
            {"time": "7 PM",      "activity": "🔥 Israel vs. Venezuela at LoanDepot Park — huge Latin crowd"},
            {"time": "Late",      "activity": "🎶 Wynwood nightlife — Ball & Chain in Little Havana"},
        ]},
        {"day": "Sunday", "items": [
            {"time": "Morning",  "activity": "🧇 Brunch at Yardbird Southern Table, South Beach"},
            {"time": "12 PM",    "activity": "⚾ Netherlands vs. Dominican Republic — bring earplugs for DR fans"},
            {"time": "Evening",  "activity": "✈️ Flight home from MIA"},
        ]},
    ],
}


class LocalConciergeAgent:
    """
    Uses GPT-4o to generate a hyper-local, personalized day-by-day itinerary.
    Falls back to static templates if OpenAI is unavailable.
    """
    def run(self, winner: dict, profile: dict) -> tuple[list[dict], bool]:
        if OPENAI_ENABLED and _openai_client:
            return self._run_llm(winner, profile)
        else:
            return self._run_fallback(winner, profile["home_airport"]), False

    def _run_llm(self, winner: dict, profile: dict) -> tuple[list[dict], bool]:
        user_message = f"""
Winner destination: {winner['city']}, {winner['country']}
Home airport: {profile['home_airport']}
User wants beach: {profile['wants_beach']}
User wants nightlife: {profile['wants_nightlife']}
Weekend only: {profile['weekend_only']}

Games to include:
{json.dumps(winner.get('games', []), indent=2)}

Create a detailed Friday–Sunday itinerary. Include specific venue names, neighborhoods, and realistic timing.
"""
        try:
            response = _openai_client.chat.completions.create(
                model="gpt-4o",
                messages=[
                    {"role": "system", "content": CONCIERGE_SYSTEM_PROMPT},
                    {"role": "user", "content": user_message},
                ],
                temperature=0.8,
                max_tokens=800,
                response_format={"type": "json_object"},
            )
            data = json.loads(response.choices[0].message.content)
            return data["itinerary"], True
        except Exception as e:
            print(f"[Concierge] OpenAI error: {e} — using template")
            return self._run_fallback(winner, profile["home_airport"]), False

    def _run_fallback(self, winner: dict, airport: str) -> list[dict]:
        template = ITINERARY_TEMPLATES.get(winner["id"], [])
        return [
            {
                "day": day["day"],
                "items": [
                    {**item, "activity": item["activity"].replace("{airport}", airport)}
                    for item in day["items"]
                ],
            }
            for day in template
        ]


# ─────────────────────────────────────────
# AGENT 5: PRESENTATION (deterministic)
# ─────────────────────────────────────────

class PresentationAgent:
    def run(self, ranked: list[dict], itinerary: list[dict], ai_powered: bool) -> dict:
        def to_dest(d: dict) -> dict:
            return {
                "city":            d["city"],
                "country":         d["country"],
                "flag":            d["flag"],
                "tagline":         d["tagline"],
                "why":             d.get("why", ""),
                "score":           d["computed_score"],
                "games":           d["games"],
                "flight_estimate": d.get("flight_estimate", ""),
                "hotel_estimate":  d.get("hotel_estimate"),
                "ticket_estimate": d.get("ticket_estimate"),
                "highlights":      d.get("highlights"),
                "book_flight":     d.get("book_flight"),
                "book_hotel":      d.get("book_hotel"),
                "book_tickets":    d.get("book_tickets"),
            }
        return {
            "winner":     to_dest(ranked[0]),
            "runner_up":  to_dest(ranked[1]),
            "itinerary":  itinerary,
            "ai_powered": ai_powered,
        }


# ─────────────────────────────────────────
# ORCHESTRATOR
# ─────────────────────────────────────────

@app.post("/plan")
def plan_trip(answers: TripAnswers):
    """
    Runs the full 5-agent pipeline and returns a personalized trip plan.
    GPT-4o is used for Agents 2 and 4 when OPENAI_API_KEY is set.
    """
    # Agent 1
    profile = InterrogatorAgent().run(answers)

    # Agent 2 — GPT-4o if available
    ranked, matchmaker_ai = DestinationMatchmakerAgent().run(profile)

    # Agent 3
    ranked = LogisticsAgent().run(ranked, profile["home_airport"])

    # Agent 4 — GPT-4o if available
    itinerary, concierge_ai = LocalConciergeAgent().run(ranked[0], profile)

    # Agent 5
    result = PresentationAgent().run(ranked, itinerary, matchmaker_ai or concierge_ai)

    return result


@app.get("/health")
def health():
    return {
        "status": "ok",
        "agents": 5,
        "openai_enabled": OPENAI_ENABLED,
        "model": "gpt-4o" if OPENAI_ENABLED else "heuristic-fallback",
    }
