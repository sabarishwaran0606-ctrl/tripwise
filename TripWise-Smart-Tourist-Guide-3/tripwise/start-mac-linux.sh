#!/bin/sh
# Start TripWise on http://localhost:8000  (Ctrl+C to stop)
cd "$(dirname "$0")"
URL="http://localhost:8000"
( sleep 1; (command -v open >/dev/null && open "$URL") || (command -v xdg-open >/dev/null && xdg-open "$URL") ) >/dev/null 2>&1 &
echo "TripWise running at $URL  (Ctrl+C to stop)"
python3 -m http.server 8000 || python -m http.server 8000
