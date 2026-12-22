# -*- coding: utf-8 -*-
"""
All editable site content lives here. Change a value, run `python3 build.py`,
and every page is regenerated into ../site/.

PRICES ARE DRAFT PLACEHOLDERS. Replace them with your real landed/retail
prices before going live. Set price to None to show "Price on request".
`was` (optional) shows a struck-through compare-at price and a "Save" label.
"""

SITE = {
    "brand": "Hoymiles PH",
    "domain": "hoymiles.ph",
    "url": "https://hoymiles.ph",
    # Legal entity that actually sells/installs. Shown in footer + About.
    "company": "",                                          # optional legal name; empty = brand
    "tagline": "Open energy for every Filipino home.",
    "footer_tag": ("Be solar-ready.", "Open energy for all."),
    # Leave empty to hide. Customers then reach you through the quote/contact form.
    "phones": [],
    "email": "",
    "address": "",
    "hours": "Mon–Sat, 8:00 AM – 6:00 PM",
    # Paste full links to show these icons (empty = hidden):
    "facebook": "",       # https://www.facebook.com/<your-page>
    "instagram": "",
    "messenger": "",      # https://m.me/<your-page>  (also shows the floating chat button)
    "viber": "",
    # Paste a Formspree / Web3Forms / Getform endpoint here to receive form
    # submissions by email. Leave empty and forms fall back to opening the
    # visitor's email app with everything pre-filled.
    # Paste your Google Apps Script web-app URL (same setup as the Marstek
    # site) to receive quote requests. Empty = form asks people to call.
    "quote_endpoint": "https://script.google.com/macros/s/AKfycbwJEOfCmpKu5Qp51tVnLZ9a4zeKm9uOq-eUFTCGnot9GYgqvMMFUbFLoHS8czgE_9gl/exec",
    # Where the "Apply now" dealer buttons go (e.g. a Google Form / Netlify form).
    "dealer_apply_url": "quote.html?topic=dealer",
    # Shows a thin "draft" bar on every page. Set False before launch.
    "draft_banner": False,
    "year": 2026,
}

# Savings calculator defaults (editable by the visitor on the page too)
CALC = {
    "meralco_rate": 15.5510,       # PHP/kWh, Nov 2026 residential, check bill
    "meralco_label": "November 2026",
    "sun_hours": 4.0,              # kWh per kWp per day after losses
    "export_rate": 6.00,           # PHP/kWh credited for exported energy (net-metering, approx.)
    "panel_w": 500,                # solar panel size used in the calculator (W)
    "panel_price": 5000,           # PHP per 500 W panel
    "install": 100000,             # PHP, standard installation per home
}

CATEGORIES = [
    {"id": "hibattery", "name": "HiBattery plug-in storage", "short": "HiBattery",
     "blurb": "Plug-and-play LFP storage from 4.02 to 16 kWh. Adds backup and stores your solar without rewiring the house.",
     "icon": "battery"},
]


