import { NextRequest, NextResponse } from "next/server";

export async function POST(req: NextRequest) {
    try {
        const answers = await req.json();

        // Forward to FastAPI backend
        const res = await fetch("http://localhost:8000/plan", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(answers),
            signal: AbortSignal.timeout(30000),
        });

        if (!res.ok) throw new Error("Backend error");
        const data = await res.json();
        return NextResponse.json(data);
    } catch {
        // Return a structured error so the frontend can use mock data
        return NextResponse.json({ error: "backend_unavailable" }, { status: 503 });
    }
}
