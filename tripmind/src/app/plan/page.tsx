"use client";
import { useState } from "react";
import { useRouter } from "next/navigation";

const QUESTIONS = [
    {
        id: "travel_style",
        step: 1,
        label: "Travel Style",
        question: "First things first — how far are you willing to go?",
        emoji: "🧳",
        options: [
            { id: "domestic", emoji: "🇺🇸", label: "Keep it domestic", desc: "Easy flights, minimal hassle, back by Sunday" },
            { id: "destination", emoji: "🌴", label: "Destination trip vibes", desc: "An experience worth talking about (no passport needed options exist!)" },
            { id: "adventure", emoji: "🌏", label: "Go big or go home", desc: "Tokyo? Sure. Passport is ready." },
        ],
    },
    {
        id: "baseball_vibe",
        step: 2,
        label: "Event Vibe",
        question: "What kind of atmosphere are you chasing?",
        emoji: "⚾",
        options: [
            { id: "team_usa", emoji: "🦅", label: "Root for the USA", desc: "Home team energy, American bars, familiar crowd" },
            { id: "passion", emoji: "🔥", label: "Wildest crowd possible", desc: "Pure chaos and passion — I want to feel it" },
            { id: "elite", emoji: "🏆", label: "Elite, high-stakes baseball", desc: "Best teams in the world, pure sport" },
        ],
        multi: true,
    },
    {
        id: "offfield",
        step: 3,
        label: "Off-field Scene",
        question: "When the game ends, where are you?",
        emoji: "🌆",
        options: [
            { id: "beach", emoji: "🏖️", label: "Beach & tropical drinks", desc: "Rum, sand, and reggaeton until 2am" },
            { id: "city", emoji: "🌃", label: "Big city nightlife", desc: "South Beach, rooftop bars, world-class restaurants" },
            { id: "any", emoji: "🎲", label: "I just care about baseball", desc: "Keep it simple — the game is the event" },
        ],
    },
    {
        id: "trip_length",
        step: 4,
        label: "Trip Length",
        question: "How long can you escape?",
        emoji: "📅",
        options: [
            { id: "weekend", emoji: "🏃", label: "Just the weekend", desc: "Fly out Friday or Saturday, back Sunday night" },
            { id: "stretch", emoji: "🧘", label: "Happy to stretch into the week", desc: "Could do Monday if the vibes are right" },
            { id: "all_in", emoji: "🎯", label: "Go all-in — stay for the finals", desc: "Miami hosts the championship March 13-17" },
        ],
    },
    {
        id: "airport",
        step: 5,
        label: "Home Airport",
        question: "Where are you flying from?",
        emoji: "✈️",
        isText: true,
        placeholder: "e.g. RDU, JFK, LAX, ORD...",
    },
];