PRODUCTS = [
    # ------------------------------ HIBATTERY -------------------------------
    {
        "id": "hibattery-inverter", "cat": "hibattery", "name": "HiBattery Inverter", "featured": True,
        "model": "HiBattery Inverter", "tagline": "Plug-in storage with 4 kW of solar input.",
        "subtitle": "4.02 kWh plug-and-play micro storage, DC and AC coupled, expandable to 16 kWh.",
        "price": 125000, "was": None,
        "note": "Unit price. Add HiBattery (Stack) modules for more storage.",
        "lead": "An all-rounder that takes up to four panels directly, stores the energy, and switches to backup automatically when the grid fails.",
        "about": [
            "HiBattery Inverter has four MPPTs (4 × 1,000 W) for direct solar input and up to 2,500 VA output. Stack extra modules to reach 16.08 kWh.",
            "LFP cells rated for 8,000 cycles, an IP66 casing and a 10-year warranty make it a long-term investment."
        ],
        "features": ["4.02 kWh, expandable to 16.08 kWh", "4 kW PV input (4 MPPTs)", "2,500 VA max output",
                     "Automatic backup switchover", "LFP, 8,000 cycles", "IP66", "Wi-Fi + Bluetooth, local MQTT", "10-year warranty"],
        "specs": [("Capacity", "4.02 kWh (up to 16.08 kWh)"), ("PV input", "4 × 1,000 W MPPT"),
                  ("Max output", "2,500 VA"), ("Chemistry", "LFP, 8,000 cycles"), ("Enclosure", "IP66"),
                  ("Connectivity", "Bluetooth, 2.4 GHz Wi-Fi"), ("Warranty", "10 years")],
        "install": ["Plug-and-play", "Optional smart meter for zero-export control", "Indoor or outdoor"],
        "why": [("All-in-one micro", "Solar input and storage in one."), ("Grows to 16 kWh", "Stackable."),
                ("Weatherproof", "IP66."), ("Smart", "App and local control.")],
        "pills": [("4 kW", "Solar input"), ("4–16 kWh", "Capacity"), ("8,000", "Life cycles"), ("2,500 W", "Backup output")],
        "keyspecs": [("4.02 kWh", "Capacity"), ("16.08 kWh", "Expandable capacity"), ("4 × 1,000 W", "Max solar input"),
                     ("2,500 VA", "Max output power"), ("800 VA", "On-grid AC output"), ("LFP · 8,000 cycles", "Battery chemistry"),
                     ("10 years", "Warranty"), ("15 years", "Product lifespan"), ("IP66", "Waterproof & dustproof"),
                     ("−20 to 55 °C", "Operating temperature"), ("520 × 199 × 384 mm", "Dimensions (L × W × H)"), ("Bluetooth, Wi-Fi", "Wireless connection")],
        "addons": ["hibattery-stack"],
    },
    {
        "id": "hibattery-stack", "cat": "hibattery", "name": "HiBattery (Stack)", "featured": True,
        "model": "HiBattery (Stack)", "tagline": "More storage, stacked on top.",
        "subtitle": "4.02 kWh stackable battery module for the HiBattery Inverter, up to 16.08 kWh in one stack.",
        "price": 115000, "was": None, "note": "Unit price. Needs a HiBattery Inverter.",
        "lead": "Need more evening power or longer backup? Stack HiBattery modules onto your HiBattery Inverter, now or later.",
        "about": ["Each module adds 4.02 kWh. Stack up to three on one HiBattery Inverter for 16.08 kWh in total.",
                  "Same LFP cells, IP66 casing and 10-year warranty as the HiBattery Inverter."],
        "features": ["4.02 kWh per module", "Stacks on the HiBattery Inverter", "Up to 16.08 kWh per stack", "LFP, 8,000 cycles", "IP66"],
        "specs": [("Capacity", "4.02 kWh per module"), ("Max stack", "16.08 kWh with the HiBattery Inverter"),
                  ("Chemistry", "LFP, 8,000 cycles"), ("Enclosure", "IP66")],
        "install": ["Stacks onto the HiBattery Inverter", "Add modules any time"],
        "why": [("Grow when you need to", "Start with one, add more later."), ("Same footprint", "Stacks vertically.")],
        "pills": [("4.02 kWh", "Per module"), ("16.08 kWh", "Max with Inverter"), ("8,000", "Life cycles"), ("IP66", "Waterproof")],
        "keyspecs": [("4.02 kWh", "Capacity per module"), ("Up to 3", "Modules per HiBattery Inverter"), ("16.08 kWh", "Max total with the Inverter"),
                     ("LFP · 8,000 cycles", "Battery chemistry"), ("IP66", "Waterproof & dustproof"), ("10 years", "Warranty")],
        "addons": ["hibattery-inverter"],
    },
]

NEWS = [
    {"date": "2026-11-19", "title": "Hoymiles helps power a remote mountain school in Pangasinan",
     "summary": "An off-grid solar system using Hoymiles equipment now supplies electricity to Kulangew Elementary School, a community that had gone without reliable power."},
    {"date": "2026-11-12", "title": "Hoymiles CEO Yang Bo named to TIME100 Climate 2026",
     "summary": "TIME recognised Hoymiles' founder and CEO among the leaders driving climate action in business."},
]

FAQ = [
    ("What is the difference between the HiBattery Inverter and HiBattery (Stack)?",
     "The HiBattery Inverter is the main unit: solar panels plug into it directly (up to 4 kW) and it stores the energy. HiBattery (Stack) modules stack onto it to add more storage, up to 16.08 kWh in total."),
    ("Will my lights stay on during a brownout?",
     "Yes. HiBattery switches to backup automatically when the grid fails, so your essential loads keep running."),
    ("Can I add a battery to my existing solar?",
     "Yes. The HiBattery Inverter is both DC- and AC-coupled, so it can work beside a solar system you already have. Send us your system details and we will confirm the setup."),
    ("Can I add more storage later?",
     "Yes. Add HiBattery (Stack) modules to the HiBattery Inverter, up to 16.08 kWh in one stack."),
    ("Do you handle net metering with Meralco or my cooperative?",
     "We prepare the technical documents and guide you through your distribution utility’s net-metering application. Timelines depend on the DU."),
    ("How long is the warranty?",
     "Warranty is set by Hoymiles and depends on the product. HiBattery Inverter carries 10 years. We register your system and handle claims locally."),
    ("How do I monitor my system?",
     "Through the Hoymiles app on iOS and Android: daily generation, battery level, backup status and savings."),
    ("Do you install outside Metro Manila?",
     "Yes, across Luzon, Visayas and Mindanao. Ask us for the nearest installation team."),
]

