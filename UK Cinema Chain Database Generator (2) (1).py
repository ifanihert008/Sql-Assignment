import sqlite3
import random
from datetime import datetime, timedelta

random.seed(55)

# ============================================================================
# REFERENCE DATA
# ============================================================================

FIRST_NAMES_MALE = [
    "Oliver", "George", "Arthur", "Noah", "Muhammad", "Leo", "Oscar",
    "Harry", "Jack", "Henry", "Charlie", "Thomas", "James", "William",
    "Daniel", "Ethan", "Lucas", "Matthew", "Samuel", "Joseph",
    "David", "Benjamin", "Ryan", "Liam", "Dylan", "Nathan", "Connor",
    "Callum", "Mohammed", "Ali", "Hassan", "Raj", "Vikram", "Chen",
    "Wei", "Patrick", "Sean", "Rory", "Finn", "Declan"
]

FIRST_NAMES_FEMALE = [
    "Olivia", "Amelia", "Isla", "Ava", "Ivy", "Freya", "Lily",
    "Florence", "Mia", "Sophie", "Ella", "Grace", "Phoebe", "Emily",
    "Scarlett", "Charlotte", "Jessica", "Hannah", "Lucy", "Eleanor",
    "Ruby", "Alice", "Isabelle", "Daisy", "Fatima", "Aisha", "Priya",
    "Ananya", "Mei", "Niamh", "Zara", "Layla", "Maryam", "Emma",
    "Sarah", "Rachel", "Laura", "Victoria", "Elizabeth", "Margaret"
]

LAST_NAMES = [
    "Smith", "Jones", "Williams", "Taylor", "Brown", "Davies", "Evans",
    "Wilson", "Thomas", "Roberts", "Johnson", "Lewis", "Walker",
    "Wood", "Thompson", "White", "Watson", "Jackson", "Wright", "Green",
    "Harris", "Cooper", "King", "Lee", "Martin", "Clarke", "Morgan",
    "Hughes", "Edwards", "Hill", "Moore", "Clark", "Harrison",
    "Patel", "Khan", "Singh", "Ahmed", "Ali", "Hussain", "Chen",
    "Wang", "Li", "O'Brien", "Murphy", "Kelly", "Kowalski", "Nowak",
    "Scott", "Young", "Morris", "Hall", "Ward", "Turner", "Carter"
]

GENDERS = ["Male", "Female", "Non-binary", "Prefer not to say"]
GENDER_WEIGHTS = [47, 48, 3, 2]

UK_REGIONS = [
    "London", "South East", "South West", "East of England",
    "West Midlands", "East Midlands", "Yorkshire", "North West",
    "North East", "Wales", "Scotland", "Northern Ireland"
]
REGION_WEIGHTS = [18, 14, 9, 10, 9, 7, 9, 11, 4, 5, 8, 3]

MEMBERSHIP_TIERS = ["Standard", "Silver", "Gold", "VIP"]
TIER_WEIGHTS = [45, 30, 18, 7]

