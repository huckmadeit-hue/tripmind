import { NextRequest, NextResponse } from "next/server";
import Stripe from "stripe";
import { Resend } from "resend";
import { generateTripPDF } from "@/lib/generatePDF";

const stripe = new Stripe(process.env.STRIPE_SECRET_KEY!, {
    apiVersion: "2026-02-25.clover",
});

const resend = new Resend(process.env.RESEND_API_KEY!);

// This must be the raw body — disable Next.js body parsing
export const config = { api: { bodyParser: false } };

export async function POST(req: NextRequest) {
    const body = await req.text();
    const sig = req.headers.get("stripe-signature")!;
    const webhookSecret = process.env.STRIPE_WEBHOOK_SECRET!;

    let event: Stripe.Event;
    try {
        event = stripe.webhooks.constructEvent(body, sig, webhookSecret);
    } catch (err: unknown) {
        const msg = err instanceof Error ? err.message : "Webhook signature failed";
        console.error("[Webhook] Signature verification failed:", msg);
        return NextResponse.json({ error: msg }, { status: 400 });
    }

    if (event.type === "checkout.session.completed") {
        const session = event.data.object as Stripe.Checkout.Session;
        const city = session.metadata?.city || "San Juan";
        const email = session.customer_email || session.customer_details?.email;

        if (!email) {
            console.error("[Webhook] No customer email on session:", session.id);
            return NextResponse.json({ error: "No email" }, { status: 400 });
        }

        console.log(`[Webhook] Payment confirmed — generating PDF for ${city} → ${email}`);

        try {
            // Generate the PDF
            const pdfBytes = generateTripPDF(city);
            const pdfBase64 = Buffer.from(pdfBytes).toString("base64");

            // Send email with PDF attachment via Resend
            const { error } = await resend.emails.send({
                from: "TripMind <onboarding@resend.dev>",  // TODO: Switch to guides@tripmind.ai after domain verification at resend.com/domains
                to: process.env.NODE_ENV === "production" ? email : (process.env.RESEND_TEST_EMAIL || "huckmadeit@gmail.com"),
                subject: `Your ${city} WBC Trip Guide is Ready! ✈️`,
                html: `
          <div style="font-family: sans-serif; background: #0f0f23; color: white; padding: 40px; border-radius: 12px; max-width: 600px; margin: 0 auto;">
            <div style="color: #D4AF37; font-size: 20px; font-weight: bold; margin-bottom: 8px;">✈️ TripMind</div>
            <h1 style="font-size: 28px; margin-bottom: 8px;">Your <span style="color: #D4AF37">${city}</span> guide is ready!</h1>
            <p style="color: #a0a0c0; margin-bottom: 24px;">Your AI-powered trip guide is attached to this email as a PDF. Open it on your phone or print it before you fly.</p>
            <div style="background: rgba(212,175,55,0.1); border: 1px solid rgba(212,175,55,0.3); border-radius: 8px; padding: 20px; margin-bottom: 24px;">
              <p style="color: #D4AF37; font-weight: bold; margin: 0 0 8px;">What's inside:</p>
              <ul style="color: #c0c0d8; margin: 0; padding-left: 20px; line-height: 1.8;">
                <li>Day-by-day itinerary with exact timing</li>
                <li>Real restaurant &amp; bar recommendations</li>
                <li>Hotel neighborhood guide</li>
                <li>Game-day arrival tips</li>
                <li>Can't-miss local experiences</li>
              </ul>
            </div>
            <p style="color: #707090; font-size: 13px;">Have a great trip! — The TripMind Team</p>
          </div>
        `,
                attachments: [
                    {
                        filename: `TripMind-${city.replace(/\s+/g, "-")}-Guide.pdf`,
                        content: pdfBase64,
                    },
                ],
            });

            if (error) {
                console.error("[Webhook] Resend error:", error);
                return NextResponse.json({ error: "Email failed" }, { status: 500 });
            }

            console.log(`[Webhook] ✅ Guide sent to ${email} for ${city}`);
        } catch (err) {
            console.error("[Webhook] PDF/email error:", err);
            return NextResponse.json({ error: "Processing failed" }, { status: 500 });
        }
    }

    return NextResponse.json({ received: true });
}
