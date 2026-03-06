from fpdf import FPDF
import os

class TripPDF(FPDF):
    def header(self):
        pass

    def footer(self):
        if self.page_no() > 1:
            self.set_y(-15)
            self.set_font('Helvetica', 'I', 8)
            self.set_text_color(150, 150, 160)
            self.cell(0, 10, f'2026 World Baseball Classic · Pool A · Estadio Hiram Bithorn, San Juan, PR    Page {self.page_no()-1}', align='C')

pdf = TripPDF()
pdf.set_auto_page_break(auto=True, margin=18)
pdf.set_margins(22, 22, 22)

# ─────────────────────────────────────────
# COVER PAGE
# ─────────────────────────────────────────
pdf.add_page()

# Dark gradient background (approximated)
pdf.set_fill_color(15, 12, 41)
pdf.rect(0, 0, 210, 297, 'F')

# Accent band
pdf.set_fill_color(48, 43, 99)
pdf.rect(0, 90, 210, 117, 'F')

# Gold accent line
pdf.set_fill_color(245, 200, 66)
pdf.rect(0, 90, 210, 3, 'F')
pdf.rect(0, 204, 210, 3, 'F')

# Title
pdf.set_y(108)
pdf.set_font('Helvetica', 'B', 44)
pdf.set_text_color(255, 255, 255)
pdf.cell(0, 18, 'YOUR SAN JUAN', align='C', ln=True)

pdf.set_font('Helvetica', 'B', 44)
pdf.set_text_color(245, 200, 66)
pdf.cell(0, 18, 'WBC WEEKEND', align='C', ln=True)

pdf.ln(6)
pdf.set_font('Helvetica', '', 13)
pdf.set_text_color(200, 196, 230)
pdf.cell(0, 8, 'WORLD BASEBALL CLASSIC 2026  --  POOL A', align='C', ln=True)

pdf.ln(10)

# Pills
pill_texts = ['March 7-8, 2026', 'Estadio Hiram Bithorn', 'San Juan, Puerto Rico']
pdf.set_font('Helvetica', 'B', 10)
total_w = sum([pdf.get_string_width(t) + 20 for t in pill_texts]) + 16
x_start = (210 - total_w) / 2
pdf.set_y(pdf.get_y())
pdf.set_x(x_start)
for t in pill_texts:
    w = pdf.get_string_width(t) + 20
    rx = pdf.get_x()
    ry = pdf.get_y()
    pdf.set_fill_color(60, 55, 110)
    pdf.set_draw_color(245, 200, 66)
    pdf.rect(rx, ry, w, 10, 'FD')
    pdf.set_text_color(245, 200, 66)
    pdf.set_x(rx)
    pdf.cell(w, 10, t, align='C')
    pdf.set_x(pdf.get_x() + 8)

pdf.ln(20)

# Flying from
pdf.set_font('Helvetica', 'I', 10)
pdf.set_text_color(130, 125, 175)
pdf.cell(0, 8, 'FLYING FROM RDU  ·  NO PASSPORT REQUIRED', align='C', ln=True)

# Baseball emoji substitute
pdf.set_y(50)
pdf.set_font('Helvetica', 'B', 48)
pdf.set_text_color(245, 200, 66)
pdf.cell(0, 20, '* WBC 2026 *', align='C', ln=True)


# ─────────────────────────────────────────
# HELPER FUNCTIONS
# ─────────────────────────────────────────
DARK_NAVY = (15, 12, 41)
MID_NAVY  = (48, 43, 99)
GOLD      = (245, 200, 66)
WHITE     = (255, 255, 255)
LIGHT_GRAY= (248, 248, 252)
TEXT_DARK = (30, 28, 60)
TEXT_MID  = (70, 70, 100)
GREEN_TIP = (82, 183, 136)

def section_label(pdf, text):
    pdf.set_font('Helvetica', 'B', 8)
    pdf.set_text_color(*GOLD)
    label_w = pdf.get_string_width(text) + 4
    pdf.cell(label_w, 6, text, ln=False)
    # Gold underline
    x = pdf.get_x() - label_w
    y = pdf.get_y() + 7
    pdf.set_draw_color(*GOLD)
    pdf.set_line_width(0.8)
    pdf.line(x, y, x + label_w, y)
    pdf.set_line_width(0.2)
    pdf.ln(10)

