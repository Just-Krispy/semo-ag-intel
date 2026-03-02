#!/usr/bin/env python3
"""
Fetch commodity prices for SEMO Ag Intel Dashboard
Data sources: Yahoo Finance (free, no API key needed)
"""

import json
import urllib.request
import urllib.error
from datetime import datetime, timedelta

COMMODITIES = {
    'cotton': 'CT=F',      # Cotton futures
    'soybeans': 'ZS=F',    # Soybean futures  
    'corn': 'ZC=F'         # Corn futures
}

def fetch_yahoo_finance(symbol):
    """Fetch current price and historical data from Yahoo Finance"""
    try:
        # Get current quote
        url = f'https://query1.finance.yahoo.com/v8/finance/chart/{symbol}?interval=1d&range=7d'
        
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        
        req = urllib.request.Request(url, headers=headers)
        
        with urllib.request.urlopen(req, timeout=10) as response:
            data = json.loads(response.read().decode('utf-8'))
            
        result = data['chart']['result'][0]
        
        # Current price
        current_price = result['meta']['regularMarketPrice']
        
        # 7-day change calculation
        closes = result['indicators']['quote'][0]['close']
        closes = [c for c in closes if c is not None]  # Filter out None values
        
        if len(closes) >= 2:
            week_ago_price = closes[0]
            pct_change = ((current_price - week_ago_price) / week_ago_price) * 100
        else:
            pct_change = 0.0
            
        return {
            'price': round(current_price, 2),
            'change_7d': round(pct_change, 2),
            'trend': 'up' if pct_change > 0 else ('down' if pct_change < 0 else 'neutral')
        }
        
    except Exception as e:
        print(f"Error fetching {symbol}: {e}")
        return None

def get_outlook(commodity, change):
    """Generate outlook based on price trend"""
    if commodity == 'cotton':
        if change > 2:
            return "Strong demand"
        elif change < -2:
            return "Oversupply concerns"
        else:
            return "Stable markets"
            
    elif commodity == 'soybeans':
        if change > 2:
            return "Export strength"
        elif change < -2:
            return "Export concerns"
        else:
            return "Steady demand"
            
    elif commodity == 'corn':
        if change > 2:
            return "Ethanol demand up"
        elif change < -2:
            return "Weak exports"
        else:
            return "Stable"
    
    return "Normal trading"

def main():
    """Fetch all commodity data and save to JSON"""
    print("Fetching commodity data...")
    
    results = {
        'timestamp': datetime.now().isoformat(),
        'commodities': {}
    }
    
    for name, symbol in COMMODITIES.items():
        print(f"  {name.capitalize()}...")
        data = fetch_yahoo_finance(symbol)
        
        if data:
            data['outlook'] = get_outlook(name, data['change_7d'])
            results['commodities'][name] = data
        else:
            # Fallback demo data if fetch fails
            results['commodities'][name] = {
                'price': 0.0,
                'change_7d': 0.0,
                'trend': 'neutral',
                'outlook': 'Data unavailable'
            }
    
    # Save to JSON file
    output_file = 'data/commodities.json'
    
    # Create data directory if it doesn't exist
    import os
    os.makedirs('data', exist_ok=True)
    
    with open(output_file, 'w') as f:
        json.dump(results, f, indent=2)
    
    print(f"\nSaved to {output_file}")
    print(json.dumps(results, indent=2))

if __name__ == '__main__':
    main()
