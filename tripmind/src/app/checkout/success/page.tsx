"use client";
import { useSearchParams, useRouter } from "next/navigation";
import { Suspense } from "react";

function SuccessContent() {
    const params = useSearchParams();
    const router = useRouter();
    const city = params.get("city") || "your destination";

    return (
        <div className="min-h-screen flex flex-col items-center justify-center px-6 text-center relative z-10">
            <div className="slide-up max-w-lg">
                <div className="text-7xl mb-6">🎉</div>
                <h1 className="font-display text-4xl font-black mb-4">
                    Your <span className="gradient-text">{city}</span> guide is ready!
                </h1>
                <p className="text-text-muted mb-8">
                    Check your email — your PDF guide is on its way. Can't find it? Check your spam folder.
                </p>
                <div className="glass rounded-3xl border border-gold/20 p-8 mb-8">
                    <div className="text-4xl mb-3">📬</div>
                    <p className="text-sm text-text-muted">
                        Your full day-by-day itinerary, restaurant picks, hotel tips, and packing checklist
                        have been sent to your inbox.
                    </p>
                </div>
                <button
                    onClick={() => router.push("/")}
                    className="btn-primary px-10 py-4 rounded-2xl font-bold text-lg"
                >
                    Plan Another Trip →
                </button>
            </div>
        </div>
    );
}

export default function CheckoutSuccessPage() {
    return (
        <Suspense>
            <SuccessContent />
        </Suspense>
    );
}