def h2(pdf, text):
    pdf.set_font('Helvetica', 'B', 22)
    pdf.set_text_color(*DARK_NAVY)
    pdf.multi_cell(0, 10, text, ln=True)
    pdf.ln(2)

def h3(pdf, text):
    pdf.ln(4)
    pdf.set_font('Helvetica', 'B', 12)
    pdf.set_text_color(*MID_NAVY)
    pdf.cell(0, 7, text, ln=True)
    pdf.ln(1)

def body(pdf, text):
    pdf.set_font('Helvetica', '', 10)
    pdf.set_text_color(*TEXT_MID)
    pdf.multi_cell(0, 5.5, text)
    pdf.ln(2)

def callout(pdf, title, text, color=None):
    if color is None:
        color = (255, 248, 220)
    border = GOLD
    pdf.set_fill_color(*color)
    pdf.set_draw_color(*border)
    pdf.set_line_width(0.8)
    x = pdf.get_x()
    y = pdf.get_y()
    # Calculate height needed
    pdf.set_font('Helvetica', 'B', 10)
    title_h = 6
    pdf.set_font('Helvetica', '', 10)
    # Use multi_cell width
    pdf.rect(x, y, 166, 2, 'F')  # placeholder, will be covered
    pdf.set_fill_color(*color)
    pdf.rect(x - 1, y, 167, 24, 'FD')
    pdf.set_xy(x + 3, y + 3)
    pdf.set_font('Helvetica', 'B', 10)
    pdf.set_text_color(*DARK_NAVY)
    pdf.cell(0, 6, f'  {title}', ln=True)
    pdf.set_x(x + 3)
    pdf.set_font('Helvetica', '', 9.5)
    pdf.set_text_color(*TEXT_MID)
    pdf.multi_cell(160, 5, f'  {text}')
    pdf.set_line_width(0.2)
    pdf.ln(3)

def table_header(pdf, cols):
    pdf.set_fill_color(*DARK_NAVY)
    pdf.set_text_color(*WHITE)
    pdf.set_font('Helvetica', 'B', 9)
    for col, w in cols:
        pdf.cell(w, 8, col, border=0, fill=True)
    pdf.ln()

def table_row(pdf, cells, widths, highlight=False, alt=False):
    if highlight:
        pdf.set_fill_color(255, 251, 220)
    elif alt:
        pdf.set_fill_color(*LIGHT_GRAY)
    else:
        pdf.set_fill_color(255, 255, 255)
    pdf.set_text_color(*TEXT_DARK)
    pdf.set_font('Helvetica', '', 9)
    for cell, w in zip(cells, widths):
        pdf.cell(w, 7, cell, border=0, fill=True)
    pdf.ln()
    # subtle divider
    pdf.set_draw_color(220, 220, 235)
    pdf.set_line_width(0.1)
    pdf.line(pdf.get_x(), pdf.get_y(), pdf.get_x() + sum(widths), pdf.get_y())

def step_item(pdf, num, title, detail):
    x = pdf.get_x()
    y = pdf.get_y()
    # Circle number
    pdf.set_fill_color(*MID_NAVY)
    pdf.ellipse(x, y, 8, 8, 'F')
    pdf.set_xy(x, y)
    pdf.set_font('Helvetica', 'B', 9)
    pdf.set_text_color(*WHITE)
    pdf.cell(8, 8, str(num), align='C')
    # Title + detail
    pdf.set_xy(x + 11, y + 1)
    pdf.set_font('Helvetica', 'B', 10)
    pdf.set_text_color(*DARK_NAVY)
    pdf.cell(0, 5, title, ln=True)
    pdf.set_x(x + 11)
    pdf.set_font('Helvetica', '', 9.5)
    pdf.set_text_color(*TEXT_MID)
    pdf.multi_cell(155, 5, detail)
    pdf.ln(3)

def day_header(pdf, text):
    pdf.set_fill_color(*MID_NAVY)
    pdf.set_text_color(*WHITE)
    pdf.set_font('Helvetica', 'B', 11)
    pdf.cell(0, 9, f'  {text}', fill=True, ln=True)
    pdf.ln(2)

