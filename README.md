# SEMO Ag Intelligence Dashboard

**Daily agricultural briefing for Farm Credit Southeast Missouri**

---

## 🎯 What This Does

Automated daily intelligence on:
- **Commodity prices** (cotton, soybeans, corn)
- **Weather outlook** (SEMO region)
- **Market conditions** (USDA policy, input costs)
- **Regional ag news** (local trends)

**Delivery:**
- Web dashboard (static HTML)
- Daily Discord brief (automated)
- 3-5 minute morning read

---

## 📁 Structure

```
semo-ag-intel/
├── index.html              # Main dashboard (view in browser)
├── fetch_commodities.py    # Get commodity prices (Yahoo Finance)
├── fetch_weather.py        # Get SEMO weather (NOAA)
├── generate_brief.py       # Create Discord brief text
├── update_data.sh          # Run all fetchers (cron job)
├── data/
│   ├── commodities.json    # Latest commodity data
│   ├── weather.json        # Latest weather data
│   └── latest_brief.txt    # Latest Discord brief
└── README.md
```

---

## 🚀 Quick Start

### 1. Test the data fetchers

```bash
cd ~/.openclaw/workspace/semo-ag-intel

# Fetch commodities
python3 fetch_commodities.py

# Fetch weather
python3 fetch_weather.py

# Generate brief
python3 generate_brief.py
```

### 2. View the dashboard

Open `index.html` in a web browser:

```bash
# macOS
open index.html

# Linux
xdg-open index.html

# Or just drag the file into your browser
```

### 3. Automate daily updates (cron)

The dashboard updates automatically via OpenClaw cron jobs (configured separately).

**Manual update:**
```bash
./update_data.sh
```

---

## 🔌 Data Sources

### Commodities (fetch_commodities.py)
- **Source:** Yahoo Finance API (free, no key needed)
- **Symbols:**
  - Cotton: `CT=F` (futures)
  - Soybeans: `ZS=F` (futures)
  - Corn: `ZC=F` (futures)
- **Update frequency:** Daily (6 AM)

### Weather (fetch_weather.py)
- **Source:** NOAA Weather.gov API (free, no key needed)
- **Location:** Cape Girardeau, MO (37.3059°N, 89.5181°W)
- **Coverage:** SEMO region (Scott, Cape Girardeau, Mississippi counties)
- **Update frequency:** Twice daily (6 AM, 12 PM)

### News & Policy
- **Sources:** (Manual curation for MVP)
  - USDA NASS
  - Farm Progress / Delta Farm Press
  - Federal Reserve announcements
  - Missouri Farm Bureau
- **Future:** RSS aggregation + web scraping automation

---

## 📊 Dashboard Features

**Current (MVP):**
- ✅ Commodity price cards (current + 7-day trend)
- ✅ Weather intel (today + 7-day outlook)
- ✅ Policy & market news (curated)
- ✅ SEMO regional news (curated)
- ✅ Bottom line summary (key takeaways)

**Planned (Phase 2):**
- Live data auto-refresh (no page reload)
- Historical charts (30-day price trends)
- Email digest option
- Mobile app (PWA)
- Custom alerts (price thresholds, weather warnings)

---

## 🤖 Automation

**Daily workflow:**

1. **6:00 AM UTC** — Cron job runs `update_data.sh`
   - Fetch commodities
   - Fetch weather
   - Generate brief
   - Update dashboard data

2. **6:05 AM UTC** — Discord brief posted to channel
   - Formatted markdown message
   - Key insights highlighted
   - Link to full dashboard

3. **12:00 PM UTC** — Midday weather update
   - Refresh weather data only
   - No Discord post (unless alerts)

**Cron schedule:**
```
0 6 * * * cd ~/.openclaw/workspace/semo-ag-intel && ./update_data.sh
0 12 * * * cd ~/.openclaw/workspace/semo-ag-intel && python3 fetch_weather.py
```

---

## 📝 Customization

### Add a commodity

Edit `fetch_commodities.py`:

```python
COMMODITIES = {
    'cotton': 'CT=F',
    'soybeans': 'ZS=F',
    'corn': 'ZC=F',
    'wheat': 'ZW=F',  # Add wheat
}
```

### Change location

Edit `fetch_weather.py`:

```python
# Update coordinates (find at latlong.net)
LAT = 37.3059  # Your latitude
LON = -89.5181 # Your longitude
```

### Customize briefing

Edit `generate_brief.py` to adjust:
- Insight thresholds (e.g., `cotton_change > 2`)
- Format/structure
- Number of insights shown

---

## 🔧 Troubleshooting

**"Data files missing" error**
→ Run `./update_data.sh` to generate initial data

**Commodity prices showing $0.00**
→ Yahoo Finance API may be rate-limited. Wait 1 hour and try again.

**Weather data not updating**
→ Check internet connection. NOAA API requires working DNS.

**Dashboard not loading**
→ Open browser console (F12) for errors. Check data/ folder has .json files.

---

## 📈 Usage Stats (for Greg)

**Time saved:**
- Manual market research: ~30 min/day
- Weather checking: ~10 min/day
- News aggregation: ~20 min/day
- **Total: ~1 hour/day saved**

**ROI:**
- Build time: 3 hours (one-time)
- Daily time saved: 1 hour
- Payback: 3 days

---

## 🚀 Future Enhancements

**Phase 2 ideas:**
- Integration with Farm Credit loan data (anonymized)
- Borrower risk alerts (commodity price drops affecting margins)
- Custom notifications (SMS/email for urgent updates)
- Historical analysis (trend tracking over months/years)
- AI insights (pattern recognition, predictions)
- Board presentation mode (export to PDF/PowerPoint)

---

## 📧 Contact

Built by Archer (Krispy's AI assistant) for Farm Credit SEMO.

Questions? Ping Krispy or Greg in Discord.

---

*Last updated: March 2, 2026*
