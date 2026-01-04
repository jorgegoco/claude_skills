---
name: generate-report
description: Generates comprehensive weekly weather reports for Spain using Open-Meteo's free weather API (no API key or registration required). Use when creating weather reports, climate summaries, or meteorological presentations for Spanish cities.
allowed-tools: Read, Write, Bash, Glob, Grep
---

# Spain Weekly Weather Report Generator

Generates professional weekly weather reports for Spain using **100% FREE** real-time data from Open-Meteo API.

## ⭐ Key Feature: Completely Free!

**No API key required!** No registration, no credit card, no sign-up. Just run the scripts and get weather data instantly.

We use **[Open-Meteo](https://open-meteo.com)** - a truly free, open-source weather API that:
- Requires NO API key
- Requires NO registration
- Has NO credit card requirement
- Allows 10,000 requests per day (free tier)
- Provides high-quality data from national weather services

## Overview

This skill fetches current weather and forecast data for 8 major Spanish cities, analyzes meteorological trends, and compiles the information into a professional PDF presentation.

## Features

- **100% Free**: No API keys, no sign-ups, no hidden costs
- **8 Major Spanish Cities**: Madrid, Barcelona, Valencia, Seville, Bilbao, Málaga, Zaragoza, Alicante
- **7-Day Forecasts**: Daily high/low, precipitation, wind, weather conditions
- **Regional Analysis**: Northern, Mediterranean, Central, Southern Spain
- **Professional PDF Output**: Modern orange/white template design
- **Smart Caching**: Reduces API calls, improves performance
- **Zero Configuration**: Works out of the box

## Prerequisites

### Python Dependencies Only

```bash
pip install requests reportlab pillow
```

That's it! No API keys to configure.

## Usage

### Quick Start

**Using Claude Code (Recommended):**
```
Generate a weekly weather report for Spain
```

**Using Scripts Directly:**
```bash
# Fetch weather data (no API key needed!)
python .claude/skills/generate-report/scripts/fetch_weather.py

# Generate PDF report
python .claude/skills/generate-report/scripts/generate_pdf.py
```

### Customization

**Specific cities only:**
```bash
python scripts/fetch_weather.py --cities "Madrid,Barcelona,Valencia"
python scripts/generate_pdf.py
```

**Custom output:**
```bash
python scripts/fetch_weather.py --output my_data.json
python scripts/generate_pdf.py --data my_data.json --output my_report.pdf
```

## Report Structure

Generated reports include:

1. **Cover Page** - Title, date, branding
2. **Executive Summary** - Overall weather trends across Spain
3. **Regional Overview** - Climate breakdown by region
4. **City-by-City Reports** - Detailed 7-day forecasts (8 pages)
5. **Comparison Table** - Current conditions across all cities
6. **Weekly Outlook** - Aggregate statistics and trends

## Weather Data Included

For each city:
- Current temperature (actual and feels-like)
- High/low temperatures
- Weather conditions (clear, cloudy, rain, snow, etc.)
- Precipitation amounts and probability
- Wind speed and direction
- Humidity and pressure
- Cloud coverage
- 7-day daily forecast

## Cities Covered

| City | Region | Description |
|------|--------|-------------|
| Madrid | Central | Capital city |
| Barcelona | Mediterranean | Catalonia's capital |
| Valencia | Mediterranean | Eastern coast |
| Seville | Southern | Andalusian capital |
| Bilbao | Northern | Basque Country |
| Málaga | Southern | Costa del Sol |
| Zaragoza | Northeast | Aragón capital |
| Alicante | Mediterranean | Tourist destination |

## Output Files

- `spain_weather_report_YYYY-MM-DD.pdf` - Professional PDF presentation
- `weather_data_YYYY-MM-DD.json` - Raw weather data (JSON)

## Caching

Weather data is cached for 30 minutes in `.claude/skills/generate-report/cache/` to:
- Improve performance
- Reduce unnecessary API calls
- Provide offline capability (for cached data)

Clear cache if needed:
```bash
rm -rf .claude/skills/generate-report/cache/*
```

## Troubleshooting

### "ModuleNotFoundError"
```bash
pip install requests reportlab pillow
```

### "API Request Failed"
- Check internet connection
- Verify Open-Meteo service status at https://open-meteo.com
- Cache may be used if API is unavailable

### "Permission Denied"
```bash
chmod +x .claude/skills/generate-report/scripts/*.py
```

## Scheduled Automation

Generate reports automatically with cron:

```bash
# Edit crontab
crontab -e

# Add entry for Monday 8 AM
0 8 * * 1 cd /path/to/claude_skills && python .claude/skills/generate-report/scripts/fetch_weather.py && python .claude/skills/generate-report/scripts/generate_pdf.py
```

## Configuration

Customize cities in [config.json](config.json):

```json
{
  "cities": [
    {"name": "Granada", "lat": 37.1773, "lon": -3.5986, "region": "Southern"}
  ]
}
```

## Data Source

**Open-Meteo API**: https://open-meteo.com

- Open-source weather API
- Free for non-commercial use
- No registration required
- Data from national weather services
- Up to 10,000 requests/day (free tier)
- Licensed under CC BY 4.0

## Examples

### Example 1: Generate Full Report
```
User: "Generate a weekly weather report for Spain"

Claude will:
1. Run fetch_weather.py to get data from Open-Meteo
2. Process 8 Spanish cities
3. Generate PDF with generate_pdf.py
4. Save spain_weather_report_2025-01-04.pdf
```

### Example 2: Specific Cities
```
User: "Create a weather report for Madrid and Barcelona only"

Claude will:
1. Filter to requested cities
2. Fetch their weather data
3. Generate focused PDF report
```

## Advanced Features

- **No rate limiting concerns**: 10,000 requests/day is plenty
- **Automatic retry logic**: Handles network issues gracefully
- **WMO weather codes**: Standard international weather codes
- **Multi-region support**: Easy to add new cities
- **Timezone aware**: Uses Europe/Madrid timezone

## Resources

- **Open-Meteo API**: https://open-meteo.com
- **API Documentation**: https://open-meteo.com/en/docs
- **GitHub**: https://github.com/open-meteo/open-meteo

## License

This skill uses publicly available weather data from Open-Meteo, licensed under CC BY 4.0.

---

**Last Updated**: January 2025
**Data Source**: Open-Meteo (https://open-meteo.com)
**Cost**: 100% Free Forever
