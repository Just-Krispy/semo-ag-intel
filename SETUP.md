# SEMO Ag Intel - Setup Guide

**Quick setup instructions for running the dashboard locally + automating daily briefs.**

---

## ✅ Prerequisites

- Python 3.7+ (already installed)
- Internet connection (for API calls)
- OpenClaw gateway running (for Discord automation)

---

## 🚀 One-Time Setup

### 1. Make scripts executable

```bash
cd ~/.openclaw/workspace/semo-ag-intel
chmod +x update_data.sh
```

### 2. Test data fetchers

```bash
# Test commodity fetcher
python3 fetch_commodities.py

# Test weather fetcher
python3 fetch_weather.py

# Test brief generator
python3 generate_brief.py
```

You should see JSON output and new files in `data/` directory.

### 3. Test the full update

```bash
./update_data.sh
```

This runs all three fetchers in sequence.

### 4. View the dashboard

```bash
# Open in browser (macOS)
open index.html

# Or Linux
xdg-open index.html
```

---

## 🤖 Automation Setup (Discord Daily Brief)

### Option A: OpenClaw Cron (Recommended)

Use OpenClaw's built-in cron scheduler to post daily briefs to Discord.

**Create cron job:**

```javascript
// Run this in the OpenClaw session:
// (Archer will set this up via the cron tool)

{
  "name": "SEMO Ag Daily Brief",
  "schedule": {
    "kind": "cron",
    "expr": "0 6 * * *",    // 6:00 AM UTC daily
    "tz": "America/Chicago"  // SEMO timezone
  },
  "payload": {
    "kind": "agentTurn",
    "message": "Run the SEMO Ag Intel data update and post the daily brief to Discord channel #g",
    "timeoutSeconds": 300
  },
  "delivery": {
    "mode": "announce",
    "channel": "discord",
    "to": "#g"
  },
  "sessionTarget": "isolated",
  "enabled": true
}
```

**What this does:**
- Runs every day at 6 AM Central Time
- Updates commodity + weather data
- Generates brief text
- Posts to Discord channel #g
- Greg sees it when he wakes up

### Option B: System Cron (Fallback)

If OpenClaw cron isn't available, use system cron:

```bash
# Edit crontab
crontab -e

# Add this line (adjust path if needed):
0 6 * * * cd ~/.openclaw/workspace/semo-ag-intel && ./update_data.sh && cat data/latest_brief.txt
```

**Note:** System cron won't auto-post to Discord. You'll need to manually copy the brief text.

---

## 📊 Dashboard Deployment (Optional)

To make the dashboard accessible via web browser (not just local file):

### Option 1: GitHub Pages (Free)

```bash
cd ~/.openclaw/workspace/semo-ag-intel

# Initialize git repo
git init
git add .
git commit -m "Initial SEMO Ag Intel dashboard"

# Create GitHub repo (via gh CLI or web UI)
gh repo create semo-ag-intel --public --source=. --remote=origin --push

# Enable GitHub Pages
gh repo edit --enable-pages --pages-branch main
```

Dashboard will be live at:
`https://[username].github.io/semo-ag-intel/`

### Option 2: Local Server (For Testing)

```bash
cd ~/.openclaw/workspace/semo-ag-intel
python3 -m http.server 8080
```

Then visit: `http://localhost:8080`

---

## 🔄 Daily Workflow

**Automated (once cron is set up):**
1. 6:00 AM — Data fetchers run automatically
2. 6:05 AM — Brief posted to Discord
3. Greg sees it in #g channel

**Manual (if testing):**
```bash
cd ~/.openclaw/workspace/semo-ag-intel
./update_data.sh
cat data/latest_brief.txt
```

Then copy/paste the brief text to Discord manually.

---

## 🛠️ Customization

### Change update time

Edit the cron expression:
- `0 6 * * *` = 6:00 AM daily
- `0 7 * * 1-5` = 7:00 AM weekdays only
- `0 6,18 * * *` = 6:00 AM and 6:00 PM daily

### Add more commodities

Edit `fetch_commodities.py`:

```python
COMMODITIES = {
    'cotton': 'CT=F',
    'soybeans': 'ZS=F',
    'corn': 'ZC=F',
    'wheat': 'ZW=F',      # Add this
    'rice': 'RR=F',       # Or this
}
```

Then update `generate_brief.py` to include the new commodities in the output.

### Change weather location

Edit `fetch_weather.py`:

```python
LAT = 37.3059  # Cape Girardeau (SEMO)
LON = -89.5181

# To change location, get coordinates from latlong.net
# Example: St. Louis
LAT = 38.6270
LON = -90.1994
```

---

## 🐛 Troubleshooting

### "Permission denied" when running update_data.sh

```bash
chmod +x update_data.sh
```

### "Module not found" errors

Python 3 is required. Check version:

```bash
python3 --version
```

Should be 3.7 or higher.

### Yahoo Finance returning errors

Yahoo Finance API can be rate-limited. If you get errors:
1. Wait 1 hour and try again
2. Or switch to a different data source (requires API key)

### Weather data not loading

NOAA Weather.gov API requires:
- Working internet connection
- DNS resolution
- Valid coordinates (US locations only)

### Dashboard shows old data

Clear browser cache (Ctrl+Shift+R / Cmd+Shift+R).

Or check that data files have recent timestamps:

```bash
ls -la data/
```

Files should have today's date/time.

---

## 📈 Next Steps

Once the MVP is running smoothly:

1. **Gather feedback from Greg**
   - What's most useful?
   - What's missing?
   - Any changes to format/timing?

2. **Add more data sources**
   - USDA NASS (crop reports)
   - Farm Bureau (land values)
   - Local news RSS feeds

3. **Enhance dashboard**
   - Historical price charts
   - Interactive filters
   - Export to PDF

4. **Custom alerts**
   - SMS notifications for price drops
   - Email digests
   - Slack integration

---

## 📞 Support

Questions? Ping:
- **Krispy** (developer)
- **Archer** (AI assistant, built this)
- **Greg** (end user, feedback welcome)

---

*Setup guide last updated: March 2, 2026*
