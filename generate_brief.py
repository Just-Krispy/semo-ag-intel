#!/usr/bin/env python3
"""
Generate daily SEMO Ag Intel briefing for Discord
Reads from data/commodities.json and data/weather.json
"""

import json
import os
from datetime import datetime

def load_json(filename):
    """Load JSON data file"""
    try:
        with open(filename, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Warning: {filename} not found")
        return None

def format_trend_emoji(trend):
    """Convert trend to emoji"""
    if trend == 'up':
        return '📈'
    elif trend == 'down':
        return '📉'
    else:
        return '➡️'

def format_price_change(change):
    """Format price change with sign"""
    if change > 0:
        return f"+{change}%"
    else:
        return f"{change}%"

def generate_brief():
    """Generate the daily briefing text"""
    
    # Load data
    commodities_data = load_json('data/commodities.json')
    weather_data = load_json('data/weather.json')
    
    if not commodities_data or not weather_data:
        return "⚠️ **SEMO Ag Intel - Data Error**\n\nUnable to generate briefing. Data files missing."
    
    # Build the briefing
    lines = []
    
    # Header
    lines.append("🌾 **SEMO Ag Intelligence - Daily Brief**")
    lines.append(f"*{datetime.now().strftime('%A, %B %d, %Y')}*")
    lines.append("")
    
    # === Commodity Watch ===
    lines.append("**📊 COMMODITY WATCH**")
    lines.append("")
    
    comms = commodities_data['commodities']
    
    for name in ['cotton', 'soybeans', 'corn']:
        if name in comms:
            c = comms[name]
            emoji = format_trend_emoji(c['trend'])
            change_str = format_price_change(c['change_7d'])
            
            # Format price based on commodity
            if name == 'cotton':
                price_str = f"${c['price']}/lb"
            else:  # soybeans, corn
                price_str = f"${c['price']}/bu"
            
            lines.append(f"{emoji} **{name.capitalize()}:** {price_str} ({change_str} 7d) — {c['outlook']}")
    
    lines.append("")
    
    # === Weather Intel ===
    lines.append("**☀️ WEATHER INTEL**")
    lines.append("")
    
    w = weather_data['weather']
    
    lines.append(f"• **Today:** {w['today']}")
    lines.append(f"• **Outlook:** {w['week_outlook']}")
    lines.append(f"• **Planting Window:** {w['planting_window']}")
    lines.append(f"• **Soil Moisture:** {w['soil_moisture']}")
    
    lines.append("")
    
    # === Bottom Line ===
    lines.append("**🎯 BOTTOM LINE**")
    lines.append("")
    
    # Generate insights based on data
    insights = []
    
    # Commodity insights
    cotton_change = comms.get('cotton', {}).get('change_7d', 0)
    if cotton_change > 2:
        insights.append(f"✅ **Cotton strength:** Up {cotton_change}% — positive for Scott County growers")
    elif cotton_change < -2:
        insights.append(f"⚠️ **Cotton pressure:** Down {cotton_change}% — margins tightening")
    
    soy_change = comms.get('soybeans', {}).get('change_7d', 0)
    if soy_change > 2:
        insights.append(f"✅ **Soybean rally:** Up {soy_change}% — export demand strong")
    elif soy_change < -2:
        insights.append(f"⚠️ **Soybean weakness:** Down {soy_change}% — monitor closely")
    
    # Weather insights
    if w['planting_window'] == 'Favorable':
        insights.append("🌱 **Planting window open:** Favorable conditions for field work")
    elif w['planting_window'] == 'Too wet':
        insights.append("⚠️ **Field access limited:** Wet conditions delaying spring operations")
    
    if w['soil_moisture'] == 'Saturated':
        insights.append("💧 **Excess moisture:** Consider drainage improvements, delay planting")
    elif w['soil_moisture'] == 'Dry':
        insights.append("☀️ **Dry conditions:** Irrigation planning may be needed")
    
    # If no specific insights, add a general one
    if not insights:
        insights.append("📈 **Markets steady:** No major alerts for SEMO borrowers today")
    
    for insight in insights[:4]:  # Max 4 insights
        lines.append(f"• {insight}")
    
    lines.append("")
    lines.append("---")
    lines.append("*Dashboard: https://just-krispy.github.io/semo-ag-intel*")
    
    return "\n".join(lines)

def main():
    """Generate and print the brief"""
    brief = generate_brief()
    print(brief)
    
    # Save to file for reference
    os.makedirs('data', exist_ok=True)
    
    with open('data/latest_brief.txt', 'w') as f:
        f.write(brief)
    
    print("\n\n[Brief saved to data/latest_brief.txt]")

if __name__ == '__main__':
    main()
