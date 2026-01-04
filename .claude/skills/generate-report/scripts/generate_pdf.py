#!/usr/bin/env python3
"""
Spain Weekly Weather Report - PDF Generator
Generates a professional PDF presentation using weather data and a template
"""

import os
import sys
import json
from datetime import datetime
from pathlib import Path
from typing import Dict, List

try:
    from reportlab.lib import colors
    from reportlab.lib.pagesizes import letter, A4
    from reportlab.lib.units import inch
    from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak, Image
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
    from reportlab.pdfgen import canvas
    from reportlab.graphics.shapes import Drawing
    from reportlab.graphics.charts.linecharts import HorizontalLineChart
    from reportlab.graphics.charts.barcharts import VerticalBarChart
    from reportlab.graphics.charts.legends import Legend
except ImportError:
    print("Error: reportlab is required. Install with: pip install reportlab")
    sys.exit(1)


class WeatherReportPDF:
    """Generate professional PDF weather report"""

    # Color scheme matching the orange/white template
    PRIMARY_COLOR = colors.HexColor('#FF8C00')  # Orange
    SECONDARY_COLOR = colors.HexColor('#333333')  # Dark gray
    ACCENT_COLOR = colors.HexColor('#FFD580')  # Light orange
    BACKGROUND_COLOR = colors.white

    def __init__(self, data: Dict, output_path: str):
        """Initialize PDF generator with weather data"""
        self.data = data
        self.output_path = output_path
        self.doc = SimpleDocTemplate(
            output_path,
            pagesize=A4,
            rightMargin=50,
            leftMargin=50,
            topMargin=50,
            bottomMargin=50,
        )
        self.styles = getSampleStyleSheet()
        self._setup_custom_styles()
        self.story = []

    def _setup_custom_styles(self):
        """Setup custom paragraph styles"""
        # Title style
        self.styles.add(ParagraphStyle(
            name='CustomTitle',
            parent=self.styles['Heading1'],
            fontSize=36,
            textColor=self.PRIMARY_COLOR,
            spaceAfter=30,
            alignment=TA_CENTER,
            fontName='Helvetica-Bold'
        ))

        # Subtitle style
        self.styles.add(ParagraphStyle(
            name='CustomSubtitle',
            parent=self.styles['Heading2'],
            fontSize=18,
            textColor=self.SECONDARY_COLOR,
            spaceAfter=20,
            alignment=TA_CENTER,
        ))

        # Section heading
        self.styles.add(ParagraphStyle(
            name='SectionHeading',
            parent=self.styles['Heading2'],
            fontSize=20,
            textColor=self.PRIMARY_COLOR,
            spaceAfter=15,
            spaceBefore=15,
            fontName='Helvetica-Bold'
        ))

        # City heading
        self.styles.add(ParagraphStyle(
            name='CityHeading',
            parent=self.styles['Heading3'],
            fontSize=16,
            textColor=self.SECONDARY_COLOR,
            spaceAfter=10,
            fontName='Helvetica-Bold'
        ))

    def _add_cover_page(self):
        """Create cover page"""
        # Title
        title = Paragraph("Spain Weekly<br/>Weather Report", self.styles['CustomTitle'])
        self.story.append(Spacer(1, 1.5*inch))
        self.story.append(title)
        self.story.append(Spacer(1, 0.3*inch))

        # Date range
        generated_date = datetime.fromisoformat(self.data['generated_at'])
        date_str = generated_date.strftime('%B %d, %Y')

        subtitle = Paragraph(
            f"Week of {date_str}",
            self.styles['CustomSubtitle']
        )
        self.story.append(subtitle)
        self.story.append(Spacer(1, 0.2*inch))

        # Tagline
        tagline = Paragraph(
            "Comprehensive weather analysis across Spain<br/>Powered by OpenWeatherMap",
            self.styles['Normal']
        )
        tagline.alignment = TA_CENTER
        self.story.append(tagline)

        self.story.append(PageBreak())

    def _add_summary_page(self):
        """Create executive summary page"""
        self.story.append(Paragraph("Executive Summary", self.styles['SectionHeading']))
        self.story.append(Spacer(1, 0.2*inch))

        # Calculate overall statistics
        all_temps = []
        all_conditions = []

        for city in self.data['cities']:
            all_temps.append(city['current']['temp'])
            all_conditions.append(city['current']['condition'])

        avg_temp = sum(all_temps) / len(all_temps) if all_temps else 0
        min_temp = min(all_temps) if all_temps else 0
        max_temp = max(all_temps) if all_temps else 0

        # Most common condition
        condition_counts = {}
        for cond in all_conditions:
            condition_counts[cond] = condition_counts.get(cond, 0) + 1
        most_common = max(condition_counts, key=condition_counts.get) if condition_counts else "N/A"

        summary_text = f"""
        This week's weather report covers {len(self.data['cities'])} major cities across Spain,
        providing current conditions and 7-day forecasts.
        <br/><br/>
        <b>Overall Conditions:</b><br/>
        • Average temperature across Spain: <b>{avg_temp:.1f}°C</b><br/>
        • Temperature range: <b>{min_temp:.1f}°C to {max_temp:.1f}°C</b><br/>
        • Most common condition: <b>{most_common}</b><br/>
        • Cities monitored: <b>{', '.join([c['name'] for c in self.data['cities']])}</b>
        """

        summary = Paragraph(summary_text, self.styles['Normal'])
        self.story.append(summary)
        self.story.append(Spacer(1, 0.3*inch))

        # Regional breakdown
        self.story.append(Paragraph("Regional Overview", self.styles['CityHeading']))

        regions = {}
        for city in self.data['cities']:
            region = city['region']
            if region not in regions:
                regions[region] = []
            regions[region].append(city)

        for region, cities in regions.items():
            avg_regional_temp = sum(c['current']['temp'] for c in cities) / len(cities)
            region_text = f"<b>{region} Spain:</b> {avg_regional_temp:.1f}°C average, {len(cities)} cities"
            self.story.append(Paragraph(region_text, self.styles['Normal']))
            self.story.append(Spacer(1, 0.1*inch))

        self.story.append(PageBreak())

    def _create_forecast_table(self, forecast: List[Dict]) -> Table:
        """Create a table for forecast data"""
        # Table header
        data = [['Date', 'High', 'Low', 'Condition', 'Precip.', 'Wind']]

        for day in forecast:
            date_obj = datetime.fromisoformat(day['date'])
            date_str = date_obj.strftime('%a, %b %d')

            row = [
                date_str,
                f"{day['temp_max']}°C",
                f"{day['temp_min']}°C",
                day['condition'],
                f"{day['precipitation_mm']}mm",
                f"{day['wind_speed_avg']}m/s"
            ]
            data.append(row)

        table = Table(data, colWidths=[1.5*inch, 0.8*inch, 0.8*inch, 1.2*inch, 0.8*inch, 0.8*inch])

        table.setStyle(TableStyle([
            # Header
            ('BACKGROUND', (0, 0), (-1, 0), self.PRIMARY_COLOR),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
            ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 10),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),

            # Body
            ('BACKGROUND', (0, 1), (-1, -1), colors.white),
            ('TEXTCOLOR', (0, 1), (-1, -1), self.SECONDARY_COLOR),
            ('ALIGN', (0, 1), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 1), (-1, -1), 9),
            ('GRID', (0, 0), (-1, -1), 1, colors.grey),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, self.ACCENT_COLOR]),
        ]))

        return table

    def _add_city_page(self, city: Dict):
        """Create page for individual city"""
        # City name and region
        city_title = f"{city['name']} - {city['region']} Spain"
        self.story.append(Paragraph(city_title, self.styles['SectionHeading']))
        self.story.append(Spacer(1, 0.2*inch))

        # Current conditions box
        current = city['current']
        current_text = f"""
        <b>Current Conditions:</b><br/>
        Temperature: <b>{current['temp']:.1f}°C</b> (Feels like {current['feels_like']:.1f}°C)<br/>
        Condition: <b>{current['description'].title()}</b><br/>
        Humidity: {current['humidity']}% |
        Wind: {current['wind_speed']:.1f} m/s |
        Pressure: {current['pressure']} hPa<br/>
        Cloud Coverage: {current['clouds']}%
        """

        current_para = Paragraph(current_text, self.styles['Normal'])
        self.story.append(current_para)
        self.story.append(Spacer(1, 0.3*inch))

        # 7-day forecast
        self.story.append(Paragraph("7-Day Forecast", self.styles['CityHeading']))
        self.story.append(Spacer(1, 0.1*inch))

        forecast_table = self._create_forecast_table(city['forecast'])
        self.story.append(forecast_table)
        self.story.append(Spacer(1, 0.3*inch))

        # Temperature trend text
        temps_high = [d['temp_max'] for d in city['forecast']]
        temps_low = [d['temp_min'] for d in city['forecast']]

        trend_text = f"""
        <b>Temperature Trends:</b><br/>
        Highest expected: <b>{max(temps_high):.1f}°C</b> on {city['forecast'][temps_high.index(max(temps_high))]['date']}<br/>
        Lowest expected: <b>{min(temps_low):.1f}°C</b> on {city['forecast'][temps_low.index(min(temps_low))]['date']}<br/>
        Weekly average: <b>{sum(temps_high + temps_low) / len(temps_high + temps_low):.1f}°C</b>
        """

        self.story.append(Paragraph(trend_text, self.styles['Normal']))

        self.story.append(PageBreak())

    def _add_comparison_page(self):
        """Create comparison page across all cities"""
        self.story.append(Paragraph("City Comparison", self.styles['SectionHeading']))
        self.story.append(Spacer(1, 0.2*inch))

        # Current temperature comparison table
        data = [['City', 'Current Temp', 'Condition', 'Humidity', 'Wind Speed']]

        for city in self.data['cities']:
            current = city['current']
            row = [
                city['name'],
                f"{current['temp']:.1f}°C",
                current['description'].title(),
                f"{current['humidity']}%",
                f"{current['wind_speed']:.1f} m/s"
            ]
            data.append(row)

        table = Table(data, colWidths=[1.5*inch, 1.2*inch, 1.8*inch, 1*inch, 1.2*inch])
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), self.PRIMARY_COLOR),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 10),
            ('GRID', (0, 0), (-1, -1), 1, colors.grey),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, self.ACCENT_COLOR]),
        ]))

        self.story.append(table)
        self.story.append(Spacer(1, 0.4*inch))

        # Weekly outlook comparison
        self.story.append(Paragraph("Weekly Outlook Summary", self.styles['CityHeading']))

        for city in self.data['cities']:
            forecast = city['forecast']
            avg_high = sum(d['temp_max'] for d in forecast) / len(forecast)
            avg_low = sum(d['temp_min'] for d in forecast) / len(forecast)
            total_precip = sum(d['precipitation_mm'] for d in forecast)

            outlook_text = f"""
            <b>{city['name']}:</b>
            Avg High: {avg_high:.1f}°C,
            Avg Low: {avg_low:.1f}°C,
            Total Precipitation: {total_precip:.1f}mm
            """
            self.story.append(Paragraph(outlook_text, self.styles['Normal']))
            self.story.append(Spacer(1, 0.1*inch))

        self.story.append(PageBreak())

    def _add_final_page(self):
        """Create final page with report information"""
        self.story.append(Spacer(1, 2*inch))

        final_text = """
        <para align=center>
        <b>Report Information</b><br/><br/>
        This weather report was automatically generated using real-time data from Open-Meteo.<br/>
        Data is updated every 30 minutes to ensure accuracy.<br/><br/>
        For the most current conditions, please visit:<br/>
        <b>https://open-meteo.com</b><br/><br/>
        Generated with Claude Code<br/>
        Spain Weekly Weather Report Generator Skill
        </para>
        """

        self.story.append(Paragraph(final_text, self.styles['Normal']))

    def generate(self):
        """Generate the complete PDF report"""
        print("Generating PDF report...")

        self._add_cover_page()
        self._add_summary_page()

        # Add individual city pages
        for city in self.data['cities']:
            self._add_city_page(city)

        self._add_comparison_page()
        self._add_final_page()

        # Build PDF
        self.doc.build(self.story)
        print(f"✓ PDF report generated: {self.output_path}")


