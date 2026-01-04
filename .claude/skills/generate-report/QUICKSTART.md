# Quick Start - Spain Weather Report (2 Minutes!)

Generate your first Spain weather report in under 2 minutes. **No API key required!**

## ⭐ What Makes This Special?

**Truly 100% FREE** - No API key, no registration, no credit card, ever!

We use [Open-Meteo](https://open-meteo.com), an open-source weather API that requires absolutely no sign-up.

## Step 1: Install Dependencies (1 minute)

```bash
pip install requests reportlab pillow
```

## Step 2: Generate Report (30 seconds)

**Option A: Ask Claude (Easiest)**
```
Generate a weekly weather report for Spain
```

**Option B: Run scripts directly**
```bash
# Fetch weather data (no API key needed!)
python .claude/skills/generate-report/scripts/fetch_weather.py

# Generate PDF
python .claude/skills/generate-report/scripts/generate_pdf.py
```

## Done!

Your report is ready: `spain_weather_report_YYYY-MM-DD.pdf`

## What You Get

- **8 Spanish Cities**: Madrid, Barcelona, Valencia, Seville, Bilbao, Málaga, Zaragoza, Alicante
- **7-Day Forecasts**: Temperature, precipitation, wind, conditions
- **Professional PDF**: Multi-page presentation with charts
- **Regional Analysis**: Northern, Mediterranean, Central, Southern Spain

## Customize

### Specific cities only:
```bash
python scripts/fetch_weather.py --cities "Madrid,Barcelona"
python scripts/generate_pdf.py
```

### Add more cities:
Edit [config.json](config.json) and add coordinates.

## Troubleshooting

**"ModuleNotFoundError"**
```bash
pip install requests reportlab pillow
```

**"Connection Error"**
- Check internet connection
- Data might be cached and still work!

## No API Key? Really?

YES! Open-Meteo is completely free and requires no registration:
- ✓ No API key
- ✓ No sign-up
- ✓ No credit card
- ✓ 10,000 requests/day (way more than needed!)
- ✓ Open-source
- ✓ Free forever

## Next Steps

- Check the full [README.md](README.md) for advanced features
- Schedule automatic reports with cron
- Customize cities in [config.json](config.json)

---

**Ready?** Just run:
```bash
pip install requests reportlab pillow
python .claude/skills/generate-report/scripts/fetch_weather.py
python .claude/skills/generate-report/scripts/generate_pdf.py
```

Or ask me: **"Generate a weekly weather report for Spain"**