export default function PlanPage() {
    const router = useRouter();
    const [current, setCurrent] = useState(0);
    const [answers, setAnswers] = useState<Record<string, string | string[]>>({});
    const [selected, setSelected] = useState<string[]>([]);
    const [textInput, setTextInput] = useState("");
    const [isThinking, setIsThinking] = useState(false);

    const q = QUESTIONS[current];
    const progress = ((current) / QUESTIONS.length) * 100;

    const handleSelect = (optionId: string) => {
        if (q.multi) {
            setSelected((prev) =>
                prev.includes(optionId) ? prev.filter((x) => x !== optionId) : [...prev, optionId]
            );
        } else {
            setSelected([optionId]);
        }
    };

    const handleNext = async () => {
        const value = q.isText ? textInput : q.multi ? selected : selected[0];
        const newAnswers = { ...answers, [q.id]: value };
        setAnswers(newAnswers);

        if (current < QUESTIONS.length - 1) {
            setSelected([]);
            setTextInput("");
            setCurrent((prev) => prev + 1);
        } else {
            // Last question — run the AI
            setIsThinking(true);
            try {
                const res = await fetch("/api/plan", {
                    method: "POST",
                    headers: { "Content-Type": "application/json" },
                    body: JSON.stringify(newAnswers),
                });
                const data = await res.json();
                sessionStorage.setItem("tripResult", JSON.stringify(data));
                router.push("/results");
            } catch {
                // On API error, push with mock data for demo
                sessionStorage.setItem("tripResult", JSON.stringify({ mock: true, answers: newAnswers }));
                router.push("/results");
            }
        }
    };

    const canProceed = q.isText ? textInput.trim().length >= 2 : selected.length > 0;

    if (isThinking) {
        return (
            <div className="min-h-screen flex flex-col items-center justify-center px-6">
                <div className="text-center slide-up">
                    <div className="flex items-center justify-center gap-3 mb-10">
                        {["🕵️", "🧭", "✈️", "🎫", "🎨"].map((e, i) => (
                            <div
                                key={i}
                                className="w-14 h-14 glass rounded-2xl flex items-center justify-center text-2xl thinking-dot"
                                style={{ animationDelay: `${i * 0.15}s` }}
                            >
                                {e}
                            </div>
                        ))}
                    </div>
                    <h2 className="font-display text-3xl font-bold mb-4">
                        Your AI team is <span className="text-gold">hard at work</span>
                    </h2>
                    <p className="text-text-muted mb-8">5 specialist agents researching the best trip for you...</p>
                    <div className="space-y-2 text-sm text-left max-w-xs mx-auto">
                        {[
                            "🕵️ Interrogator — profiling your preferences",
                            "🧭 Matchmaker — scoring 180+ destinations",
                            "✈️ Logistics — pulling live flight prices",
                            "🎫 Concierge — finding hyper-local events",
                            "🎨 Presenter — building your itinerary...",
                        ].map((line, i) => (
                            <div
                                key={i}
                                className="flex items-center gap-2 glass rounded-xl px-4 py-2.5"
                                style={{ animationDelay: `${i * 0.3}s` }}
                            >
                                <span>{line}</span>
                            </div>
                        ))}
                    </div>
                </div>
            </div>
        );
    }

    return (
        <div className="min-h-screen flex flex-col items-center justify-center px-6 py-16 relative z-10">
            {/* BACK TO HOME */}
            <a href="/" className="absolute top-6 left-6 text-text-muted hover:text-white text-sm transition-colors flex items-center gap-1">
                ← WBC Agent Planner
            </a>

            {/* PROGRESS */}
            <div className="w-full max-w-xl mb-10">
                <div className="flex justify-between text-xs text-text-muted mb-3">
                    <span className="font-medium text-white">{q.label}</span>
                    <span>Step {q.step} of {QUESTIONS.length}</span>
                </div>
                <div className="w-full h-1.5 bg-white/10 rounded-full overflow-hidden">
                    <div
                        className="h-full progress-bar rounded-full"
                        style={{ width: `${progress}%` }}
                    />
                </div>
            </div>

            {/* QUESTION CARD */}
            <div className="w-full max-w-xl slide-up" key={current}>
                <div className="text-center mb-10">
                    <div className="text-5xl mb-4">{q.emoji}</div>
                    <h2 className="font-display text-3xl font-bold leading-tight">{q.question}</h2>
                    {q.multi && (
                        <p className="text-text-muted text-sm mt-2">Select all that apply</p>
                    )}
                </div>

                {q.isText ? (
                    <div className="mb-8">
                        <input
                            type="text"
                            value={textInput}
                            onChange={(e) => setTextInput(e.target.value)}
                            onKeyDown={(e) => e.key === "Enter" && canProceed && handleNext()}
                            placeholder={q.placeholder}
                            className="w-full glass rounded-2xl px-6 py-5 text-lg font-semibold outline-none border border-white/10 focus:border-gold/50 transition-colors bg-transparent placeholder-text-muted/40"
                            autoFocus
                        />
                        <p className="text-text-muted text-xs mt-2 text-center">
                            Enter your nearest airport code or city name
                        </p>
                    </div>
                ) : (
                    <div className="space-y-3 mb-8">
                        {q.options?.map((opt) => (
                            <button
                                key={opt.id}
                                onClick={() => handleSelect(opt.id)}
                                className={`option-card w-full rounded-2xl p-5 text-left flex items-center gap-5 ${selected.includes(opt.id) ? "selected" : ""}`}
                            >
                                <span className="text-3xl flex-shrink-0">{opt.emoji}</span>
                                <div>
                                    <div className="font-bold text-base">{opt.label}</div>
                                    <div className="text-text-muted text-sm mt-0.5">{opt.desc}</div>
                                </div>
                                {selected.includes(opt.id) && (
                                    <span className="ml-auto text-gold text-xl flex-shrink-0">✓</span>
                                )}
                            </button>
                        ))}
                    </div>
                )}

                <button
                    onClick={handleNext}
                    disabled={!canProceed}
                    className={`w-full py-4 rounded-2xl font-bold text-lg transition-all ${canProceed
                        ? "btn-primary"
                        : "glass opacity-40 cursor-not-allowed text-text-muted"
                        }`}
                >
                    {current === QUESTIONS.length - 1 ? "Plan My Trip →" : "Next →"}
                </button>
            </div>
        </div>
    );
}