def day_item(pdf, time, desc, is_game=False):
    x = pdf.get_x()
    if is_game:
        pdf.set_fill_color(255, 251, 230)
        pdf.set_draw_color(*GOLD)
    else:
        pdf.set_fill_color(*LIGHT_GRAY)
        pdf.set_draw_color(210, 210, 230)
    pdf.set_line_width(0.6)
    pdf.rect(x, pdf.get_y(), 166, 9, 'FD')
    pdf.set_line_width(0.2)
    pdf.set_xy(x + 2, pdf.get_y() + 1.5)
    pdf.set_font('Helvetica', 'B', 9)
    pdf.set_text_color(*MID_NAVY)
    pdf.cell(26, 6, time)
    pdf.set_font('Helvetica', 'B' if is_game else '', 9.5)
    pdf.set_text_color(*DARK_NAVY)
    pdf.cell(0, 6, desc, ln=True)
    pdf.ln(1)

def checklist_item(pdf, text, priority=False):
    x = pdf.get_x()
    y = pdf.get_y()
    if priority:
        pdf.set_fill_color(255, 251, 230)
        pdf.set_draw_color(*GOLD)
    else:
        pdf.set_fill_color(*LIGHT_GRAY)
        pdf.set_draw_color(200, 200, 220)
    pdf.set_line_width(0.5)
    pdf.rect(x, y, 166, 9, 'FD')
    pdf.set_line_width(0.2)
    # Checkbox
    pdf.rect(x + 3, y + 2.5, 4, 4, 'D')
    pdf.set_xy(x + 10, y + 2)
    pdf.set_font('Helvetica', 'B' if priority else '', 9.5)
    pdf.set_text_color(*DARK_NAVY)
    pdf.cell(0, 5.5, text)
    pdf.ln(10)


# ─────────────────────────────────────────
# PAGE 1 -- INTRO & WHY SAN JUAN
# ─────────────────────────────────────────
pdf.add_page()

section_label(pdf, 'WELCOME')
h2(pdf, "You're Going to the\nWorld Baseball Classic")

# Intro box
pdf.set_fill_color(248, 244, 255)
pdf.set_draw_color(*GOLD)
pdf.set_line_width(0)
pdf.rect(pdf.get_x() - 1, pdf.get_y(), 167, 3, 'F')
pdf.set_line_width(1.2)
pdf.line(pdf.get_x() - 1, pdf.get_y(), pdf.get_x() - 1, pdf.get_y() + 28)
pdf.set_line_width(0.2)
pdf.set_fill_color(250, 248, 255)
pdf.rect(pdf.get_x(), pdf.get_y(), 166, 28, 'F')
pdf.set_xy(pdf.get_x() + 5, pdf.get_y() + 4)
pdf.set_font('Helvetica', '', 10.5)
pdf.set_text_color(40, 36, 80)
pdf.multi_cell(158, 6,
    "The 2026 World Baseball Classic is the most electric baseball event on the planet "
    "and San Juan, Puerto Rico is the loudest, most passionate venue of the entire tournament. "
    "When Puerto Rico takes the field at Estadio Hiram Bithorn, it doesn't feel like a baseball game "
    "it feels like a World Cup match. This guide walks you through everything you need to plan and "
    "enjoy the perfect weekend trip.")
pdf.ln(8)

h3(pdf, 'Why San Juan?')
cols = [('Factor', 55), ('San Juan', 111)]
table_header(pdf, cols)
rows = [
    ('Crowd Intensity',   'Among the loudest in all of pool play -- 5 out of 5 stars'),
    ('Baseball Quality',  'Elite -- Cuba & Puerto Rico are storied baseball nations'),
    ('Destination Feel',  'Tropical island, Old San Juan, beaches, rum culture'),
    ('Travel from RDU',   '~3.5 hr flight, NO passport required (US territory)'),
    ('Weekend-Friendly',  'Fly Friday eve, return Sunday night -- perfect 2-night trip'),
]
for i, (a, b) in enumerate(rows):
    table_row(pdf, [a, b], [55, 111], alt=(i % 2 == 1))

pdf.ln(4)
h3(pdf, 'Your Weekend Games -- Estadio Hiram Bithorn')
cols2 = [('Date', 34), ('Time (AST)', 30), ('Matchup', 72), ('Priority', 30)]
widths2 = [34, 30, 72, 30]
table_header(pdf, cols2)
game_rows = [
    ('Sat, Mar 7', '7:00 PM', 'Panama vs. Puerto Rico',  'PRIORITY ***'),
    ('Sat, Mar 7', '12:00 PM','Colombia vs. Canada',      'Optional'),
    ('Sun, Mar 8', '12:00 PM','Colombia vs. Cuba',        'Yes - strong'),
    ('Sun, Mar 8', '7:00 PM', 'Panama vs. Canada',        'Good game'),
]
for i, row in enumerate(game_rows):
    table_row(pdf, list(row), widths2, highlight=(i==0), alt=(i % 2 == 1 and i != 0))

