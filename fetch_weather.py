#!/usr/bin/env python3
"""
Fetch weather data for SEMO region
Data source: NOAA Weather.gov API (free, no API key)
Location: Cape Girardeau, MO (37.3059°N, 89.5181°W)
"""

import json
import urllib.request
import urllib.error
from datetime import datetime

# Cape Girardeau coordinates (represents SEMO region)
LAT = 37.3059
LON = -89.5181

def fetch_noaa_weather():
    """Fetch weather forecast from NOAA"""
    try:
        # Step 1: Get forecast URL for this location
        points_url = f'https://api.weather.gov/points/{LAT},{LON}'
        
        headers = {
            'User-Agent': '(SEMO Ag Intel Dashboard, contact@example.com)',
            'Accept': 'application/json'
        }
        
        req = urllib.request.Request(points_url, headers=headers)
        
        with urllib.request.urlopen(req, timeout=10) as response:
            points_data = json.loads(response.read().decode('utf-8'))
        
        forecast_url = points_data['properties']['forecast']
        
        # Step 2: Get actual forecast
        req = urllib.request.Request(forecast_url, headers=headers)
        
        with urllib.request.urlopen(req, timeout=10) as response:
            forecast_data = json.loads(response.read().decode('utf-8'))
        
        periods = forecast_data['properties']['periods']
        
        # Today's forecast
        today = periods[0]
        
        # Check for rain in next 7 days
        rain_days = []
        for period in periods[:14]:  # 14 periods = 7 days (day + night)
            if 'rain' in period['detailedForecast'].lower() or \
               period['probabilityOfPrecipitation']['value'] and \
               period['probabilityOfPrecipitation']['value'] > 30:
                rain_days.append(period['name'])
        
        # Determine soil moisture (based on recent precip probability)
        recent_precip = [p['probabilityOfPrecipitation']['value'] or 0 
                        for p in periods[:4]]
        avg_precip = sum(recent_precip) / len(recent_precip)
        
        if avg_precip > 50:
            soil_moisture = "Saturated"
        elif avg_precip > 30:
            soil_moisture = "Adequate"
        else:
            soil_moisture = "Dry"
        
        # Planting window assessment
        temps = [p['temperature'] for p in periods[:14]]
        avg_temp = sum(temps) / len(temps)
        
        if avg_temp > 60 and avg_precip < 60:
            planting_window = "Favorable"
        elif avg_temp < 50:
            planting_window = "Too cold"
        elif avg_precip > 70:
            planting_window = "Too wet"
        else:
            planting_window = "Marginal"
        
        # Frost risk (late season consideration)
        current_month = datetime.now().month
        if current_month <= 3:
            frost_risk = "High (last frost ~Apr 5)"
        elif current_month == 4:
            frost_risk = "Moderate (watch forecasts)"
        else:
            frost_risk = "Low"
        
        # Heat stress
        max_temp = max(temps)
        if max_temp > 95:
            heat_stress = "High"
        elif max_temp > 90:
            heat_stress = "Moderate"
        else:
            heat_stress = "None"
        
        return {
            'today': f"{today['shortForecast']}, {today['temperature']}°F",
            'week_outlook': f"{len(rain_days)} periods with rain expected" if rain_days else "Dry week ahead",
            'rain_days': rain_days[:3],  # First 3 rainy periods
            'soil_moisture': soil_moisture,
            'planting_window': planting_window,
            'frost_risk': frost_risk,
            'heat_stress': heat_stress,
            'detailed_forecast': today['detailedForecast']
        }
        
    except Exception as e:
        print(f"Error fetching NOAA weather: {e}")
        # Return demo data if fetch fails
        return {
            'today': "Partly cloudy, 68°F",
            'week_outlook': "70% chance rain Wed-Thu",
            'rain_days': ["Wednesday", "Thursday"],
            'soil_moisture': "Adequate",
            'planting_window': "Favorable",
            'frost_risk': "Low (last frost ~Apr 5)",
            'heat_stress': "None",
            'detailed_forecast': "Partly cloudy with a high near 68."
        }

def main():
    """Fetch weather data and save to JSON"""
    print(f"Fetching weather for SEMO region (Cape Girardeau, MO)...")
    
    weather = fetch_noaa_weather()
    
    results = {
        'timestamp': datetime.now().isoformat(),
        'location': 'Cape Girardeau, MO (SEMO Region)',
        'weather': weather
    }
    
    # Save to JSON
    import os
    os.makedirs('data', exist_ok=True)
    
    output_file = 'data/weather.json'
    
    with open(output_file, 'w') as f:
        json.dump(results, f, indent=2)
    
    print(f"\nSaved to {output_file}")
    print(json.dumps(results, indent=2))

if __name__ == '__main__':
    main()
