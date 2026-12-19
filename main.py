import json
import os
from datetime import datetime, timezone, timedelta
import gspread
from google import genai
from google.oauth2 import service_account
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

# ---------- CONFIG (from GitHub Secrets / env vars) ----------
GEMINI_API_KEY = os.environ["GEMINI_API_KEY"].strip()
YOUTUBE_TOKEN_JSON = os.environ["YOUTUBE_TOKEN_JSON"].strip()
GOOGLE_SERVICE_ACCOUNT_JSON = os.environ["GOOGLE_SERVICE_ACCOUNT_JSON"].strip()
SPREADSHEET_ID = os.environ["SPREADSHEET_ID"].strip()
SHEET_NAME = os.environ.get("SHEET_NAME", "Sheet1")
VIDEO_FILE = os.environ.get("VIDEO_FILE", "shorts.mp4")
VIDEO_TOPIC = os.environ.get("VIDEO_TOPIC", "Tech Hack & Productivity Tip")
PRIVACY_STATUS = os.environ.get("PRIVACY_STATUS", "public")
VIEW_TARGET = int(os.environ.get("VIEW_TARGET", "1000"))
CHECK_AFTER_HOURS = int(os.environ.get("CHECK_AFTER_HOURS", "24"))
GEMINI_MODEL = os.environ.get("GEMINI_MODEL", "gemini-2.5-flash")

HEADERS = [
    "video_id",
    "title",
    "topic",
    "uploaded_at",
    "views",
    "likes",
    "status",
    "optimized",
    "last_checked",
    "notes",
]

def get_youtube_client():
    info = json.loads(YOUTUBE_TOKEN_JSON)
    creds = Credentials.from_authorized_user_info(info)
    if creds.expired and creds.refresh_token:
        creds.refresh(Request())
    return build("youtube", "v3", credentials=creds)

def get_sheet():
    sa_info = json.loads(GOOGLE_SERVICE_ACCOUNT_JSON)
    scopes = ["https://www.googleapis.com/auth/spreadsheets"]
    creds = service_account.Credentials.from_service_account_info(sa_info, scopes=scopes)
    gc = gspread.authorize(creds)
    ws = gc.open_by_key(SPREADSHEET_ID).worksheet(SHEET_NAME)
    existing = ws.row_values(1)
    if not existing:
        ws.append_row(HEADERS)
    return ws

def generate_metadata(gemini_client, topic, current_title=None, views=None):
    if current_title is not None and views is not None:
        prompt = (
            f"My YouTube Short about '{topic}' has only {views} views. "
            f"Current title: '{current_title}'. "
            "Write a more clickable, high-CTR replacement title (under 70 chars, include #Shorts), "
            "a short 2-line description with hashtags, and a 1-sentence hook note for the next video.\n"
            "Return ONLY valid JSON: {\"title\": \"...\", \"description\": \"...\", \"hook_note\": \"...\"}"
        )
    else:
        prompt = (
            f"Create metadata for a YouTube Short about '{topic}'. "
            "Write a catchy title (under 70 chars, include #Shorts) and a 2-line description with hashtags.\n"
            "Return ONLY valid JSON: {\"title\": \"...\", \"description\": \"...\", \"hook_note\": \"...\"}"
        )

    res = gemini_client.models.generate_content(
        model=GEMINI_MODEL,
        contents=prompt,
        config={"response_mime_type": "application/json"},
    )
    return json.loads(res.text)

def upload_short(youtube, file_path, title, description):
    body = {

        "snippet": {
            "title": title[:100],
            "description": description,
            "categoryId": "22",
        },
        "status": {
            "privacyStatus": PRIVACY_STATUS,
            "selfDeclaredMadeForKids": False,
        },
    }
    media = MediaFileUpload(file_path, chunksize=-1, resumable=True)
    req = youtube.videos().insert(part="snippet,status", body=body, media_body=media)
    resp = req.execute()
    return resp["id"]

def get_video_stats(youtube, video_id):
    resp = youtube.videos().list(part="statistics", id=video_id).execute()
    items = resp.get("items", [])
    if not items:
        return 0, 0
    stats = items[0].get("statistics", {})
    return int(stats.get("viewCount", 0)), int(stats.get("likeCount", 0))

