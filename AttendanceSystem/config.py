"""
=========================================
Face Recognition Attendance System
Configuration File
=========================================
"""

# ==========================
# Database Configuration
# ==========================

DB_HOST = "localhost"
DB_PORT = 3306
DB_NAME = "attendance_system"
DB_USER = "root"
DB_PASSWORD = "LeangKimhour168$"          # Change if your MySQL has a password

# ==========================
# Arduino Configuration
# ==========================

ARDUINO_PORT = "COM5"      # Change to your Arduino COM port
BAUD_RATE = 9600

# ==========================
# Camera Configuration
# ==========================

CAMERA_INDEX = 0           # 0 = default webcam
FRAME_WIDTH = 640
FRAME_HEIGHT = 480

# ==========================
# Face Recognition Settings
# ==========================

# Lower = more strict
# Recommended: 0.45 - 0.60
TOLERANCE = 0.50

# Resize frame before recognition
# Smaller = Faster
FRAME_SCALE = 0.25

# ==========================
# Image Folders
# ==========================

IMAGE_FOLDER = "images"
UNKNOWN_FOLDER = "unknown"

# ==========================
# Encoding File
# ==========================

ENCODING_FILE = "encodings.pkl"

# ==========================
# Attendance Settings
# ==========================

ALLOW_ONE_ATTENDANCE_PER_DAY = True

# ==========================
# Telegram Bot
# ==========================

BOT_TOKEN = "8945245782:AAGnXSY__LwxxUi6I-KDTpPi5EePeArbZVo"

CHAT_ID = "1271455652"

# ==========================
# Unknown Face Snapshot
# ==========================

SAVE_UNKNOWN_FACE = True

# ==========================
# Display Settings
# ==========================

WINDOW_NAME = "Face Recognition Attendance System"

SHOW_FPS = True

SHOW_NAME = True

SHOW_STATUS = True

# ==========================
# Colors (BGR)
# ==========================

GREEN = (0,255,0)
RED = (0,0,255)
BLUE = (255,0,0)
WHITE = (255,255,255)
BLACK = (0,0,0)

# ==========================
# Logging
# ==========================

ENABLE_LOG = True
LOG_FILE = "attendance.log"