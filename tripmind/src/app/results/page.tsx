"use client";
import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";

// Fallback data if no API result in session storage
const FALLBACK = {
    winner: {
        city: "San Juan", country: "Puerto Rico", flag: "🇵🇷",
        tagline: "The loudest crowd in all of pool play",
        why: "Puerto Rican fans treat the WBC like a World Cup match. Saturday night's Panama vs. Puerto Rico game at Estadio Hiram Bithorn will be the most electric atmosphere of your entire life.",
        score: 98,
        games: [
            { date: "Sat, Mar 7", time: "7:00 PM", matchup: "🇵🇦 Panama vs. Puerto Rico 🇵🇷", hot: true },
            { date: "Sun, Mar 8", time: "12:00 PM", matchup: "🇨🇴 Colombia vs. Cuba 🇨🇺", hot: false },
        ],
        flight_estimate: "$128–$180 RT",
        hotel_estimate: "$150–$300/night",
        ticket_estimate: "$50–$187",
        highlights: ["Old San Juan", "El Morro fort", "Condado Beach", "La Factoria bar", "El Jibarito restaurant"],
        book_flight: "https://www.google.com/flights#search;f=RDU;t=SJU;d=2026-03-07;r=2026-03-08",
        book_hotel: "https://www.booking.com/search.html?city=San+Juan",
        book_tickets: "https://worldbaseballclassic.prticket.com/events/worldbaseballclassic",
    },
    runner_up: {
        city: "Houston", country: "Texas, USA", flag: "🤠",
        tagline: "Watch Team USA on prime time",
        score: 82,
        why: "",
        games: [
            { date: "Sat, Mar 7", time: "7:00 PM", matchup: "🇬🇧 Great Britain vs. USA 🇺🇸", hot: true },
        ],
        flight_estimate: "$88–$150 RT",
    },
    itinerary: [] as { day: string; items: { time: string; activity: string }[] }[],
    ai_powered: false,
};

type TripData = typeof FALLBACK;