# Film data: (title, genre, rating_cert, runtime_min, language, condition)
FILMS_DATA = {
    "Action": [
        ("Shadow Protocol", "StormLight Pictures", 118, "English", "First Run"),
        ("Ironclad Rising", "Titan Studios", 132, "English", "First Run"),
        ("Velocity Edge", "StormLight Pictures", 105, "English", "First Run"),
        ("Rogue Horizon", "Apex Films", 141, "English", "Re-release"),
        ("Thunder Strike", "Titan Studios", 97, "English", "First Run"),
        ("Crimson Fury", "Apex Films", 126, "English", "First Run"),
        ("Steel Vanguard", "StormLight Pictures", 113, "English", "Re-release"),
        ("Night Ops", "Titan Studios", 99, "English", "First Run"),
        ("Blaze Runner", "Apex Films", 108, "English", "Classic"),
        ("Zero Hour", "StormLight Pictures", 122, "English", "First Run"),
    ],
    "Comedy": [
        ("Absolutely Barking", "Laughing Fox Films", 94, "English", "First Run"),
        ("The Mix-Up", "BrightSide Studios", 101, "English", "First Run"),
        ("Wedding Mayhem", "Laughing Fox Films", 109, "English", "Re-release"),
        ("Office Chaos", "BrightSide Studios", 88, "English", "First Run"),
        ("My Brilliant Disaster", "Laughing Fox Films", 96, "English", "First Run"),
        ("Flat Share Fiasco", "BrightSide Studios", 92, "English", "First Run"),
        ("Road Trip Roulette", "Laughing Fox Films", 103, "English", "Classic"),
        ("Double Booked", "BrightSide Studios", 87, "English", "First Run"),
        ("The Last Laugh", "Laughing Fox Films", 98, "English", "Re-release"),
        ("Pranks Academy", "BrightSide Studios", 91, "English", "First Run"),
    ],
    "Drama": [
        ("The Silent River", "Meridian Films", 137, "English", "First Run"),
        ("Broken Threads", "Harbour Lane Pictures", 124, "English", "First Run"),
        ("A Life Divided", "Meridian Films", 142, "English", "Re-release"),
        ("Autumn in Edinburgh", "Harbour Lane Pictures", 118, "English", "First Run"),
        ("Paper Walls", "Meridian Films", 109, "English", "First Run"),
        ("The Long Walk Home", "Harbour Lane Pictures", 131, "English", "Classic"),
        ("Between Tides", "Meridian Films", 115, "English", "First Run"),
        ("Letters Never Sent", "Harbour Lane Pictures", 128, "English", "First Run"),
        ("Closing Time", "Meridian Films", 96, "English", "Re-release"),
        ("The Weight of Snow", "Harbour Lane Pictures", 140, "English", "First Run"),
    ],
    "Horror": [
        ("The Hollow Dark", "Nightshade Studios", 102, "English", "First Run"),
        ("Beneath the Floor", "DreadWorks Films", 91, "English", "First Run"),
        ("Whispers at Dawn", "Nightshade Studios", 97, "English", "Re-release"),
        ("The Locked Ward", "DreadWorks Films", 104, "English", "First Run"),
        ("Skin Deep", "Nightshade Studios", 88, "English", "First Run"),
        ("The Vanishing", "DreadWorks Films", 95, "English", "Classic"),
        ("Red Chapel", "Nightshade Studios", 110, "English", "First Run"),
        ("Crawl Space", "DreadWorks Films", 86, "English", "First Run"),
        ("The Watcher", "Nightshade Studios", 99, "English", "Re-release"),
        ("Dead Signal", "DreadWorks Films", 93, "English", "First Run"),
    ],
    "Sci-Fi": [
        ("Orbit Decay", "NovaStar Pictures", 148, "English", "First Run"),
        ("The Last Colony", "Quantum Films", 135, "English", "First Run"),
        ("Singularity Point", "NovaStar Pictures", 129, "English", "Re-release"),
        ("Deep Space Meridian", "Quantum Films", 142, "English", "First Run"),
        ("The Terraform Project", "NovaStar Pictures", 117, "English", "First Run"),
        ("Binary Sun", "Quantum Films", 123, "English", "Classic"),
        ("Neon Frontier", "NovaStar Pictures", 111, "English", "First Run"),
        ("Echo Station", "Quantum Films", 104, "English", "First Run"),
        ("Parallel Drift", "NovaStar Pictures", 138, "English", "Re-release"),
        ("Void Walker", "Quantum Films", 119, "English", "First Run"),
    ],
    "Family": [
        ("The Magic Garden", "Sunbeam Animation", 92, "English", "First Run"),
        ("Paws and Claws Adventure", "Starlight Family Films", 88, "English", "First Run"),
        ("The Flying Bicycle", "Sunbeam Animation", 95, "English", "Re-release"),
        ("Captain Whiskers", "Starlight Family Films", 84, "English", "First Run"),
        ("Treasure Island Express", "Sunbeam Animation", 99, "English", "First Run"),
        ("The Brave Little Fox", "Starlight Family Films", 81, "English", "Classic"),
        ("Cloud Kingdom", "Sunbeam Animation", 90, "English", "First Run"),
        ("Robot Friends Forever", "Starlight Family Films", 86, "English", "First Run"),
        ("The Great Bake Off Quest", "Sunbeam Animation", 93, "English", "Re-release"),
        ("Penguin Patrol", "Starlight Family Films", 79, "English", "First Run"),
    ],
}

STUDIOS = list(set(
    film[1]
    for films in FILMS_DATA.values()
    for film in films
))

RATING_CERTS = ["U", "PG", "12A", "15", "18"]
GENRE_CERT_MAP = {
    "Action": ["12A", "15", "15", "15", "18"],
    "Comedy": ["PG", "12A", "12A", "15", "15"],
    "Drama": ["12A", "12A", "15", "15", "PG"],
    "Horror": ["15", "15", "18", "18", "15"],
    "Sci-Fi": ["12A", "12A", "15", "15", "PG"],
    "Family": ["U", "U", "PG", "PG", "U"],
}

PAYMENT_METHODS = [
    "Credit Card", "Debit Card", "PayPal", "Apple Pay",
    "Google Pay", "Gift Card", "Cash"
]
PAYMENT_WEIGHTS = [28, 25, 18, 12, 9, 5, 3]