def update_video_metadata(youtube, video_id, new_title, new_description):
    body = {
        "id": video_id,
        "snippet": {
            "title": title[:100],
            "description": description,
            "categoryId": "22",
        },
    }
    youtube.videos().update(part="snippet", body=body).execute()


def main():
    now = datetime.now(timezone.utc)
    now_iso = now.isoformat()

    gemini_client = genai.Client(api_key=GEMINI_API_KEY)
    youtube = get_youtube_client()
    ws = get_sheet()

    # 1. Auto-upload if VIDEO_FILE exists
    if os.path. exists(VIDEO_FILE):
        print(f"Found {VIDEO_FILE}. Generating metadata with Gemini...")
        meta = generate_metadata(gemini_client, VIDEO_TOPIC)
        video_id = upload_short(youtube, VIDEO_FILE, meta["title"], meta["description"])
        ws.append_row(
            [
                video_id,
                meta["title"],
                VIDEO_TOPIC,
                now_iso,
                0,
                0,
                "UPLOADED",
                "NO",
                now_iso,
                meta.get("hook_note", ""),
            ]
        )
        print(f"Uploaded video {video_id} and logged to Google Sheets."
    )
    else:
        print(f"No {VIDEO_FILE} found; skipping upload and running tracking/optimization.")

    # 2. Track views & auto-optimize underperforming videos
    records = ws.get_all_records()
    for idx, row in enumerate(records, start=2):
        vid = str(row.get("video_id", "")).strip()
        if not vid:
            continue

        views, likes = get_video_stats(youtube, vid)
        ws.update_cell(    ws.update_cell((idx, 5, views)
        ws.update_cell(    ws.update_cell(To find the required values for the given complex numbers $a = 3 + 2i$, $b = -1 + 3i$, and $c = 2 - i$, we will perform standard algebraic operations, remembering that **$i^2 = -1$**.

### 1. Find $a + b - c$

Group the real parts and the imaginary parts together:
$$a + b - c = (3 + 2i) + (-1 + 3i) - (2 - i)$$

Remove the parentheses (distribute the negative sign to $c$):
$$= 3 + 2i - 1 + 3i - 2 + i$$

Combine the real parts $(3 - 1 - 2)$ and the imaginary parts $(2i + 3i + i)$:
$$= (3 - 1 - 2) + i(2 + 3 + 1)$$
$$= 0 + 6i$$
$$\mathbf{= 6i}$$

---

### 2. Find $b \cdot c$

Use the FOIL method (First, Outer, Inner, Last) to multiply the two binomials:
$$b \cdot c = (-1 + 3i)(2 - i)$$

$$= (-1)(2) + (-1)(-i) + (3i)(2) + (3i)(-i)$$
$$= -2 + i + 6i - 3i^2$$

Combine like terms and substitute $i^2 = -1$:
$$= -2 + 7i - 3(-1)$$
$$= -2 + 7i + 3$$

Combine the real parts:
$$\mathbf{= 1 + 7i}$$

---

### 3. Find $b^2$

Square the binomial $(-1 + 3i)$:
$$b^2 = (-1 + 3i)^2$$
$$= (-1)^2 + 2(-1)(3i) + (3i)^2$$

Simplify each term (remembering $(3i)^2 = 9i^2$):
$$= 1 - 6i + 9i^2$$

Substitute $i^2 = -1$:
$$= 1 - 6i + 9(-1)$$
$$= 1 - 6i - 9$$

Combine the real parts:
$$\mathbf{= -8 - 6i}$$

---

### 4. Find $2c - a$

Multiply $c$ by 2, then subtract $a$:
$$2c - a = 2(2 - i) - (3 + 2i)$$

Distribute the constants:
$$= 4 - 2i - 3 - 2i$$

Combine the real parts $(4 - 3)$ and the imaginary parts $(-2i - 2i)$:
$$= (4 - 3) + i(-2 - 2)$$
$$\mathbf{= 1 - 4i}$$

---

### Summary of Results:
1. $a + b - c =$ **$6i$**
2. $b \cdot c =$ **$1 + 7i$**
3. $b^2 =$ **$-8 - 6i$**
4. $2c - a =$ **$1 - 4i$**