pdf.ln(4)
callout(pdf,
    'Book Tonight -- It\'s Already Thursday',
    'The Saturday night Puerto Rico game is the hottest pool-play ticket in San Juan.\n'
    'Prices change by the hour. Lock in tickets and your flight before you sleep tonight.')


# ─────────────────────────────────────────
# PAGE 2 -- FLIGHTS + HOTELS
# ─────────────────────────────────────────
pdf.add_page()

section_label(pdf, 'STEP 1')
h2(pdf, 'Book Your Flight')

body(pdf, 'Flying from Raleigh-Durham (RDU) to San Juan (SJU). Flight time is approximately 3.5 hours.')

h3(pdf, 'Best Flight Options')
widths3 = [36, 44, 40, 46]
table_header(pdf, [('Airline', 36), ('Route', 44), ('Est. Price (RT)', 40), ('Book At', 46)])
flight_rows = [
    ('JetBlue (best)',  'RDU -> SJU nonstop',     '~$128-$180',  'jetblue.com'),
    ('Frontier',        'RDU -> SJU (1 stop)',     '~$74-$130',   'flyfrontier.com'),
    ('American',        'RDU -> SJU via CLT',      '~$150-$200',  'aa.com'),
]
for i, r in enumerate(flight_rows):
    table_row(pdf, list(r), widths3, alt=(i % 2 == 1))

body(pdf, 'Best place to search: google.com/flights -- search RDU to SJU, depart Mar 7, return Mar 8.')

h3(pdf, 'Ideal Departure Times')
day_item(pdf, 'Fri evening', 'Fly out Friday March 6 (6-8 PM) -- arrive SJU ~10 PM. Hit the ground running Saturday.')
day_item(pdf, 'Sat morning', 'Fly out Saturday March 7 (7-9 AM) -- arrive by noon. Still catch the afternoon game.')
day_item(pdf, 'Return',      'Fly home Sunday March 8 evening (8-10 PM SJU) -- land RDU around midnight.')

pdf.ln(8)
section_label(pdf, 'STEP 2')
h2(pdf, 'Book Your Hotel')

body(pdf, 'Stay in Old San Juan or Condado. Both are walkable, vibrant, and central to everything.')

widths4 = [48, 34, 48, 36]
table_header(pdf, [('Hotel', 48), ('Neighborhood', 34), ('Vibe', 48), ('Est./Night', 36)])
hotel_rows = [
    ('Hotel El Convento', 'Old San Juan', 'Historic boutique luxury', '~$250-$350'),
    ('La Concha Resort',  'Condado',      'Beach resort, lively',     '~$200-$300'),
    ('Condado Vanderbilt','Condado',      'Grand, upscale',           '~$300-$500'),
    ('Airbnb',            'Old San Juan', 'Local feel, budget option', '~$100-$200'),
]
for i, r in enumerate(hotel_rows):
    table_row(pdf, list(r), widths4, alt=(i % 2 == 1))

body(pdf, 'Search: booking.com or airbnb.com -- filter by Old San Juan neighborhood.')

callout(pdf,
    'Pro Tip -- Stay in Old San Juan',
    'Old San Juan is the most walkable and atmospheric area. Walk to bars, restaurants, '
    'and El Morro fort. Uber to the stadium in about 10 minutes.',
    color=(238, 248, 242))


# ─────────────────────────────────────────
# PAGE 3 -- TICKET BUYING
# ─────────────────────────────────────────
pdf.add_page()

section_label(pdf, 'STEP 3')
h2(pdf, 'Buy Your Game Tickets')

body(pdf, 'Two main platforms for WBC San Juan tickets. Start with PRticket.com -- the official local Puerto Rico platform with the best selection.')

h3(pdf, 'Platform 1 -- PRticket.com  (Recommended)')
step_item(pdf, 1, 'Go to the event page',
    'Visit: worldbaseballclassic.prticket.com/events/worldbaseballclassic\nYou will see all WBC games listed by date.')