export default function ResultsPage() {
    const router = useRouter();
    const [result, setResult] = useState<TripData | null>(null);
    const [revealed, setRevealed] = useState(false);
    const [tab, setTab] = useState<"itinerary" | "logistics" | "dayplan">("itinerary");

    useEffect(() => {
        const raw = sessionStorage.getItem("tripResult");
        if (!raw) { router.push("/plan"); return; }
        try {
            const parsed = JSON.parse(raw);
            // Use real API data if it has a winner, else fallback
            setResult(parsed?.winner ? parsed : FALLBACK);
        } catch {
            setResult(FALLBACK);
        }
        setTimeout(() => setRevealed(true), 300);
    }, [router]);

    if (!result) return null;
    const { winner, runner_up } = result;
    const itinerary = result.itinerary || [];
    const hasDayPlan = itinerary.length > 0;

    return (
        <div className={`min-h-screen relative z-10 transition-opacity duration-700 ${revealed ? "opacity-100" : "opacity-0"}`}>
            {/* NAV */}
            <nav className="fixed top-0 left-0 right-0 z-50 flex items-center justify-between px-8 py-5 glass border-b border-white/5">
                <a href="/" className="flex items-center gap-2">
                    <span className="text-xl">⚾</span>
                    <span className="font-display font-bold text-gold">WBC Agent Planner</span>
                </a>
                <button onClick={() => router.push("/plan")} className="btn-secondary px-4 py-2 rounded-full text-sm">
                    ↺ Start Over
                </button>
            </nav>

            <div className="max-w-4xl mx-auto px-6 pt-28 pb-20">

                {/* WINNER BANNER */}
                <div className="text-center mb-12 slide-up">
                    <div className="inline-flex items-center gap-2 glass border border-gold/30 rounded-full px-5 py-2 mb-5 text-sm text-gold font-semibold">
                        {result.ai_powered
                            ? "✨ Powered by GPT-4o — your AI travel team has spoken"
                            : "✨ Your AI travel team has spoken"}
                    </div>
                    <h1 className="font-display text-5xl font-black mb-4">
                        You&apos;re going to <span className="gradient-text">{winner.city}</span> {winner.flag}
                    </h1>
                    <p className="text-text-muted text-lg max-w-xl mx-auto">{winner.tagline}</p>
                </div>

                {/* WINNER CARD */}
                <div className="glass rounded-3xl border border-gold/20 overflow-hidden mb-8 slide-up">
                    {/* Score header */}
                    <div className="bg-gradient-to-r from-yellow-500/20 to-purple-500/20 px-8 py-4 flex items-center justify-between border-b border-white/10">
                        <div className="flex items-center gap-3">
                            <span className="text-3xl">{winner.flag}</span>
                            <div>
                                <div className="font-black text-xl">{winner.city}, {winner.country}</div>
                                <div className="text-text-muted text-sm">{winner.tagline}</div>
                            </div>
                        </div>
                        <div className="text-center">
                            <div className="text-3xl font-black text-gold">{winner.score}</div>
                            <div className="text-xs text-text-muted">AI Match Score</div>
                        </div>
                    </div>

                    {/* Tabs */}
                    <div className="flex border-b border-white/10">
                        {([
                            { id: "itinerary", label: "📅 Why This Trip" },
                            ...(hasDayPlan ? [{ id: "dayplan", label: "🗓️ Day Plan" }] : []),
                            { id: "logistics", label: "✈️ Logistics" },
                        ] as { id: "itinerary" | "logistics" | "dayplan"; label: string }[]).map((t) => (
                            <button
                                key={t.id}
                                onClick={() => setTab(t.id)}
                                className={`flex-1 py-4 text-sm font-semibold transition-colors ${tab === t.id ? "text-gold border-b-2 border-gold" : "text-text-muted hover:text-white"
                                    }`}
                            >
                                {t.label}
                            </button>
                        ))}
                    </div>

                    <div className="p-8">
                        {/* WHY THIS TRIP */}
                        {tab === "itinerary" && (
                            <div className="slide-up">
                                <div className="mb-8">
                                    <h3 className="font-bold text-gold uppercase text-xs tracking-widest mb-4">Why this trip?</h3>
                                    <p className="text-text-muted leading-relaxed">{winner.why}</p>
                                </div>
                                <div className="mb-8">
                                    <h3 className="font-bold text-gold uppercase text-xs tracking-widest mb-4">Weekend Games</h3>
                                    <div className="space-y-3">
                                        {winner.games.map((g, i) => (
                                            <div key={i} className={`rounded-2xl p-4 flex items-center justify-between ${g.hot ? "bg-gold/10 border border-gold/30" : "glass border border-white/10"}`}>
                                                <div>
                                                    <div className={`font-bold ${g.hot ? "text-gold" : "text-white"}`}>{g.matchup}</div>
                                                    <div className="text-text-muted text-sm">{g.date} · {g.time}</div>
                                                </div>
                                                {g.hot && <span className="text-gold text-sm font-bold">🔥 PRIORITY</span>}
                                            </div>
                                        ))}
                                    </div>
                                </div>
                                {winner.highlights && (
                                    <div>
                                        <h3 className="font-bold text-gold uppercase text-xs tracking-widest mb-4">Can&apos;t Miss While You&apos;re There</h3>
                                        <div className="flex flex-wrap gap-2">
                                            {winner.highlights.map((h) => (
                                                <span key={h} className="glass rounded-full px-4 py-2 text-sm border border-white/10">{h}</span>
                                            ))}
                                        </div>
                                    </div>
                                )}
                            </div>
                        )}

                        {/* DAY PLAN (AI-generated) */}
                        {tab === "dayplan" && hasDayPlan && (
                            <div className="slide-up space-y-8">
                                {itinerary.map((day) => (
                                    <div key={day.day}>
                                        <h3 className="font-bold text-gold uppercase text-xs tracking-widest mb-4">{day.day}</h3>
                                        <div className="space-y-3">
                                            {day.items.map((item, i) => (
                                                <div key={i} className="glass rounded-2xl p-4 flex gap-4 border border-white/10">
                                                    <div className="text-text-muted text-sm font-mono w-20 flex-shrink-0 pt-0.5">{item.time}</div>
                                                    <div className="text-sm leading-relaxed">{item.activity}</div>
                                                </div>
                                            ))}
                                        </div>
                                    </div>
                                ))}
                            </div>
                        )}

                        {/* LOGISTICS */}
                        {tab === "logistics" && (
                            <div className="slide-up">
                                <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-8">
                                    {[
                                        { label: "Flights (RT)", value: winner.flight_estimate, icon: "✈️" },
                                        { label: "Hotel/night", value: winner.hotel_estimate, icon: "🏨" },
                                        { label: "Game tickets", value: winner.ticket_estimate, icon: "🎫" },
                                    ].map((item) => (
                                        <div key={item.label} className="glass rounded-2xl p-5 text-center border border-white/10">
                                            <div className="text-3xl mb-2">{item.icon}</div>
                                            <div className="font-black text-xl text-gold">{item.value}</div>
                                            <div className="text-text-muted text-sm">{item.label}</div>
                                        </div>
                                    ))}
                                </div>
                                <div className="space-y-3">
                                    <h3 className="font-bold text-gold uppercase text-xs tracking-widest mb-4">Book It Now</h3>
                                    {[
                                        { href: winner.book_flight, icon: "✈️", label: "Find Flights on Google Flights", sub: `Est. ${winner.flight_estimate} round-trip`, gold: false },
                                        { href: winner.book_hotel, icon: "🏨", label: "Browse Hotels on Booking.com", sub: `${winner.city} — best neighborhoods`, gold: false },
                                        { href: winner.book_tickets, icon: "🎫", label: "Buy Game Tickets", sub: "Official WBC ticketing platform", gold: true },
                                    ].map((link) => (
                                        <a key={link.label} href={link.href} target="_blank" rel="noopener noreferrer"
                                            className={`block glass rounded-2xl p-4 border transition-all hover:-translate-y-0.5 group ${link.gold ? "border-gold/20 hover:border-gold/50 bg-gold/5" : "border-white/10 hover:border-gold/30"}`}>
                                            <div className="flex items-center gap-4">
                                                <span className="text-2xl">{link.icon}</span>
                                                <div>
                                                    <div className={`font-bold group-hover:text-gold transition-colors ${link.gold ? "text-gold" : ""}`}>{link.label}</div>
                                                    <div className="text-text-muted text-sm">{link.sub}</div>
                                                </div>
                                                <span className={`ml-auto font-bold ${link.gold ? "text-gold" : "text-text-muted"}`}>↗</span>
                                            </div>
                                        </a>
                                    ))}
                                </div>
                            </div>
                        )}
                    </div>
                </div>

                {/* PDF EXPORT — wired to /checkout */}
                <div className="glass rounded-3xl border border-gold/20 p-8 mb-8">
                    <div className="flex flex-col md:flex-row items-center gap-6">
                        <div className="flex-1 text-center md:text-left">
                            <div className="text-4xl mb-2">📄</div>
                            <h3 className="font-bold text-xl mb-1">Get your full trip guide PDF</h3>
                            <p className="text-text-muted text-sm">Day-by-day itinerary, restaurant picks, hotel tips, and packing list — one shareable file.</p>
                        </div>
                        <div className="flex flex-col gap-3 text-center flex-shrink-0">
                            <button
                                onClick={() => router.push(`/checkout?city=${encodeURIComponent(winner.city)}`)}
                                className="btn-primary px-8 py-3 rounded-2xl font-semibold whitespace-nowrap"
                            >
                                🔒 Unlock PDF — $4.99
                            </button>
                            <span className="text-text-muted text-xs">No subscription · Instant download</span>
                        </div>
                    </div>
                </div>

                {/* RUNNER-UP */}
                <div className="glass rounded-3xl border border-white/10 p-6">
                    <div className="text-xs text-text-muted uppercase tracking-widest mb-4">Runner-up</div>
                    <div className="flex items-center justify-between mb-4">
                        <div className="flex items-center gap-3">
                            <span className="text-2xl">{runner_up.flag}</span>
                            <div>
                                <div className="font-bold">{runner_up.city}, {runner_up.country}</div>
                                <div className="text-text-muted text-sm">{runner_up.tagline}</div>
                            </div>
                        </div>
                        <div className="text-center">
                            <div className="text-xl font-black text-text-muted">{runner_up.score}</div>
                            <div className="text-xs text-text-muted">Score</div>
                        </div>
                    </div>
                    <div className="space-y-2">
                        {runner_up.games.slice(0, 1).map((g, i) => (
                            <div key={i} className="text-sm text-text-muted glass rounded-xl px-4 py-2">
                                {g.matchup} · {g.date} {g.time}
                            </div>
                        ))}
                    </div>
                    <div className="mt-4 text-text-muted text-sm">Flights from {runner_up.flight_estimate}</div>
                </div>

            </div>
        </div>
    );
}
