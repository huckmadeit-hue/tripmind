import { NextRequest, NextResponse } from "next/server";
import Stripe from "stripe";

const stripe = new Stripe(process.env.STRIPE_SECRET_KEY!, {
    apiVersion: "2026-02-25.clover",
});

export async function POST(req: NextRequest) {
    try {
        const { city, email } = await req.json();

        const session = await stripe.checkout.sessions.create({
            payment_method_types: ["card"],
            customer_email: email || undefined,
            line_items: [
                {
                    price_data: {
                        currency: "usd",
                        product_data: {
                            name: `WBC Agent Planner Guide — ${city}`,
                            description: "Day-by-day itinerary, restaurant picks, hotel tips, packing list, and game-day guide.",
                            images: ["https://upload.wikimedia.org/wikipedia/commons/thumb/0/0b/TripAdvisor_Logo.svg/1024px-TripAdvisor_Logo.svg.png"],
                        },
                        unit_amount: 499, // $4.99 in cents
                    },
                    quantity: 1,
                },
            ],
            mode: "payment",
            success_url: `${process.env.NEXT_PUBLIC_BASE_URL || "http://localhost:3000"}/checkout/success?city=${encodeURIComponent(city)}&session_id={CHECKOUT_SESSION_ID}`,
            cancel_url: `${process.env.NEXT_PUBLIC_BASE_URL || "http://localhost:3000"}/checkout?city=${encodeURIComponent(city)}`,
            metadata: { city },
        });

        return NextResponse.json({ url: session.url });
    } catch (err: unknown) {
        const msg = err instanceof Error ? err.message : "Unknown error";
        return NextResponse.json({ error: msg }, { status: 500 });
    }
}
