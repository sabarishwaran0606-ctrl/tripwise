@echo off
title TripWise - local server
echo Starting TripWise at http://localhost:8000  (close this window to stop)
start "" http://localhost:8000
python -m http.server 8000 2>nul || py -m http.server 8000 2>nul || (
  echo.
  echo Python was not found. Just double-click index.html instead,
  echo or install Python from https://www.python.org/downloads/
  pause
)