# ---------------------------------------------------------------------------
# IMAGES — official Hoymiles product shots and photography. Run
# `python3 get_images.py` once (needs internet) to download them into images/;
# the build then uses the local copies automatically.
# ---------------------------------------------------------------------------
CDN = "https://w3oss.hoymiles.com/uploadfile/1/"
IMAGES = {
    "logo":              CDN + "202511/90d38bae74.svg",
    "logo-light":        CDN + "202511/831f6e4823.svg",
    # product photo (both HiBattery products use the same shot)
    "hibattery-inverter": CDN + "202606/c9df205d86.png",
    "hibattery-stack":    CDN + "202606/c9df205d86.png",
    # lifestyle photography (hoymiles.com home page)
    "photo-family-home":   CDN + "202603/a0130b2aa6.jpg",
    "photo-solar-field":   CDN + "202606/c830d03f9c.jpg",
}

# Hero carousel on the home page, in order.
HERO = [
    {"id": "hibattery-inverter", "eyebrow": "Plug-in home battery", "photo": "photo-solar-field",
     "pillars": ["4.02 kWh, to 16 kWh", "4 kW solar input", "IP66"]},
]
FEATURED = ["hibattery-inverter", "hibattery-stack"]

# One-line spec shown under the name on product cards (hoymiles.com style).
SPECLINE = {
    "hibattery-inverter": "4.02 kWh | DC & AC-Coupled | Plug-and-Play",
    "hibattery-stack": "4.02 kWh | Stackable | LFP",
}

# Savings calculator + home quick estimate: HiBattery set-ups it can recommend
# (equipment price only; the calculator adds panels and installation from CALC).
# kwp = solar the set-up can take (the HiBattery Inverter has 4 kW of solar input).
SYSTEMS = [
    {"slug": "hibattery-inverter", "name": "HiBattery Inverter (4.02 kWh)",                       "price": 125000,              "kwp": 4, "kwh": 4.02},
    {"slug": "hibattery-inverter", "name": "HiBattery Inverter + 1 HiBattery (Stack) (8.04 kWh)",  "price": 125000 + 115000,     "kwp": 4, "kwh": 8.04},
    {"slug": "hibattery-inverter", "name": "HiBattery Inverter + 2 HiBattery (Stack) (12.06 kWh)", "price": 125000 + 2 * 115000, "kwp": 4, "kwh": 12.06},
    {"slug": "hibattery-inverter", "name": "HiBattery Inverter + 3 HiBattery (Stack) (16.08 kWh)", "price": 125000 + 3 * 115000, "kwp": 4, "kwh": 16.08},
]
AC_BATTERY = "hibattery-inverter"   # what the calculator recommends for homes that already have solar

# ------------------------------------------------------------------
# YOUR OWN CREDENTIALS (homepage "Why buy from us" + numbers bar).
# PLACEHOLDERS — replace every value with your real figures before launch.
SELLER = {
    # False = the "Why buy from us" section is hidden and the numbers bar shows Hoymiles facts.
    # Set True only once every figure below is real.
    "ready": False,
    "stats": [("4.02–16 kWh", "HiBattery storage"),
              ("120+", "Homes installed in the Philippines"),
              ("10 years", "Battery warranty, serviced locally"),
              ("48 hrs", "Service response in Metro Manila")],
    "pillars": [("shield", "Authorized and accountable", "Genuine Hoymiles stock with the full manufacturer warranty, claimed and handled by us — not shipped abroad."),
                ("tool", "Licensed installers", "Our own electrical engineers survey, install and commission every system, and file your net-metering papers."),
                ("tag", "Pay in installments", "0% installments up to 12 months on major credit cards, plus bank financing for larger systems."),
                ("people", "After-sales that answers", "One local team for monitoring, maintenance and repairs, reachable by phone or Viber.")],
    "installs": [  # replace with photos of YOUR installations
                 ("photo-solar-field", "HiBattery Inverter · 8 kWh", "Quezon City"),
                 ("photo-family-home", "HiBattery Inverter · 16 kWh", "Alabang, Muntinlupa"),
                 ("photo-solar-field", "HiBattery · 4 kWh", "Clark, Pampanga")],
    "quote": ("We haven't noticed a single brownout since the HiBattery went in, and our Meralco bill dropped by more than half.",
              "Homeowner, Quezon City"),
}
