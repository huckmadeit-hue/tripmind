"use client";
import { useState } from "react";
import { useRouter } from "next/navigation";
import Link from "next/link";

const features = [
    { icon: "🎯", title: "Personalized in minutes", desc: "5 smart questions that nail exactly what you want" },
    { icon: "✈️", title: "Live flight & hotel pricing", desc: "Real-time prices from top travel APIs, no markup" },
    { icon: "🗺️", title: "Day-by-day itineraries", desc: "Hyper-local recommendations from our Concierge AI" },
    { icon: "📄", title: "Stunning PDF export", desc: "Share a beautiful trip guide with anyone in one click" },
];

const testimonials = [
    { name: "Sarah K.", trip: "Lisbon, Portugal", quote: "I had a full weekend planned — flights, hotels, restaurants — in under 4 minutes. Wild." },
    { name: "Marcus T.", trip: "San Juan, Puerto Rico", quote: "It sold me on San Juan over Miami and it was 100% the right call. The WBC atmosphere was insane." },
    { name: "Priya M.", trip: "Tokyo, Japan", quote: "The itinerary PDF was so good I printed it and brought it with me. Old school." },
];

export default function Home() {
    const router = useRouter();
    const [hovered, setHovered] = useState<number | null>(null);

    return (
        <div className="relative z-10">
            {/* NAV */}
            <nav className="fixed top-0 left-0 right-0 z-50 flex items-center justify-between px-8 py-5 glass border-b border-white/5">
                <div className="flex items-center gap-2">
                    <span className="text-2xl">⚾</span>
                    <span className="font-display font-bold text-xl text-gold">WBC Agent Planner</span>
                </div>
                <div className="hidden md:flex items-center gap-8 text-sm text-text-muted">
                    <a href="#how-it-works" className="hover:text-white transition-colors">How it works</a>
                    <a href="#features" className="hover:text-white transition-colors">Features</a>
                </div>
                <button
                    onClick={() => router.push("/plan")}
                    className="btn-primary px-5 py-2.5 rounded-full text-sm font-semibold"
                >
                    Plan My Trip →
                </button>
            </nav>

            {/* HERO */}
            <section className="min-h-screen flex flex-col items-center justify-center text-center px-6 pt-24 pb-16">
                <div className="slide-up">
                    <div className="inline-flex items-center gap-2 glass border border-white/10 rounded-full px-5 py-2 mb-8 text-sm text-text-muted">
                        <span className="w-2 h-2 rounded-full bg-green-400 animate-pulse"></span>
                        AI agents live & planning trips now
                    </div>

                    <h1 className="font-display text-5xl md:text-7xl font-black leading-tight mb-6 max-w-4xl mx-auto">
                        Your perfect trip,<br />
                        <span className="gradient-text">planned by AI</span><br />
                        in 4 minutes.
                    </h1>

                    <p className="text-text-muted text-lg md:text-xl max-w-2xl mx-auto mb-10 leading-relaxed">
                        Answer 5 questions. Our AI swarm researches destinations, compares live flight prices,
                        builds a day-by-day itinerary, and generates a stunning PDF — all before you finish your coffee.
                    </p>

                    <div className="flex flex-col sm:flex-row gap-4 justify-center">
                        <button
                            onClick={() => router.push("/plan")}
                            className="btn-primary px-10 py-4 rounded-2xl text-lg font-bold"
                        >
                            Plan My Trip Free →
                        </button>
                        <a href="#how-it-works" className="btn-secondary px-10 py-4 rounded-2xl text-lg">
                            See how it works
                        </a>
                    </div>

                    <p className="text-text-muted text-sm mt-5 opacity-60">
                        No credit card required · First trip free
                    </p>
                </div>

                {/* Floating stat badges */}
                <div className="flex flex-wrap justify-center gap-4 mt-16 stagger fade-in">
                    {[
                        { v: "12,400+", l: "trips planned" },
                        { v: "4 min", l: "avg. planning time" },
                        { v: "94%", l: "user satisfaction" },
                        { v: "180+", l: "countries covered" },
                    ].map((s) => (
                        <div key={s.l} className="glass rounded-2xl px-6 py-4 text-center slide-up">
                            <div className="text-2xl font-black text-gold">{s.v}</div>
                            <div className="text-xs text-text-muted mt-1">{s.l}</div>
                        </div>
                    ))}
                </div>
            </section>

            {/* HOW IT WORKS */}
            <section id="how-it-works" className="py-24 px-6">
                <div className="max-w-5xl mx-auto">
                    <div className="text-center mb-16">
                        <span className="text-gold text-sm font-bold uppercase tracking-widest">The process</span>
                        <h2 className="font-display text-4xl font-bold mt-3">Five questions. One perfect trip.</h2>
                    </div>

                    <div className="grid grid-cols-1 md:grid-cols-5 gap-4 items-center">
                        {[
                            { n: "1", q: "Travel style?", icon: "🧳" },
                            { n: "2", q: "Crowd energy?", icon: "🔥" },
                            { n: "3", q: "Off-field vibes?", icon: "🌴" },
                            { n: "4", q: "Trip length?", icon: "📅" },
                            { n: "5", q: "Your airport?", icon: "✈️" },
                        ].map((step, i) => (
                            <div key={i} className="flex md:flex-col items-center gap-4 md:gap-2 text-center">
                                <div className="w-14 h-14 rounded-2xl glass border border-gold/20 flex items-center justify-center text-2xl flex-shrink-0">
                                    {step.icon}
                                </div>
                                <div>
                                    <div className="text-xs text-text-muted">Step {step.n}</div>
                                    <div className="font-semibold text-sm">{step.q}</div>
                                </div>
                                {i < 4 && (
                                    <div className="hidden md:block text-gold text-2xl absolute translate-x-[calc(100%+1rem)]">
                                    </div>
                                )}
                            </div>
                        ))}
                    </div>

                    <div className="text-center mt-8">
                        <div className="text-3xl mb-3">↓</div>
                        <div className="glass rounded-3xl p-8 max-w-lg mx-auto border border-gold/20">
                            <div className="text-4xl mb-3">🤖✨</div>
                            <div className="font-bold text-lg text-gold mb-2">5 AI Agents get to work</div>
                            <p className="text-text-muted text-sm">Researching, pricing, building your itinerary, and generating your PDF — all in real time.</p>
                        </div>
                    </div>
                </div>
            </section>

            {/* FEATURES */}
            <section id="features" className="py-24 px-6">
                <div className="max-w-5xl mx-auto">
                    <div className="text-center mb-16">
                        <span className="text-gold text-sm font-bold uppercase tracking-widest">Why Use Us</span>
                        <h2 className="font-display text-4xl font-bold mt-3">Everything you need, nothing you don&apos;t</h2>
                    </div>
                    <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                        {features.map((f, i) => (
                            <div
                                key={i}
                                className="glass rounded-3xl p-8 border border-white/10 hover:border-gold/30 transition-all duration-300 hover:-translate-y-1"
                            >
                                <div className="text-4xl mb-4">{f.icon}</div>
                                <h3 className="font-bold text-xl mb-2">{f.title}</h3>
                                <p className="text-text-muted">{f.desc}</p>
                            </div>
                        ))}
                    </div>
                </div>
            </section>

            {/* TESTIMONIALS */}
            <section className="py-24 px-6">
                <div className="max-w-5xl mx-auto">
                    <div className="text-center mb-16">
                        <span className="text-gold text-sm font-bold uppercase tracking-widest">Real trips</span>
                        <h2 className="font-display text-4xl font-bold mt-3">Travelers are obsessed</h2>
                    </div>
                    <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
                        {testimonials.map((t, i) => (
                            <div key={i} className="glass rounded-3xl p-7 border border-white/10">
                                <div className="text-gold text-3xl mb-4">&ldquo;</div>
                                <p className="text-sm text-text-muted leading-relaxed mb-6">{t.quote}</p>
                                <div>
                                    <div className="font-bold">{t.name}</div>
                                    <div className="text-xs text-text-muted">Traveled to {t.trip}</div>
                                </div>
                            </div>
                        ))}
                    </div>
                </div>
            </section>

            {/* CTA */}
            <section className="py-24 px-6">
                <div className="max-w-2xl mx-auto text-center glass rounded-3xl p-16 border border-gold/20">
                    <div className="text-5xl mb-6">🌍</div>
                    <h2 className="font-display text-4xl font-bold mb-4">
                        Your next adventure<br />starts in 4 minutes.
                    </h2>
                    <p className="text-text-muted mb-8">No account required. Just answer 5 questions and let the AI do the rest.</p>
                    <button
                        onClick={() => router.push("/plan")}
                        className="btn-primary px-12 py-5 rounded-2xl text-xl font-bold"
                    >
                        Start Planning Free →
                    </button>
                </div>
            </section>

            {/* FOOTER */}
            <footer className="border-t border-white/5 py-8 px-6 text-center text-text-muted text-sm">
                <div className="flex items-center justify-center gap-2 mb-3">
                    <span className="text-xl">⚾</span>
                    <span className="font-display font-bold text-gold">WBC Agent Planner</span>
                </div>
                <p className="opacity-50">© 2026 WBC Agent Planner. AI-powered travel planning.</p>
            </footer>
        </div>
    );
}
