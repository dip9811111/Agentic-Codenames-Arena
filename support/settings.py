import os

from dotenv import load_dotenv

load_dotenv()

SERVER_PORT = int(os.environ.get("SERVER_PORT", 7860))

AVATAR_PATHS = [
    "assets/avatars/avatar1.png",
    "assets/avatars/avatar2.png",
    "assets/avatars/avatar3.png",
    "assets/avatars/avatar4.png",
    "assets/avatars/avatar5.png",
    "assets/avatars/avatar6.png",
    "assets/avatars/avatar7.png",
    "assets/avatars/avatar8.png",
]

os.makedirs("logs", exist_ok=True)
