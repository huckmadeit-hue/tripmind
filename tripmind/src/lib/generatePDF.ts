import jsPDF from "jspdf";

// Destination data for PDF generation (mirrors backend seed data)
const DEST_DATA: Record<string, {
    city: string; country: string; tagline: string;
    games: { matchup: string; date: string; time: string }[];
    highlights: string[];
    itinerary: { day: string; items: string[] }[];
    flight: string; hotel: string; tickets: string;
}> = {
    "San Juan": {
        city: "San Juan", country: "Puerto Rico",
        tagline: "The loudest crowd in all of pool play",
        games: [
            { matchup: "Panama vs. Puerto Rico", date: "Sat, Mar 7", time: "7:00 PM" },
            { matchup: "Colombia vs. Cuba", date: "Sun, Mar 8", time: "12:00 PM" },
        ],
        highlights: ["Old San Juan", "El Morro fort", "Condado Beach", "La Factoria bar", "El Jibarito restaurant"],
        itinerary: [
            { day: "FRIDAY", items: ["Evening flight → SJU", "Check in — Old San Juan or Condado", "Late drinks on Calle San Sebastián"] },
            { day: "SATURDAY", items: ["Morning: Walk Old San Juan, El Morro fort", "Lunch: Mofongo at El Jibarito (Calle Sol 276)", "7 PM: Panama vs. Puerto Rico — PRIORITY GAME", "Post-game: Bar crawl, La Factoria"] },
            { day: "SUNDAY", items: ["Morning: Condado Beach or Isla Verde", "12 PM: Colombia vs. Cuba", "Evening: Flight home"] },
        ],
        flight: "$128–$180 RT", hotel: "$150–$300/night", tickets: "$50–$187",
    },
    "Houston": {
        city: "Houston", country: "Texas, USA",
        tagline: "Watch Team USA on prime time Saturday",
        games: [
            { matchup: "Great Britain vs. USA", date: "Sat, Mar 7", time: "7:00 PM" },
            { matchup: "Brazil vs. Mexico", date: "Sun, Mar 8", time: "7:00 PM" },
        ],
        highlights: ["Minute Maid Park", "World-class BBQ", "Montrose bars", "Space Center Houston"],
        itinerary: [
            { day: "FRIDAY", items: ["Evening flight → IAH", "Dinner: Killen's BBQ or Truth BBQ"] },
            { day: "SATURDAY", items: ["Afternoon: Space Center Houston", "7 PM: USA vs. Great Britain — Minute Maid Park", "Late: Montrose bar district"] },
            { day: "SUNDAY", items: ["Brunch: Common Bond Bistro, The Heights", "7 PM: Brazil vs. Mexico", "Evening: Flight home"] },
        ],
        flight: "$88–$150 RT", hotel: "$120–$250/night", tickets: "$30–$150",
    },
    "Miami": {
        city: "Miami", country: "Florida, USA",
        tagline: "Pool play + WBC Finals March 13-17",
        games: [
            { matchup: "Israel vs. Venezuela", date: "Sat, Mar 7", time: "7:00 PM" },
            { matchup: "Netherlands vs. Dominican Republic", date: "Sun, Mar 8", time: "12:00 PM" },
        ],
        highlights: ["South Beach", "Wynwood Walls", "Little Havana", "LoanDepot Park"],
        itinerary: [
            { day: "FRIDAY", items: ["Evening flight → MIA", "Check in South Beach — hit Ocean Drive"] },
            { day: "SATURDAY", items: ["Morning: South Beach walk, Joe's Stone Crab", "7 PM: Israel vs. Venezuela at LoanDepot Park", "Late: Wynwood, Ball & Chain in Little Havana"] },
            { day: "SUNDAY", items: ["Brunch: Yardbird Southern Table", "12 PM: Netherlands vs. Dominican Republic", "Evening: Flight home"] },
        ],
        flight: "$100–$200 RT", hotel: "$180–$400/night", tickets: "$30–$200",
    },
    "Tokyo": {
        city: "Tokyo", country: "Japan",
        tagline: "The most passionate baseball nation on earth",
        games: [
            { matchup: "Japan vs. Czech Republic", date: "Sat, Mar 7", time: "6:00 PM JST" },
            { matchup: "South Korea vs. Australia", date: "Sun, Mar 8", time: "12:00 PM JST" },
        ],
        highlights: ["Tokyo Dome", "Shibuya crossing", "Shinjuku izakayas", "Tsukiji market"],
        itinerary: [
            { day: "THURSDAY", items: ["Long-haul flight → NRT (14+ hrs)", "Arrive — check in Shinjuku or Shibuya"] },
            { day: "FRIDAY", items: ["Tsukiji outer market breakfast", "Shibuya crossing + shopping", "Shinjuku izakaya dinner"] },
            { day: "SATURDAY", items: ["Tokyo Dome: Japan vs. Czech Republic 6 PM", "Post-game: Akihabara or Golden Gai"] },
            { day: "SUNDAY", items: ["South Korea vs. Australia at Tokyo Dome", "Afternoon: Harajuku or Asakusa", "Flight home (overnight)"] },
        ],
        flight: "$900–$1,800 RT", hotel: "$100–$250/night", tickets: "$40–$200",
    },
    "Mexico City": {
        city: "Mexico City", country: "Mexico",
        tagline: "Electric Latin atmosphere at Alfredo Harp Helu Stadium",
        games: [
            { matchup: "Mexico vs. Canada", date: "Sat, Mar 7", time: "8:00 PM CST" },
            { matchup: "Dominican Republic vs. USA", date: "Sun, Mar 8", time: "5:00 PM CST" },
        ],
        highlights: ["Estadio Alfredo Harp Helu", "Polanco dining", "Chapultepec Park", "Condesa nightlife"],
        itinerary: [
            { day: "FRIDAY", items: ["Flight → MEX", "Check in Polanco or Condesa", "Street tacos al pastor"] },
            { day: "SATURDAY", items: ["Chapultepec Park morning", "Lunch: Pujol (reserve ahead) or Mercado de Medellín", "8 PM: Mexico vs. Canada — bring earplugs!"] },
            { day: "SUNDAY", items: ["Coyoacán neighborhood + Frida Kahlo Museum", "5 PM: Dominican Republic vs. USA", "Flight home"] },
        ],
        flight: "$200–$450 RT", hotel: "$90–$200/night", tickets: "$30–$120",
    },
    "Santo Domingo": {
        city: "Santo Domingo", country: "Dominican Republic",
        tagline: "Caribbean heat — DR is built different at the WBC",
        games: [
            { matchup: "Dominican Republic vs. Nicaragua", date: "Sat, Mar 7", time: "7:00 PM AST" },
            { matchup: "Venezuela vs. Italy", date: "Sun, Mar 8", time: "2:00 PM AST" },
        ],
        highlights: ["Estadio Quisqueya", "Zona Colonial", "Malecón seafront", "El Conde street food"],
        itinerary: [
            { day: "FRIDAY", items: ["Flight → SDQ", "Check in near Zona Colonial", "Malecón seafront walk"] },
            { day: "SATURDAY", items: ["Morning: Zona Colonial UNESCO sites", "Lunch: El Conuco — local Dominican cuisine", "7 PM: DR vs. Nicaragua — Estadio Quisqueya"] },
            { day: "SUNDAY", items: ["Beach morning (Boca Chica nearby)", "2 PM: Venezuela vs. Italy", "Evening: Flight home"] },
        ],
        flight: "$180–$350 RT", hotel: "$80–$200/night", tickets: "$20–$80",
    },
};