step_item(pdf, 2, 'Find your game',
    'Look for "Saturday, March 7 -- 7:00 PM: Panama vs. Puerto Rico." Click it first -- this is your priority ticket.')
step_item(pdf, 3, 'Choose your section',
    'Ticket categories: lower level/field ($150-$250+), upper level ($50-$150), general admission ($30-$80).\nLower bowl is worth it for the Puerto Rico game.')
step_item(pdf, 4, 'Select quantity & seats',
    'Pick seats on the seat map. Anything in the lower bowl gives a great view and puts you in the crowd energy.')
step_item(pdf, 5, 'Check out',
    'Create a free PRticket account or check out as a guest. Pay with credit card. Tickets arrive digitally via email -- download the QR code to your phone before you travel.')

h3(pdf, 'Platform 2 -- Ticketmaster  (Backup)')
step_item(pdf, 1, 'Search Ticketmaster',
    'Go to ticketmaster.com and search "World Baseball Classic Puerto Rico 2026" to find all WBC San Juan events.')
step_item(pdf, 2, 'Click the event and accept terms',
    'Click the March 7 Panama vs. Puerto Rico event. Accept the tournament Terms of Service if prompted.')
step_item(pdf, 3, 'Use the interactive seating map',
    'Ticketmaster shows a color-coded map of Hiram Bithorn. Green = cheaper; red/gold = premium. Click a section to see prices.')
step_item(pdf, 4, 'Check out and get mobile tickets',
    'You need a free Ticketmaster account. Tickets arrive in the Ticketmaster app. Download the app and save tickets offline before your trip.')

callout(pdf,
    'Also check: Vivid Seats & SeatGeek',
    'Both list WBC San Juan games with all-in pricing. Good option if PRticket / Ticketmaster are sold out in your preferred section.',
    color=(238, 248, 242))

h3(pdf, 'Ticket Priority Order')
checklist_item(pdf, 'Saturday Mar 7, 7 PM -- Panama vs. Puerto Rico  (BUY FIRST)', priority=True)
checklist_item(pdf, 'Sunday Mar 8, 12 PM -- Colombia vs. Cuba  (strong add-on)', priority=True)
checklist_item(pdf, 'Saturday Mar 7, 12 PM -- Colombia vs. Canada  (optional warm-up)')


# ─────────────────────────────────────────
# PAGE 4 -- ITINERARY + FOOD
# ─────────────────────────────────────────
pdf.add_page()

section_label(pdf, 'YOUR SCHEDULE')
h2(pdf, 'Weekend Itinerary')

day_header(pdf, 'Friday, March 6 -- Arrival Night')
day_item(pdf, '6-8 PM',  'Depart RDU')
day_item(pdf, '~10 PM',  'Arrive SJU -- check in to hotel')
day_item(pdf, 'Late',    'Late drink on Calle San Sebastian in Old San Juan -- streets will be alive')
pdf.ln(3)

day_header(pdf, 'Saturday, March 7 -- Game Day')
day_item(pdf, 'Morning', 'Walk Old San Juan -- colorful streets, El Morro fort views, coffee')
day_item(pdf, '12:00 PM','Optional: Colombia vs. Canada at Hiram Bithorn (~10 min Uber)')
day_item(pdf, '4-6 PM',  'Lunch, rest, get ready -- grab food before the evening game')
day_item(pdf, '7:00 PM', 'PANAMA VS. PUERTO RICO -- arrive 45 min early for the pregame atmosphere', is_game=True)
day_item(pdf, '~10 PM',  'Post-game bar crawl -- Old San Juan / Calle Fortaleza')
pdf.ln(3)

day_header(pdf, 'Sunday, March 8 -- Beach + Baseball')
day_item(pdf, 'Morning', 'Condado Beach or Isla Verde -- 20 min from Old San Juan')
day_item(pdf, '12:00 PM','COLOMBIA VS. CUBA -- elite baseball, incredible Cuban squad', is_game=True)
day_item(pdf, 'Afternoon','Explore Santurce art district or do a final Old San Juan walk')
day_item(pdf, '8-10 PM', 'Depart SJU -- land RDU around midnight')
pdf.ln(6)

section_label(pdf, 'WHERE TO EAT')
h2(pdf, 'Food & Drinks')