def main():
    """Main entry point for PDF generation"""
    import argparse

    parser = argparse.ArgumentParser(description='Generate Spain weather PDF report')
    parser.add_argument('--data', default='weather_data.json', help='Input weather data JSON file')
    parser.add_argument('--output', help='Output PDF file (default: spain_weather_report_YYYY-MM-DD.pdf)')

    args = parser.parse_args()

    # Load weather data
    data_path = Path(args.data)
    if not data_path.exists():
        print(f"Error: Weather data file not found: {data_path}")
        print("Run fetch_weather.py first to collect weather data.")
        sys.exit(1)

    try:
        with open(data_path, 'r') as f:
            data = json.load(f)
    except Exception as e:
        print(f"Error loading weather data: {e}")
        sys.exit(1)

    # Determine output filename
    if args.output:
        output_path = args.output
    else:
        date_str = datetime.now().strftime('%Y-%m-%d')
        output_path = f"spain_weather_report_{date_str}.pdf"

    # Generate PDF
    try:
        generator = WeatherReportPDF(data, output_path)
        generator.generate()
        print(f"\n{'='*50}")
        print(f"✓ Report generation complete!")
        print(f"Output file: {Path(output_path).absolute()}")
        print(f"{'='*50}\n")
        return 0

    except Exception as e:
        print(f"\n✗ Error generating PDF: {e}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == '__main__':
    sys.exit(main())
