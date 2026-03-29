#!/data/data/com.termux/files/usr/bin/bash

# Kill any existing server on 8080
fuser -k 8080/tcp 2>/dev/null

echo "Starting Gudiya AI App..."
echo "Open this link in your phone's browser: http://localhost:8080"
echo "Then click 'Add to Home Screen' to install it as an app."

cd /data/data/com.termux/files/home/gudiya_v2
python server.py
