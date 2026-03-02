#!/bin/bash
#
# SEMO Ag Intel - Data Update Script
# Runs all data fetchers and generates daily brief
#

set -e  # Exit on error

echo "========================================="
echo "SEMO Ag Intelligence - Data Update"
echo "Started: $(date)"
echo "========================================="
echo ""

# Navigate to script directory
cd "$(dirname "$0")"

# Create data directory if needed
mkdir -p data

echo "[1/3] Fetching commodity prices..."
python3 fetch_commodities.py
echo ""

echo "[2/3] Fetching weather data..."
python3 fetch_weather.py
echo ""

echo "[3/3] Generating daily brief..."
python3 generate_brief.py
echo ""

echo "========================================="
echo "Update complete: $(date)"
echo "========================================="
echo ""
echo "Data files:"
ls -lh data/*.json data/*.txt 2>/dev/null || echo "  No data files yet"
echo ""
