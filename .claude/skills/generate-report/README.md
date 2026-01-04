# Spain Weekly Weather Report Generator

A Claude Code skill that generates comprehensive weekly weather reports for Spain using real-time data from OpenWeatherMap API.

## Overview

This skill automatically fetches weather data for major Spanish cities and generates a professional PDF presentation with:

- Current weather conditions for 8 major cities
- 7-day forecasts with detailed breakdowns
- Regional analysis (Northern, Mediterranean, Central, Southern Spain)
- Temperature trends and comparisons
- Precipitation and wind data
- Professional PDF report using a modern template

## Quick Start

### 1. Install Dependencies

```bash
pip install -r .claude/skills/generate-report/requirements.txt
```

### 2. Get OpenWeatherMap API Key

1. Sign up at [OpenWeatherMap](https://openweathermap.org/api)
2. Get your free API key from your account dashboard
3. Free tier includes 60 calls/minute and 1,000,000 calls/month

### 3. Configure API Key

**Option A: Environment Variable**
```bash
export OPENWEATHERMAP_API_KEY="your_api_key_here"
```

**Option B: .env File**
```bash
cd .claude/skills/generate-report
cp .env.example .env
# Edit .env and add your API key
```

### 4. Generate Your First Report

**Using Claude Code:**
Simply ask Claude:
```
Generate a weekly weather report for Spain
```

**Using Scripts Directly:**
```bash
# Fetch weather data
python .claude/skills/generate-report/scripts/fetch_weather.py

# Generate PDF report
python .claude/skills/generate-report/scripts/generate_pdf.py
```

## Features

### Cities Covered

The report includes these major Spanish cities:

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

### Report Sections

1. **Cover Page** - Title, date, and branding
2. **Executive Summary** - Overall weather trends across Spain
3. **Regional Overview** - Climate by region
4. **City-by-City Reports** - Detailed 7-day forecasts
5. **Comparison Table** - Current conditions across all cities
6. **Weekly Outlook** - Aggregate statistics and trends

### Weather Data Included

For each city:
- Current temperature (actual and feels-like)
- High/low temperatures
- Weather conditions (clear, cloudy, rain, etc.)
- Precipitation amounts
- Wind speed and direction
- Humidity percentage
- Atmospheric pressure
- Cloud coverage
- Sunrise/sunset times

## Usage Examples

### Example 1: Full Report
```bash
# Ask Claude
"Generate this week's weather report for Spain"

# Or run manually
python scripts/fetch_weather.py
python scripts/generate_pdf.py
```

### Example 2: Specific Cities Only
```bash
python scripts/fetch_weather.py --cities "Madrid,Barcelona,Valencia"
python scripts/generate_pdf.py
```

### Example 3: Custom Output Path
```bash
python scripts/fetch_weather.py --output data/weather.json
python scripts/generate_pdf.py --data data/weather.json --output reports/spain_report.pdf
```

## File Structure

```
.claude/skills/generate-report/
├── SKILL.md              # Skill definition and documentation
├── README.md             # This file
├── config.json           # Configuration for cities and settings
├── requirements.txt      # Python dependencies
├── .env.example         # Example environment variables
├── scripts/
│   ├── fetch_weather.py # Weather data fetching script
│   └── generate_pdf.py  # PDF report generator
└── cache/               # Cached weather data (auto-created)
```

## Configuration

### config.json

Customize cities, API settings, and output formats:

```json
{
  "cities": [
    {"name": "Madrid", "lat": 40.4168, "lon": -3.7038, "region": "Central"}
  ],
  "api": {
    "units": "metric",
    "language": "en"
  },
  "report": {
    "forecast_days": 7,
    "cache_duration_minutes": 30
  }
}
```

## Caching

Weather data is cached for 30 minutes to:
- Reduce API calls
- Improve performance
- Stay within rate limits

Cache files are stored in `.claude/skills/generate-report/cache/` and automatically managed.

## Troubleshooting

### "API Key Not Found"

**Problem:** Environment variable not set

**Solution:**
```bash
export OPENWEATHERMAP_API_KEY="your_key_here"
# Or create .env file
```

### "API Request Failed"

**Problem:** Network issues or invalid API key

**Solutions:**
- Check internet connection
- Verify API key is correct
- Check OpenWeatherMap service status
- Ensure you haven't exceeded API quota

### "ModuleNotFoundError"

**Problem:** Missing Python dependencies

**Solution:**
```bash
pip install -r .claude/skills/generate-report/requirements.txt
```

### "Template Not Found"

**Problem:** PDF template file missing

**Solution:**
Ensure the template exists at:
```
.tmp/Orange White Modern Bold Company Annual Report Presentation.pdf
```

## Scheduled Reports

Generate reports automatically using cron:

```bash
# Edit crontab
crontab -e

# Add entry for Monday 8 AM
0 8 * * 1 cd /home/jorge/claude_skills && python .claude/skills/generate-report/scripts/fetch_weather.py && python .claude/skills/generate-report/scripts/generate_pdf.py
```

## Advanced Usage

### Custom Temperature Units

Edit `config.json` to use Fahrenheit:
```json
"api": {
  "units": "imperial"
}
```

### Additional Cities

Add more cities to `config.json`:
```json
{
  "name": "Granada",
  "lat": 37.1773,
  "lon": -3.5986,
  "region": "Southern"
}
```

### Different Languages

Change API language in `config.json`:
```json
"api": {
  "language": "es"
}
```

## API Rate Limits

**Free Tier:**
- 60 calls per minute
- 1,000,000 calls per month

**Script calls:** Each city requires 2 API calls (current + forecast)
- 8 cities = 16 API calls per report
- Well within free tier limits

## Output Files

Generated files:
```
spain_weather_report_2025-01-04.pdf    # PDF presentation
weather_data_2025-01-04.json           # Raw weather data
```

## Dependencies

- `requests` - HTTP requests to OpenWeatherMap API
- `python-dotenv` - Environment variable management
- `reportlab` - PDF generation
- `pillow` - Image processing (if needed)

See [requirements.txt](requirements.txt) for specific versions.

## Support

For issues or questions:
1. Check [SKILL.md](SKILL.md) for detailed documentation
2. Review [OpenWeatherMap API Docs](https://openweathermap.org/api)
3. Check Claude Code documentation

## License

This skill uses publicly available weather data from OpenWeatherMap.
Ensure compliance with [OpenWeatherMap's Terms of Service](https://openweathermap.org/terms).

## Credits

- Weather data: [OpenWeatherMap](https://openweathermap.org)
- PDF template: Orange White Modern Bold design
- Generated with: Claude Code

---

**Last Updated:** January 2025
