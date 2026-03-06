"use client";
import { useRouter, useSearchParams } from "next/navigation";
import { useState, Suspense } from "react";

const FEATURES = [
    "✅ Day-by-day itinerary with exact timing",
    "✅ Real restaurant & bar recommendations",
    "✅ Hotel neighborhood guide",
    "✅ Packing checklist for the trip",
    "✅ Game-day arrival tips",
    "✅ Budget breakdown by category",
    "✅ Shareable link for your group",
];

function CheckoutContent() {
    const router = useRouter();
    const searchParams = useSearchParams();
    const city = searchParams.get("city") || "Your Destination";
    const [loading, setLoading] = useState(false);
    const [email, setEmail] = useState("");

    const handleCheckout = async () => {
        if (!email) return;
        setLoading(true);
        try {
            const res = await fetch("/api/checkout", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ city, email }),
            });
            const data = await res.json();
            if (data.url) {
                window.location.href = data.url; // Redirect to Stripe hosted checkout
            } else {
                throw new Error(data.error || "Checkout failed");
            }
        } catch (err) {
            console.error("Checkout error:", err);
            setLoading(false);
        }
    };

    return (
        <div className="min-h-screen flex flex-col items-center justify-center px-6 py-16 relative z-10">
            <a href="/results" className="absolute top-6 left-6 text-text-muted hover:text-white text-sm transition-colors">
                ← Back to results
            </a>

            <div className="w-full max-w-lg slide-up">
                {/* Header */}
                <div className="text-center mb-10">
                    <div className="text-5xl mb-4">📄</div>
                    <h1 className="font-display text-4xl font-black mb-3">
                        Get your full <span className="gradient-text">{city}</span> guide
                    </h1>
                    <p className="text-text-muted">
                        One-time payment. Instant PDF download. Share with your whole group.
                    </p>
                </div>

                {/* Price card */}
                <div className="glass rounded-3xl border border-gold/30 p-8 mb-6">
                    <div className="flex items-center justify-between mb-6">
                        <div>
                            <div className="font-black text-3xl text-gold">$4.99</div>
                            <div className="text-text-muted text-sm">One-time · No subscription</div>
                        </div>
                        <div className="glass border border-white/10 rounded-2xl px-4 py-2 text-center">
                            <div className="text-xs text-text-muted mb-1">Instant</div>
                            <div className="font-bold">PDF Download</div>
                        </div>
                    </div>

                    <div className="space-y-2 mb-8">
                        {FEATURES.map((f) => (
                            <div key={f} className="text-sm text-text-muted">{f}</div>
                        ))}
                    </div>

                    <div className="mb-4">
                        <label className="block text-sm font-semibold mb-2">Your email</label>
                        <input
                            type="email"
                            value={email}
                            onChange={(e) => setEmail(e.target.value)}
                            placeholder="you@example.com"
                            className="w-full glass rounded-2xl px-5 py-4 outline-none border border-white/10 focus:border-gold/50 transition-colors bg-transparent placeholder-text-muted/40 text-sm"
                        />
                    </div>

                    <button
                        onClick={handleCheckout}
                        disabled={!email || loading}
                        className={`w-full py-4 rounded-2xl font-bold text-lg transition-all ${email && !loading ? "btn-primary" : "glass opacity-40 cursor-not-allowed text-text-muted"
                            }`}
                    >
                        {loading ? (
                            <span className="flex items-center justify-center gap-2">
                                <span className="thinking-dot w-2 h-2 rounded-full bg-navy inline-block" />
                                <span className="thinking-dot w-2 h-2 rounded-full bg-navy inline-block" />
                                <span className="thinking-dot w-2 h-2 rounded-full bg-navy inline-block" />
                            </span>
                        ) : (
                            "Pay $4.99 & Download PDF →"
                        )}
                    </button>

                    <p className="text-text-muted text-xs text-center mt-4 opacity-60">
                        Powered by Stripe · 256-bit SSL · Instant delivery
                    </p>
                </div>

                {/* Guarantee */}
                <div className="glass rounded-2xl border border-white/10 p-5 text-center text-sm text-text-muted">
                    🛡️ <strong className="text-white">30-day guarantee.</strong> Not happy? We&apos;ll refund you — no questions asked.
                </div>
            </div>
        </div>
    );
}

export default function CheckoutPage() {
    return (
        <Suspense>
            <CheckoutContent />
        </Suspense>
    );
}