export function generateTripPDF(city: string): Uint8Array {
    const dest = DEST_DATA[city] || DEST_DATA["San Juan"];
    const doc = new jsPDF({ unit: "mm", format: "a4" });
    const W = 210; // Page width mm
    const margin = 20;
    const contentW = W - margin * 2;
    let y = 0;

    // Helper functions
    const nl = (n = 6) => { y += n; };
    const checkPage = (needed = 20) => {
        if (y > 265 - needed) { doc.addPage(); y = 20; }
    };

    // ── COVER ──────────────────────────────────────────
    // Dark navy background
    doc.setFillColor(15, 15, 35);
    doc.rect(0, 0, W, 297, "F");

    // Gold accent bar
    doc.setFillColor(212, 175, 55);
    doc.rect(0, 0, W, 3, "F");

    // WBC Agent Planner wordmark
    y = 30;
    doc.setTextColor(212, 175, 55);
    doc.setFont("helvetica", "bold");
    doc.setFontSize(11);
    doc.text("⚾  WBC AGENT PLANNER", margin, y);

    // AI badge
    doc.setFillColor(212, 175, 55, 0.15);
    doc.roundedRect(margin, y + 5, 40, 7, 3, 3, "F");
    doc.setFont("helvetica", "normal");
    doc.setFontSize(8);
    doc.setTextColor(212, 175, 55);
    doc.text("✨ Powered by GPT-4o", margin + 3, y + 10);

    // Hero headline
    y = 80;
    doc.setTextColor(255, 255, 255);
    doc.setFont("helvetica", "bold");
    doc.setFontSize(32);
    doc.text(`${dest.city},`, margin, y);
    y += 14;
    doc.setTextColor(212, 175, 55);
    doc.text(dest.country, margin, y);

    // Tagline
    y += 14;
    doc.setTextColor(160, 160, 200);
    doc.setFont("helvetica", "normal");
    doc.setFontSize(12);
    doc.text(`"${dest.tagline}"`, margin, y);

    // Divider
    y += 20;
    doc.setDrawColor(212, 175, 55);
    doc.setLineWidth(0.5);
    doc.line(margin, y, W - margin, y);

    // Weekend games
    y += 12;
    doc.setTextColor(212, 175, 55);
    doc.setFont("helvetica", "bold");
    doc.setFontSize(9);
    doc.text("WEEKEND GAMES", margin, y);
    y += 7;
    dest.games.forEach((g, i) => {
        doc.setFillColor(255, 255, 255, i === 0 ? 0.12 : 0.06);
        doc.roundedRect(margin, y - 4, contentW, 10, 2, 2, "F");
        doc.setTextColor(255, 255, 255);
        doc.setFont("helvetica", "bold");
        doc.setFontSize(10);
        doc.text(g.matchup, margin + 4, y + 2);
        doc.setFont("helvetica", "normal");
        doc.setFontSize(9);
        doc.setTextColor(160, 160, 200);
        doc.text(`${g.date}  ·  ${g.time}`, W - margin - 4, y + 2, { align: "right" });
        if (i === 0) {
            doc.setTextColor(212, 175, 55);
            doc.setFontSize(7);
            doc.text("🔥 PRIORITY", margin + 4, y + 6);
        }
        y += 14;
    });

    // Budget estimates at bottom of cover
    y = 240;
    const budgetItems = [
        { label: "Flights (RT)", value: dest.flight },
        { label: "Hotel/night", value: dest.hotel },
        { label: "Tickets", value: dest.tickets },
    ];
    const colW = contentW / 3;
    budgetItems.forEach((b, i) => {
        const x = margin + i * colW;
        doc.setFillColor(255, 255, 255, 0.07);
        doc.roundedRect(x, y - 2, colW - 3, 20, 3, 3, "F");
        doc.setTextColor(212, 175, 55);
        doc.setFont("helvetica", "bold");
        doc.setFontSize(11);
        doc.text(b.value, x + (colW - 3) / 2, y + 8, { align: "center" });
        doc.setTextColor(160, 160, 200);
        doc.setFont("helvetica", "normal");
        doc.setFontSize(8);
        doc.text(b.label, x + (colW - 3) / 2, y + 14, { align: "center" });
    });

    // Footer
    doc.setTextColor(80, 80, 120);
    doc.setFontSize(8);
    doc.text(`Generated by WBC Agent Planner · March 2026`, W / 2, 285, { align: "center" });

    // ── PAGE 2: ITINERARY ──────────────────────────────
    doc.addPage();
    doc.setFillColor(15, 15, 35);
    doc.rect(0, 0, W, 297, "F");
    doc.setFillColor(212, 175, 55);
    doc.rect(0, 0, W, 3, "F");
    y = 25;

    doc.setTextColor(212, 175, 55);
    doc.setFont("helvetica", "bold");
    doc.setFontSize(9);
    doc.text("WBC AGENT PLANNER  ·  YOUR WEEKEND PLAN", margin, y);

    y += 12;
    doc.setTextColor(255, 255, 255);
    doc.setFontSize(22);
    doc.text("Day-by-Day Itinerary", margin, y);

    y += 10;
    doc.setDrawColor(212, 175, 55);
    doc.setLineWidth(0.5);
    doc.line(margin, y, W - margin, y);
    y += 10;

    dest.itinerary.forEach((dayBlock) => {
        checkPage(30);
        // Day header
        doc.setFillColor(212, 175, 55, 0.15);
        doc.roundedRect(margin, y - 4, contentW, 11, 2, 2, "F");
        doc.setTextColor(212, 175, 55);
        doc.setFont("helvetica", "bold");
        doc.setFontSize(9);
        doc.text(dayBlock.day, margin + 4, y + 3);
        y += 14;

        dayBlock.items.forEach((item) => {
            checkPage(10);
            doc.setFillColor(255, 255, 255, 0.04);
            doc.roundedRect(margin + 4, y - 3, contentW - 4, 9, 1, 1, "F");
            doc.setTextColor(200, 200, 220);
            doc.setFont("helvetica", "normal");
            doc.setFontSize(9);
            const lines = doc.splitTextToSize(item, contentW - 12);
            doc.text(lines, margin + 8, y + 2);
            y += lines.length * 5 + 4;
        });
        nl(6);
    });

    // ── PAGE 3: LOCAL TIPS ─────────────────────────────
    doc.addPage();
    doc.setFillColor(15, 15, 35);
    doc.rect(0, 0, W, 297, "F");
    doc.setFillColor(212, 175, 55);
    doc.rect(0, 0, W, 3, "F");
    y = 25;

    doc.setTextColor(212, 175, 55);
    doc.setFont("helvetica", "bold");
    doc.setFontSize(9);
    doc.text("WBC AGENT PLANNER  ·  LOCAL INTEL", margin, y);

    y += 12;
    doc.setTextColor(255, 255, 255);
    doc.setFontSize(22);
    doc.text("Can't-Miss Experiences", margin, y);

    y += 10;
    doc.setDrawColor(212, 175, 55);
    doc.line(margin, y, W - margin, y);
    y += 14;

    dest.highlights.forEach((h, i) => {
        doc.setFillColor(255, 255, 255, i % 2 === 0 ? 0.06 : 0.03);
        doc.roundedRect(margin, y - 4, contentW, 13, 2, 2, "F");
        doc.setTextColor(212, 175, 55);
        doc.setFont("helvetica", "bold");
        doc.setFontSize(10);
        doc.text(`${i + 1}.`, margin + 4, y + 4);
        doc.setTextColor(255, 255, 255);
        doc.setFont("helvetica", "normal");
        doc.text(h, margin + 12, y + 4);
        y += 17;
    });

    // Game-day tips
    y += 6;
    checkPage(60);
    doc.setFillColor(212, 175, 55, 0.12);
    doc.roundedRect(margin, y, contentW, 55, 3, 3, "F");
    doc.setDrawColor(212, 175, 55);
    doc.setLineWidth(0.3);
    doc.roundedRect(margin, y, contentW, 55, 3, 3, "S");
    y += 10;
    doc.setTextColor(212, 175, 55);
    doc.setFont("helvetica", "bold");
    doc.setFontSize(10);
    doc.text("⚾  GAME-DAY PRO TIPS", margin + 6, y);
    y += 8;
    const tips = [
        "Arrive 45 minutes early — lines at the gate are no joke",
        "Bring cash for street vendors outside the stadium",
        "Download the WBC app for real-time scores across all games",
        "Sit in the upper deck if you want a better view of the whole field",
        "Post-game: head immediately to the exit opposite the main entrance",
    ];
    tips.forEach((tip) => {
        doc.setTextColor(210, 210, 230);
        doc.setFont("helvetica", "normal");
        doc.setFontSize(9);
        doc.text(`→  ${tip}`, margin + 6, y);
        y += 7;
    });

    // Footer all pages
    const totalPages = doc.getNumberOfPages();
    for (let p = 1; p <= totalPages; p++) {
        doc.setPage(p);
        doc.setTextColor(60, 60, 100);
        doc.setFontSize(7);
        doc.text(`WBC Agent Planner  ·  Page ${p} of ${totalPages}`, W / 2, 292, { align: "center" });
    }

    return doc.output("arraybuffer") as unknown as Uint8Array;
}