BOOKING_STATUSES = [
    "Confirmed", "Confirmed", "Confirmed", "Confirmed",
    "Cancelled", "Refunded", "No-Show"
]
BOOKING_STATUS_WEIGHTS = [50, 5, 5, 5, 15, 12, 8]
BOOKING_STATUSES_UNIQUE = ["Confirmed", "Cancelled", "Refunded", "No-Show"]
BOOKING_STATUS_WEIGHTS_CLEAN = [65, 15, 12, 8]

SEAT_CLASSES = ["Standard", "Premium", "VIP", "Accessible"]
SEAT_CLASS_WEIGHTS = [55, 25, 12, 8]

SCREEN_TYPES = ["Standard", "IMAX", "4DX", "ScreenX", "Dolby Atmos"]
SCREEN_TYPE_WEIGHTS = [40, 20, 10, 10, 20]

FILM_CONDITIONS = ["First Run", "Re-release", "Classic"]
CONDITION_WEIGHTS = [70, 20, 10]

TICKET_PRICES = {
    "Standard": {"Standard": 9.99, "Premium": 13.49, "VIP": 18.99, "Accessible": 7.99},
    "IMAX": {"Standard": 14.99, "Premium": 18.49, "VIP": 24.99, "Accessible": 11.99},
    "4DX": {"Standard": 16.99, "Premium": 20.49, "VIP": 26.99, "Accessible": 13.99},
    "ScreenX": {"Standard": 15.99, "Premium": 19.49, "VIP": 25.99, "Accessible": 12.99},
    "Dolby Atmos": {"Standard": 13.99, "Premium": 17.49, "VIP": 22.99, "Accessible": 10.99},
}

CINEMA_LOCATIONS = [
    ("CineVault London Leicester Square", "London", 8),
    ("CineVault Manchester Arndale", "North West", 6),
    ("CineVault Birmingham Bullring", "West Midlands", 6),
    ("CineVault Glasgow Buchanan", "Scotland", 5),
    ("CineVault Cardiff Bay", "Wales", 5),
    ("CineVault Leeds White Rose", "Yorkshire", 5),
    ("CineVault Bristol Harbourside", "South West", 4),
    ("CineVault Edinburgh Fountainpark", "Scotland", 5),
    ("CineVault Liverpool ONE", "North West", 5),
    ("CineVault Belfast Victoria Square", "Northern Ireland", 4),
]

SHOWING_TIMES = ["10:00", "12:30", "14:00", "15:30", "17:00",
                  "18:30", "19:45", "20:15", "21:00", "22:30"]


# ============================================================================
# HELPER FUNCTIONS
# ============================================================================

def generate_customer_dob():
    """Generate DOB for cinema-goer (age 16-80)."""
    today = datetime(2026, 2, 1)
    age_group = random.choices(
        ["young", "adult", "middle", "senior"],
        weights=[30, 35, 22, 13], k=1)[0]
    if age_group == "young":
        age_days = random.randint(16 * 365, 29 * 365)
    elif age_group == "adult":
        age_days = random.randint(30 * 365, 45 * 365)
    elif age_group == "middle":
        age_days = random.randint(46 * 365, 64 * 365)
    else:
        age_days = random.randint(65 * 365, 80 * 365)
    return (today - timedelta(days=age_days)).strftime("%Y-%m-%d")


def generate_registration_date():
    """Generate customer registration date (2019-2026)."""
    start = datetime(2019, 1, 1)
    days_range = (datetime(2026, 1, 31) - start).days
    return (start + timedelta(days=random.randint(0, days_range))
            ).strftime("%Y-%m-%d")


def generate_release_date():
    """Generate film release date (2020-2026)."""
    start = datetime(2020, 1, 1)
    days_range = (datetime(2026, 1, 31) - start).days
    return (start + timedelta(days=random.randint(0, days_range))
            ).strftime("%Y-%m-%d")


def generate_showing_date():
    """Generate showing date (2024-2026)."""
    start = datetime(2024, 1, 1)
    days_range = (datetime(2026, 1, 31) - start).days
    return (start + timedelta(days=random.randint(0, days_range))
            ).strftime("%Y-%m-%d")


def generate_booking_date(showing_date_str):
    """Generate booking date up to 30 days before showing."""
    showing = datetime.strptime(showing_date_str, "%Y-%m-%d")
    days_before = random.randint(0, 30)
    booking = showing - timedelta(days=days_before)
    return booking.strftime("%Y-%m-%d")


