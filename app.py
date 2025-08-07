import os
from flask import Flask, request, jsonify, render_template
from openai import OpenAI

# --- 1. INITIALIZATION ---
app = Flask(__name__)

API_KEY = os.environ.get("OPENROUTER_API_KEY")

if not API_KEY:
    print("WARNING: API Key is not set.")
    client = None
else:
    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=API_KEY
    )
    print("OpenRouter client initialized successfully.")

# --- 2. KNOWLEDGE BASE (WITH ALL DETAILS COMBINED) ---

ADMISSIONS_INFO = """
### Admissions at CU
To get admitted, you'll need to take the **CUCET entrance test**.
*   Apply for CUCET online.
*   Get your score and rank.
*   Participate in online counseling to choose your course.
*   Finally, verify your documents and pay the fee to confirm your seat.
"""

LIBRARY_INFO = """
### The Library
The main **Central Library is in Block D6**.
*   It's generally open from 8 AM to 8 PM on weekdays.
*   You can find over 140,000 books and access many more e-books and journals online.
*   You can issue and return books yourself using the self-service kiosks.
"""

CLUBS_INFO = """
### Student Clubs
CU has over 100 student clubs for all interests!
*   **To Join:** Look for recruitment drives at the start of the academic year.
*   **Where to Ask:** The Department of Student Welfare (DSW) has information on all clubs.
*   **Examples:** There are technical clubs like the Google Developer Club, and cultural clubs for dance, music, and drama.
"""

# --- NEW: All hostel details combined into one comprehensive block ---
HOSTEL_INFO = """
### Complete Hostel Information

Here is a comprehensive guide to hostel life at CU:

#### Girls' Hostels
*   **Hostels:** Tagore, Sukhna, Shivalik, and Govind hostels are available for girls.
*   **Tagore Hostel:** Has a tuck shop where you can also get print-outs. Attendance is from 8:00 PM to 8:15 PM.
*   **Shivalik Hostel:** Does not have a tuck shop. Attendance is from 8:00 PM to 8:30 PM.
*   **Gate Closing Time:** On normal days, the main gate for girls' hostels closes at **8:00 PM**. During campus events, this is extended to **11:00 PM**.

#### Boys' Hostels & Facilities
*   **Hostels:** Major boys' hostels include Nek Chand (NC) and Zakir.
*   **NC 3:** Has a grocery shop in the basement.
*   **NC 4:** Has a stationery shop available for student needs.
*   **Laundry Service:** Available in NC 6. The price is ₹70 per kg, with a 5 kg minimum load.

#### Important Rules (All Hostels)
*   **Boys' Attendance:** Attendance is taken between **7:30 PM and 8:30 PM**. Be on time, as your parents may be called by the warden if you are late.
*   **Out-Pass System:** To leave the campus, you must generate a **day pass** or **night pass** from your respective warden's office.

#### Mess Timings
*   **Monday to Friday:**
    *   Breakfast: 7:30 AM - 9:00 AM
    *   Lunch: 12:00 PM - 1:45 PM
    *   Snacks: 4:30 PM - 5:15 PM
    *   Dinner: 7:30 PM - 9:00 PM
*   **Weekend & Holidays:**
    *   Breakfast: 8:00 AM - 9:30 AM
    *   Lunch: 12:30 PM - 2:00 PM
    *   Snacks: 4:30 PM - 5:15 PM
    *   Dinner: 7:30 PM - 9:00 PM
"""

PLACEMENTS_INFO = """
### Placements at CU
CU has a very strong placement record.
*   **Top Companies:** Microsoft, Google, and Amazon are some of the companies that recruit from campus.
*   **Highest Packages:** The highest packages have gone above 1 Crore for international roles and over 50 Lakhs for domestic roles.
*   **Support:** The university provides training to prepare you for interviews.
"""

CAMPUS_LIFE_INFO = """
### Campus Safety and Health
Your well-being is a top priority at CU.
*   **Security:** The campus has 24/7 security and CCTV surveillance.
*   **Health:** A medical dispensary with doctors is available on campus 24/7 for any health concerns. An ambulance is also available for emergencies.
"""

DIRECTIONS_LIBRARY_INFO = "To get to the Library from the Main Gate, walk straight past Block C-1, take the first major right, and the library is in the large building on your left (Block D-6)."

DSW_INFO = """
### Contact Department of Student Welfare (DSW)

I don't have a record of that specific query. For any official information, you can contact the DSW.

*   **Location:** The DSW office is located in **Block C-4**, near the Student Plaza.
*   **Contact:** You can reach them at the general helpline: **0172-350-1200**.
*   **Hours:** They are generally open from 9 AM to 5 PM on weekdays.
"""

# --- 3. DEFINE THE CHATBOT LOGIC ---
@app.route('/chat', methods=['POST'])
def chat():
    user_message = request.json.get('message')
    if not user_message:
        return jsonify({"response": "Please enter a message."})

    user_message_lower = user_message.lower()
    
    creator_keywords = ["who made you", "creator", "developer", "who created you"]
    admissions_keywords = ["admission", "apply", "cucet", "get into cu"]
    library_keywords = ["library", "where is the library", "books"]
    clubs_keywords = ["club", "join a club", "societies"]
    hostel_keywords = ["hostel", "mess", "laundry", "accommodation", "tagore", "shivalik", "sukhna", "govind", "gate time", "nc", "nek chand", "zakir", "attendance", "out pass"]
    placements_keywords = ["placement", "jobs", "career", "salary"]
    campus_life_keywords = ["safety", "health", "security", "doctor", "medical"]
    
    response = ""
    if any(keyword in user_message_lower for keyword in creator_keywords):
        response = "I was created by Shubham, Aditya, Suhani, and Ruhani, with the great contribution of Shubham."
    elif any(keyword in user_message_lower for keyword in admissions_keywords):
        response = ADMISSIONS_INFO
    elif "library" in user_message_lower and ("direction" in user_message_lower or "go" in user_message_lower):
        response = DIRECTIONS_LIBRARY_INFO
    elif any(keyword in user_message_lower for keyword in library_keywords):
        response = LIBRARY_INFO
    elif any(keyword in user_message_lower for keyword in clubs_keywords):
        response = CLUBS_INFO
    # Simplified Logic: If any hostel-related keyword is found, give all the details
    elif any(keyword in user_message_lower for keyword in hostel_keywords):
        response = HOSTEL_INFO
    elif any(keyword in user_message_lower for keyword in placements_keywords):
        response = PLACEMENTS_INFO
    elif any(keyword in user_message_lower for keyword in campus_life_keywords):
        response = CAMPUS_LIFE_INFO
    else:
        # The DSW info is the final fallback for unknown campus queries
        response = DSW_INFO
        
    return jsonify({"response": response})

# --- 4. The unchanged parts of the file ---
@app.route('/')
def home():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)