widths5 = [52, 72, 42]
table_header(pdf, [('Restaurant', 52), ('Must Try', 72), ('Area', 42)])
food_rows = [
    ('El Jibarito',      'Mofongo con pollo -- classic PR comfort food', 'Old San Juan'),
    ('La Factoria',      'Craft cocktails + small plates -- iconic bar',  'Old San Juan'),
    ('La Barrachina',    'Birthplace of the pina colada. Do it.',        'Old San Juan'),
    ('Lote 23',          'Food truck park -- variety, great local scene', 'Santurce'),
    ('Raices',           'Traditional Puerto Rican cuisine, full menu',  'Old San Juan'),
]
for i, r in enumerate(food_rows):
    table_row(pdf, list(r), widths5, alt=(i % 2 == 1))


# ─────────────────────────────────────────
# PAGE 5 -- TIPS + BUDGET + CHECKLIST
# ─────────────────────────────────────────
pdf.add_page()

section_label(pdf, 'NEED TO KNOW')
h2(pdf, 'Tips & Logistics')

widths6 = [42, 124]
table_header(pdf, [('Topic', 42), ('What to Know', 124)])
tip_rows = [
    ('Cell Service',    'Puerto Rico is a US territory -- your phone works normally, no international plan'),
    ('Getting Around',  'Uber works great in San Juan. No need to rent a car.'),
    ('Stadium Gates',   'Hiram Bithorn opens 90 min before first pitch. Arrive early for the PR game.'),
    ('Mobile Tickets',  'Download tickets before arriving -- stadium WiFi is spotty when packed'),
    ('Cash',            'Helpful for street food, small vendors, and tips'),
    ('Weather',         '~82 degF in March, possible brief showers -- pack light, small umbrella'),
    ('ATMs',            'Widely available in Old San Juan and Condado'),
    ('Passport',        'NOT required -- Puerto Rico is a US territory'),
]
for i, r in enumerate(tip_rows):
    table_row(pdf, list(r), widths6, alt=(i % 2 == 1))

pdf.ln(6)
section_label(pdf, 'BUDGET')
h2(pdf, 'Estimated Costs')

widths7 = [60, 35, 35, 36]
table_header(pdf, [('Item', 60), ('Budget', 35), ('Mid-Range', 35), ('Splurge', 36)])
budget_rows = [
    ('Flights (round-trip)',        '$130',  '$200',   '$350'),
    ('Hotel (2 nights)',            '$200',  '$500',   '$800'),
    ('Game tickets (2-4 games)',    '$150',  '$350',   '$600'),
    ('Food & drinks',               '$100',  '$200',   '$350'),
    ('Transport (Uber)',            '$30',   '$50',    '$80'),
]
for i, r in enumerate(budget_rows):
    table_row(pdf, list(r), widths7, alt=(i % 2 == 1))
# Total row
pdf.set_fill_color(15, 12, 41)
pdf.set_text_color(245, 200, 66)
pdf.set_font('Helvetica', 'B', 10)
for cell, w in zip(['TOTAL ESTIMATED', '~$610', '~$1,300', '~$2,180'], widths7):
    pdf.cell(w, 9, cell, fill=True)
pdf.ln(12)

section_label(pdf, 'FINAL CHECKLIST')
h2(pdf, 'Before You Go -- Do This Now')

checklist_item(pdf, 'Buy Sat Mar 7 ticket -- Panama vs. Puerto Rico at 7 PM  (buy FIRST)', priority=True)
checklist_item(pdf, 'Book your flight -- google.com/flights, RDU to SJU', priority=True)
checklist_item(pdf, 'Book your hotel -- Old San Juan or Condado', priority=True)
checklist_item(pdf, 'Buy Sun Mar 8 ticket -- Colombia vs. Cuba at 12 PM')
checklist_item(pdf, 'Download the Uber app')
checklist_item(pdf, 'Save tickets to phone offline before your trip')
checklist_item(pdf, 'Grab cash at RDU before departure')
checklist_item(pdf, 'Pack light -- 1 carry-on is plenty for 2 nights')
checklist_item(pdf, 'Wear comfortable shoes -- lots of walking in Old San Juan')


# ─────────────────────────────────────────
# OUTPUT
# ─────────────────────────────────────────
out_path = '/Users/alexhuckabee/Antigravity/wbc_trip_san_juan_2026.pdf'
pdf.output(out_path)
print(f'PDF saved to: {out_path}')
