# Claude Skills Workspace

This workspace contains custom Claude Code skills for various automation tasks.

## Skills

### 1. generate-report
**Location**: `.claude/skills/generate-report/`
**Purpose**: Generates comprehensive weekly weather reports for Spain using Open-Meteo's free API.

**Features**:
- 100% free (no API key required)
- 8 major Spanish cities
- 7-day forecasts
- Professional PDF output
- Regional analysis

**Quick Start**:
```bash
# Install dependencies
pip install requests reportlab pillow

# Generate report
python .claude/skills/generate-report/scripts/fetch_weather.py
python .claude/skills/generate-report/scripts/generate_pdf.py
```

Or simply ask Claude: `"Generate a weekly weather report for Spain"`

**Documentation**: [generate-report/README.md](.claude/skills/generate-report/README.md)

## Folder Structure

```
claude_skills/
├── .claude/skills/          # All Claude Code skills
│   └── generate-report/     # Spain weather report skill
├── .tmp/                    # Temporary files and templates
├── docs/                    # Workspace documentation
│   └── SKILL_SETUP_COMPLETE.md
├── output/                  # Generated reports and data
│   ├── *.pdf
│   └── *.json
└── README.md               # This file
```

## Adding New Skills

Simply ask Claude Code to create a new skill in natural language:

```
"Create a new skill called pdf-analyzer that extracts text from PDFs"
```

Claude will automatically create the skill structure in `.claude/skills/`

## Usage

Claude Code automatically loads all skills from `.claude/skills/` on startup.

To use a skill, simply describe what you want in natural language, and Claude will use the appropriate skill if available.

## Documentation

Each skill has its own documentation in its folder. Check the skill's README.md for details.

## Output

Generated files are saved to the `output/` directory to keep the workspace organized.

## Resources

- **Claude Code Documentation**: https://code.claude.com/docs
- **Claude Agent SDK**: https://github.com/anthropics/claude-code
- **Skill Development Guide**: https://code.claude.com/docs/en/skills.md

---

**Last Updated**: January 4, 2026