def generate_ticket_price(screen_type, seat_class, condition):
    """Generate ticket price based on screen, seat, and condition."""
    base = TICKET_PRICES.get(screen_type, TICKET_PRICES["Standard"]) \
        .get(seat_class, 9.99)
    # slight variation
    price = round(base * random.uniform(0.95, 1.05), 2)
    if condition == "Re-release":
        price = round(price * 0.85, 2)
    elif condition == "Classic":
        price = round(price * 0.70, 2)
    return price


def calculate_total_spent(cursor, customer_id):
    """Calculate total spent by customer on tickets + concessions."""
    cursor.execute("""
        SELECT COALESCE(
            SUM(bs.ticket_price_gbp) + SUM(b.concession_spend_gbp), 0)
        FROM booking_seats bs
        JOIN bookings b ON bs.booking_id = b.booking_id
        WHERE b.customer_id = ?
    """, (customer_id,))
    result = cursor.fetchone()[0]
    if result is None:
        return 0.0
    return round(result, 2)


# ============================================================================
# DATABASE CREATION
# ============================================================================

def create_database(db_path="uk_cinema.db"):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute("PRAGMA foreign_keys = ON;")

    print("Creating tables...")

    # TABLE: customers (1200+ rows)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS customers (
            customer_id     INTEGER PRIMARY KEY AUTOINCREMENT,
            first_name      TEXT    NOT NULL,
            last_name       TEXT    NOT NULL,
            date_of_birth   TEXT    NOT NULL,              -- INTERVAL
            gender          TEXT    NOT NULL,              -- NOMINAL
            email_domain    TEXT    NOT NULL,              -- NOMINAL
            region          TEXT    NOT NULL,              -- NOMINAL
            date_registered TEXT    NOT NULL,              -- INTERVAL
            membership_tier TEXT    NOT NULL               -- ORDINAL
                            CHECK(membership_tier IN
                            ('Standard','Silver','Gold','VIP')),
            total_spent_gbp REAL   NOT NULL DEFAULT 0     -- RATIO
                            CHECK(total_spent_gbp >= 0)
        );
    """)

    # TABLE: films
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS films (
            film_id         INTEGER PRIMARY KEY AUTOINCREMENT,
            title           TEXT    NOT NULL,
            genre           TEXT    NOT NULL,              -- NOMINAL
            studio          TEXT    NOT NULL,              -- NOMINAL
            rating_cert     TEXT    NOT NULL               -- ORDINAL
                            CHECK(rating_cert IN
                            ('U','PG','12A','15','18')),
            runtime_minutes INTEGER NOT NULL               -- RATIO
                            CHECK(runtime_minutes > 0),
            language        TEXT    NOT NULL,              -- NOMINAL
            film_condition  TEXT    NOT NULL               -- ORDINAL
                            CHECK(film_condition IN
                            ('First Run','Re-release','Classic')),
            release_date    TEXT    NOT NULL               -- INTERVAL
        );
    """)

    # TABLE: screens
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS screens (
            screen_id       INTEGER PRIMARY KEY AUTOINCREMENT,
            cinema_name     TEXT    NOT NULL,              -- NOMINAL
            screen_number   INTEGER NOT NULL               -- RATIO
                            CHECK(screen_number > 0),
            screen_type     TEXT    NOT NULL               -- NOMINAL
                            CHECK(screen_type IN
                            ('Standard','IMAX','4DX','ScreenX',
                             'Dolby Atmos')),
            capacity        INTEGER NOT NULL               -- RATIO
                            CHECK(capacity > 0),
            region          TEXT    NOT NULL               -- NOMINAL
        );
    """)

    # TABLE: showings
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS showings (
            showing_id      INTEGER PRIMARY KEY AUTOINCREMENT,
            film_id         INTEGER NOT NULL,              -- FK
            screen_id       INTEGER NOT NULL,              -- FK
            showing_date    TEXT    NOT NULL,              -- INTERVAL
            showing_time    TEXT    NOT NULL,              -- INTERVAL
            tickets_sold    INTEGER NOT NULL DEFAULT 0     -- RATIO
                            CHECK(tickets_sold >= 0),
            FOREIGN KEY (film_id) REFERENCES films(film_id)
                ON DELETE CASCADE ON UPDATE CASCADE,
            FOREIGN KEY (screen_id) REFERENCES screens(screen_id)
                ON DELETE CASCADE ON UPDATE CASCADE
        );
    """)

    # TABLE: bookings
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS bookings (
            booking_id      INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_id     INTEGER NOT NULL,              -- FK
            showing_id      INTEGER NOT NULL,              -- FK
            booking_date    TEXT    NOT NULL,              -- INTERVAL
            payment_method  TEXT    NOT NULL,              -- NOMINAL
            booking_status  TEXT    NOT NULL               -- NOMINAL
                            CHECK(booking_status IN
                            ('Confirmed','Cancelled','Refunded',
                             'No-Show')),
            number_of_tickets INTEGER NOT NULL             -- RATIO
                            CHECK(number_of_tickets > 0),
            concession_spend_gbp REAL NOT NULL DEFAULT 0   -- RATIO
                            CHECK(concession_spend_gbp >= 0),
            discount_percent REAL  NOT NULL DEFAULT 0      -- RATIO
                            CHECK(discount_percent BETWEEN 0 AND 100),
            FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
                ON DELETE CASCADE ON UPDATE CASCADE,
            FOREIGN KEY (showing_id) REFERENCES showings(showing_id)
                ON DELETE CASCADE ON UPDATE CASCADE
        );
    """)

    # TABLE: booking_seats (links bookings to individual seats)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS booking_seats (
            seat_id         INTEGER PRIMARY KEY AUTOINCREMENT,
            booking_id      INTEGER NOT NULL,              -- FK
            seat_row        TEXT    NOT NULL,              -- NOMINAL
            seat_number     INTEGER NOT NULL               -- RATIO
                            CHECK(seat_number > 0),
            seat_class      TEXT    NOT NULL               -- ORDINAL
                            CHECK(seat_class IN
                            ('Standard','Premium','VIP','Accessible')),
            ticket_price_gbp REAL  NOT NULL                -- RATIO
                            CHECK(ticket_price_gbp > 0),
            FOREIGN KEY (booking_id) REFERENCES bookings(booking_id)
                ON DELETE CASCADE ON UPDATE CASCADE
        );
    """)

    # TABLE: reviews
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS reviews (
            review_id       INTEGER PRIMARY KEY AUTOINCREMENT,
            film_id         INTEGER NOT NULL,              -- FK
            customer_id     INTEGER NOT NULL,              -- FK
            star_rating     INTEGER NOT NULL               -- ORDINAL
                            CHECK(star_rating BETWEEN 1 AND 5),
            review_date     TEXT    NOT NULL,              -- INTERVAL
            review_title    TEXT,
            review_text     TEXT,
            spoiler_flag    INTEGER NOT NULL DEFAULT 0     -- NOMINAL (bool)
                            CHECK(spoiler_flag IN (0, 1)),
            helpfulness_score INTEGER                      -- ORDINAL
                            CHECK(helpfulness_score BETWEEN 0 AND 100),
            FOREIGN KEY (film_id) REFERENCES films(film_id)
                ON DELETE CASCADE ON UPDATE CASCADE,
            FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
                ON DELETE CASCADE ON UPDATE CASCADE
        );
    """)

    # TABLE: watchlists (COMPOUND KEY)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS watchlists (
            customer_id     INTEGER NOT NULL,              -- FK
            film_id         INTEGER NOT NULL,              -- FK
            date_added      TEXT    NOT NULL,              -- INTERVAL
            priority_rank   INTEGER NOT NULL               -- ORDINAL
                            CHECK(priority_rank BETWEEN 1 AND 10),
            notify_on_showing INTEGER NOT NULL DEFAULT 0   -- NOMINAL (bool)
                            CHECK(notify_on_showing IN (0, 1)),
            PRIMARY KEY (customer_id, film_id),            -- COMPOUND KEY
            FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
                ON DELETE CASCADE ON UPDATE CASCADE,
            FOREIGN KEY (film_id) REFERENCES films(film_id)
                ON DELETE CASCADE ON UPDATE CASCADE
        );
    """)

    print("Inserting data...")

    # --- Insert Films ---
    print("  Inserting films...")
    film_ids = []
    film_conditions = {}
    for genre, films in FILMS_DATA.items():
        for title, studio, runtime, language, condition in films:
            cert = random.choice(GENRE_CERT_MAP[genre])
            release = generate_release_date()
            cursor.execute("""
                INSERT INTO films (title, genre, studio, rating_cert,
                runtime_minutes, language, film_condition, release_date)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (title, genre, studio, cert, runtime, language,
                  condition, release))
            fid = cursor.lastrowid
            film_ids.append(fid)
            film_conditions[fid] = condition

    # --- Insert Screens ---
    print("  Inserting screens...")
    screen_ids = []
    screen_types = {}
    for cinema_name, region, num_screens in CINEMA_LOCATIONS:
        for s in range(1, num_screens + 1):
            stype = random.choices(
                SCREEN_TYPES, weights=SCREEN_TYPE_WEIGHTS, k=1)[0]
            if stype == "IMAX":
                capacity = random.randint(250, 400)
            elif stype in ("4DX", "ScreenX"):
                capacity = random.randint(80, 150)
            else:
                capacity = random.randint(120, 300)
            cursor.execute("""
                INSERT INTO screens (cinema_name, screen_number,
                screen_type, capacity, region)
                VALUES (?, ?, ?, ?, ?)
            """, (cinema_name, s, stype, capacity, region))
            sid = cursor.lastrowid
            screen_ids.append(sid)
            screen_types[sid] = stype

    # --- Insert Customers (1200) ---
    print("  Inserting 1200 customers...")
    num_customers = 1200
    EMAIL_DOMAINS = [
        "gmail.com", "yahoo.co.uk", "outlook.com", "hotmail.co.uk",
        "icloud.com", "protonmail.com", "btinternet.com", "sky.com",
        "aol.com", "live.co.uk"
    ]
    EMAIL_DOMAIN_WEIGHTS = [35, 12, 18, 8, 10, 4, 5, 4, 2, 2]

    customer_reg_dates = {}

    for i in range(num_customers):
        gender = random.choices(GENDERS, weights=GENDER_WEIGHTS, k=1)[0]
        if gender == "Male":
            first_name = random.choice(FIRST_NAMES_MALE)
        elif gender == "Female":
            first_name = random.choice(FIRST_NAMES_FEMALE)
        else:
            first_name = random.choice(
                FIRST_NAMES_MALE + FIRST_NAMES_FEMALE)

        last_name = random.choice(LAST_NAMES)
        dob = generate_customer_dob()
        email_domain = random.choices(
            EMAIL_DOMAINS, weights=EMAIL_DOMAIN_WEIGHTS, k=1)[0]
        region = random.choices(
            UK_REGIONS, weights=REGION_WEIGHTS, k=1)[0]
        reg_date = generate_registration_date()
        tier = random.choices(
            MEMBERSHIP_TIERS, weights=TIER_WEIGHTS, k=1)[0]

        cursor.execute("""
            INSERT INTO customers (first_name, last_name, date_of_birth,
            gender, email_domain, region, date_registered,
            membership_tier, total_spent_gbp)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, 0)
        """, (first_name, last_name, dob, gender, email_domain,
              region, reg_date, tier))

        customer_reg_dates[cursor.lastrowid] = reg_date

    customer_ids = list(customer_reg_dates.keys())

    # --- Insert Showings (2000) ---
    print("  Inserting 2000 showings...")
    num_showings = 2000
    showing_data = {}

    for i in range(num_showings):
        film_id = random.choice(film_ids)
        screen_id = random.choice(screen_ids)
        s_date = generate_showing_date()
        s_time = random.choice(SHOWING_TIMES)
        tickets_sold = 0  # updated later

        cursor.execute("""
            INSERT INTO showings (film_id, screen_id, showing_date,
            showing_time, tickets_sold)
            VALUES (?, ?, ?, ?, ?)
        """, (film_id, screen_id, s_date, s_time, tickets_sold))

        showing_data[cursor.lastrowid] = (film_id, screen_id, s_date)

    showing_ids = list(showing_data.keys())

    # --- Insert Bookings (3000) ---
    print("  Inserting 3000 bookings...")
    num_bookings = 3000
    booking_data = {}

    for i in range(num_bookings):
        cust_id = random.choice(customer_ids)
        show_id = random.choice(showing_ids)
        show_film_id, show_screen_id, show_date = showing_data[show_id]
        b_date = generate_booking_date(show_date)

        payment = random.choices(
            PAYMENT_METHODS, weights=PAYMENT_WEIGHTS, k=1)[0]
        status = random.choices(
            BOOKING_STATUSES_UNIQUE,
            weights=BOOKING_STATUS_WEIGHTS_CLEAN, k=1)[0]

        num_tickets = random.choices(
            [1, 2, 3, 4, 5, 6],
            weights=[25, 35, 20, 12, 5, 3], k=1)[0]

        # Concession spend (popcorn, drinks, etc.)
        if random.random() < 0.65:
            concession = round(random.uniform(3.50, 25.00), 2)
        else:
            concession = 0.0

        # Discount based on tier
        cursor.execute(
            "SELECT membership_tier FROM customers WHERE customer_id = ?",
            (cust_id,))
        tier = cursor.fetchone()[0]

        discount = 0.0
        if tier == "Silver" and random.random() < 0.3:
            discount = random.choice([5, 10])
        elif tier == "Gold" and random.random() < 0.5:
            discount = random.choice([10, 15, 20])
        elif tier == "VIP" and random.random() < 0.7:
            discount = random.choice([15, 20, 25, 30])

        cursor.execute("""
            INSERT INTO bookings (customer_id, showing_id, booking_date,
            payment_method, booking_status, number_of_tickets,
            concession_spend_gbp, discount_percent)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (cust_id, show_id, b_date, payment, status,
              num_tickets, concession, discount))

        booking_data[cursor.lastrowid] = (
            cust_id, show_id, show_screen_id, show_film_id, num_tickets)

    booking_ids = list(booking_data.keys())

    # --- Insert Booking Seats (7000+) ---
    print("  Inserting booking seats...")
    SEAT_ROWS = list("ABCDEFGHJKLMNPQRSTUVW")
    total_seats = 0

    for bid, (cust_id, show_id, scr_id, flm_id, num_tix) in \
            booking_data.items():
        s_type = screen_types[scr_id]
        condition = film_conditions[flm_id]
        for t in range(num_tix):
            seat_row = random.choice(SEAT_ROWS)
            seat_num = random.randint(1, 30)
            seat_class = random.choices(
                SEAT_CLASSES, weights=SEAT_CLASS_WEIGHTS, k=1)[0]
            price = generate_ticket_price(s_type, seat_class, condition)

            cursor.execute("""
                INSERT INTO booking_seats (booking_id, seat_row,
                seat_number, seat_class, ticket_price_gbp)
                VALUES (?, ?, ?, ?, ?)
            """, (bid, seat_row, seat_num, seat_class, price))
            total_seats += 1

    print(f"    {total_seats} seat records inserted.")

    # --- Update tickets_sold for showings ---
    print("  Updating showing tickets sold...")
    for show_id in showing_ids:
        cursor.execute("""
            SELECT COALESCE(SUM(b.number_of_tickets), 0)
            FROM bookings b WHERE b.showing_id = ?
            AND b.booking_status = 'Confirmed'
        """, (show_id,))
        sold = cursor.fetchone()[0]
        cursor.execute(
            "UPDATE showings SET tickets_sold = ? WHERE showing_id = ?",
            (sold, show_id))

    # --- Update total_spent for each customer ---
    print("  Updating customer total spent...")
    for cust_id in customer_ids:
        cursor.execute("""
            SELECT COALESCE(SUM(bs.ticket_price_gbp), 0)
            FROM booking_seats bs
            JOIN bookings b ON bs.booking_id = b.booking_id
            WHERE b.customer_id = ?
        """, (cust_id,))
        ticket_total = cursor.fetchone()[0]
        cursor.execute("""
            SELECT COALESCE(SUM(b.concession_spend_gbp), 0)
            FROM bookings b WHERE b.customer_id = ?
        """, (cust_id,))
        conc_total = cursor.fetchone()[0]
        total = round(ticket_total + conc_total, 2)
        cursor.execute(
            "UPDATE customers SET total_spent_gbp = ? WHERE customer_id = ?",
            (total, cust_id))

    # --- Insert Reviews (4000) ---
    print("  Inserting 4000 reviews...")
    REVIEW_TITLES = [
        "Absolutely brilliant film!", "Great night out",
        "Decent but overhyped", "Not what I expected",
        "Perfect date night movie", "Would watch again",
        "Disappointing storyline", "Exceeded all expectations",
        "Good for the whole family", "Walked out halfway",
        "Loved every minute!", "Just average really",
        "Fantastic cinematography", "Five stars well deserved",
        "Complete waste of time", "Highly recommend this one",
        "Does what it says on the tin", "Better than the trailer",
        "Average popcorn flick", "Best film of the year"
    ]

    REVIEW_TEXTS = [
        "Really enjoyed this film. Great performances throughout.",
        "Took the family and everyone loved it. Will go again.",
        "Decent plot but the pacing was a bit off in the middle.",
        "Not quite what the trailer promised but still enjoyable.",
        "Absolutely loved it. Already booked to see it again.",
        "The cinematography was stunning on the big screen.",
        "A bit slow to start but the ending was worth the wait.",
        "Saw this on IMAX and it was an incredible experience.",
        "Exactly the kind of film you want to see at the cinema.",
        "Could have been shorter but the acting was superb.",
        "Perfect for a rainy afternoon. Really entertaining.",
        "The sound design in Dolby Atmos was phenomenal.",
        "Great film but the couple next to me would not stop talking.",
        "Watched it with friends and we all gave it top marks.",
        "Slightly predictable but still a fun watch overall.",
        None, None, None, None, None
    ]

    for i in range(4000):
        film_id = random.choice(film_ids)
        cust_id = random.choice(customer_ids)

        star = random.choices(
            [1, 2, 3, 4, 5],
            weights=[5, 8, 15, 32, 40], k=1)[0]

        rev_date = (datetime(2024, 1, 1) +
                    timedelta(days=random.randint(0, 750))
                    ).strftime("%Y-%m-%d")

        title = random.choice(REVIEW_TITLES) if random.random() < 0.85 \
            else None
        text = random.choice(REVIEW_TEXTS)

        spoiler = 1 if random.random() < 0.15 else 0

        helpfulness = random.choices(
            list(range(0, 101)),
            weights=[50] + [1] * 100, k=1)[0] \
            if random.random() < 0.6 else None

        cursor.execute("""
            INSERT INTO reviews (film_id, customer_id, star_rating,
            review_date, review_title, review_text,
            spoiler_flag, helpfulness_score)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (film_id, cust_id, star, rev_date, title, text,
              spoiler, helpfulness))

    # --- Insert Watchlists (Compound Key) ---
    print("  Inserting watchlist data...")
    watchlist_records = set()
    watchlist_customers = random.sample(
        customer_ids, k=int(num_customers * 0.45))

    for cust_id in watchlist_customers:
        num_items = random.choices(
            [1, 2, 3, 4, 5, 6],
            weights=[25, 30, 20, 12, 8, 5], k=1)[0]
        watch_films = random.sample(
            film_ids, k=min(num_items, len(film_ids)))

        for rank, fid in enumerate(watch_films, 1):
            if (cust_id, fid) not in watchlist_records:
                watchlist_records.add((cust_id, fid))
                add_date = (datetime(2024, 1, 1) +
                            timedelta(days=random.randint(0, 750))
                            ).strftime("%Y-%m-%d")
                priority_rank = min(rank, 10)
                notify = 1 if random.random() < 0.45 else 0

                cursor.execute("""
                    INSERT INTO watchlists (customer_id, film_id,
                    date_added, priority_rank, notify_on_showing)
                    VALUES (?, ?, ?, ?, ?)
                """, (cust_id, fid, add_date, priority_rank, notify))

    # --- Indexes ---
    print("  Creating indexes...")
    cursor.execute(
        "CREATE INDEX idx_bookings_customer ON bookings(customer_id);")
    cursor.execute(
        "CREATE INDEX idx_bookings_showing ON bookings(showing_id);")
    cursor.execute(
        "CREATE INDEX idx_bookings_date ON bookings(booking_date);")
    cursor.execute(
        "CREATE INDEX idx_seats_booking ON booking_seats(booking_id);")
    cursor.execute(
        "CREATE INDEX idx_showings_film ON showings(film_id);")
    cursor.execute(
        "CREATE INDEX idx_showings_screen ON showings(screen_id);")
    cursor.execute(
        "CREATE INDEX idx_reviews_film ON reviews(film_id);")
    cursor.execute(
        "CREATE INDEX idx_reviews_customer ON reviews(customer_id);")
    cursor.execute(
        "CREATE INDEX idx_films_genre ON films(genre);")

    conn.commit()

    # --- Summary ---
    print("\n" + "=" * 55)
    print("DATABASE GENERATION COMPLETE")
    print("=" * 55)
    tables = ["customers", "films", "screens", "showings",
              "bookings", "booking_seats", "reviews", "watchlists"]
    for t in tables:
        cursor.execute(f"SELECT COUNT(*) FROM {t}")
        print(f"  {t:25s}: {cursor.fetchone()[0]:>6,} rows")

    print("\nDATA TYPE VERIFICATION:")
    cursor.execute("SELECT DISTINCT gender FROM customers LIMIT 4")
    print(f"  Nominal (gender):      {[r[0] for r in cursor.fetchall()]}")
    cursor.execute(
        "SELECT DISTINCT membership_tier FROM customers ORDER BY 1")
    print(f"  Ordinal (tier):        {[r[0] for r in cursor.fetchall()]}")
    cursor.execute(
        "SELECT MIN(date_of_birth), MAX(date_of_birth) FROM customers")
    dob = cursor.fetchone()
    print(f"  Interval (DOB):        {dob[0]} to {dob[1]}")
    cursor.execute(
        "SELECT MIN(total_spent_gbp), AVG(total_spent_gbp), "
        "MAX(total_spent_gbp) FROM customers")
    spent = cursor.fetchone()
    print(f"  Ratio (total spent):   "
          f"min=£{spent[0]:.2f}, avg=£{spent[1]:.2f}, max=£{spent[2]:.2f}")
    cursor.execute("SELECT DISTINCT genre FROM films ORDER BY 1")
    print(f"  Nominal (genre):       {[r[0] for r in cursor.fetchall()]}")
    cursor.execute("SELECT DISTINCT screen_type FROM screens ORDER BY 1")
    print(f"  Nominal (screen):      {[r[0] for r in cursor.fetchall()]}")

    print(f"\nSaved to: {db_path}")
    print("=" * 55)

    conn.close()
    return db_path


if __name__ == "__main__":
    create_database("uk_cinema.db")