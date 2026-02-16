from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime
from dateutil.relativedelta import relativedelta

app = FastAPI(title="Lucky Color API")

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For production, replace "*" with your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mulank mapping to lucky colors
MULANK_COLOR = {
    1: "Red",
    2: "Blue",
    3: "Green",
    4: "Yellow",
    5: "Orange",
    6: "White",
    7: "Purple",
    8: "Pink",
    9: "Gold"
}

@app.get("/")
def home():
    return {"message": "Lucky Color API is running!"}

@app.get("/lucky-color")
def lucky_color(dob: str):
    """
    Get lucky color based on date of birth
    dob format: YYYY-MM-DD
    """
    try:
        birth_date = datetime.strptime(dob, "%Y-%m-%d")
    except ValueError:
        return {"error": "Invalid date format. Use YYYY-MM-DD."}

    # Calculate Mulank = sum of digits of day until single digit
    day = birth_date.day
    mulank = day
    while mulank > 9:
        mulank = sum(int(d) for d in str(mulank))

    color = MULANK_COLOR.get(mulank, "Unknown")
    return {
        "dob": dob,
        "mulank": mulank,
        "lucky_color": color
    }
