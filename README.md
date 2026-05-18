# TrueCulture AI Database

## Phase 1 - Foundation Profiles

**Version:** 1.0  
**Last Updated:** February 2026  
**Total Files:** 8 profiles (106 KB)

---

## Overview

The TrueCulture AI Database is a three-tier cultural intelligence system designed for global business applications. It provides actionable cultural insights for sales, marketing, product localization, and cross-cultural business operations.

### Three-Tier Architecture

```
Tier 1: Baseline Orientations (Eastern vs Western)
    ↓
Tier 2: Regional Profiles (Asia, MENA, North America)
    ↓
Tier 3: Country Profiles (Vietnam, India, USA)
```

**Inheritance Model:** Each tier inherits from the tier above, with specific overrides for regional/country variations.

---

## File Structure

### Tier 1 - Baseline Orientations

| File | Description | Size |
|------|-------------|------|
| `TC_T1_Eastern.json` | 8 cultural dimensions with Hofstede anchors for Eastern orientation | 12 KB |
| `TC_T1_Western.json` | 8 cultural dimensions with explicit Eastern comparison notes | 14 KB |

**8 Dimensions Covered:**
1. Communication Style
2. Persuasion Logic
3. Trust Architecture
4. Hierarchy & Authority
5. Identity Frame
6. Time Orientation
7. Conflict & Disagreement
8. Decision-Making Pace

### Tier 2 - Regional Profiles

| File | Region | Key Variations |
|------|--------|----------------|
| `TC_T2_Asia.json` | Asia | East Asia, Southeast Asia, Singapore exception, India, Islamic SEA |
| `TC_T2_MENA.json` | Middle East & North Africa | Islamic norms, Gulf modernization, Israel exception, Turkey bridge |
| `TC_T2_NorthAmerica.json` | North America | US/Canada/Mexico variations, startup vs enterprise |

### Tier 3 - Country Profiles

| File | Country | Special Focus |
|------|---------|---------------|
| `TC_T3_Vietnam.json` | Vietnam | HCMC vs Hanoi differences, Zalo norms, Confucian protocols |
| `TC_T3_India.json` | India | North/South/East/West variations, startup vs enterprise, caste |
| `TC_T3_USA.json` | United States | App Store psychology, enterprise sales, regional differences |

---

## Profile Structure

### Tier 1 Format
```json
{
  "tier": 1,
  "label": "Eastern|Western",
  "dimensions": {
    "dimension_name": {
      "norm": "...",
      "business_implication": "...",
      "wrong_example": "..."
    }
  },
  "hofstede_anchors": {...},
  "sources": [...],
  "confidence": "high",
  "last_updated": "2026-02"
}
```

### Tier 2 Format
```json
{
  "tier": 2,
  "region": "...",
  "inherits_from_tier1": "Eastern|Western",
  "regional_overrides": [...],
  "significant_intra_regional_variations": [...],
  "business_culture_summary": "...",
  "common_western_mistakes_in_this_region": [...]
}
```

### Tier 3 Format
```json
{
  "tier": 3,
  "country": "...",
  "inherits_from_region": "...",
  "inherits_from_tier1": "Eastern|Western",
  "tier3_overrides": [...],
  "digital_communication": {
    "email_tone": {...},
    "preferred_channels": {...},
    "response_time_expectations": {...},
    "formality_level": {...},
    "marketing_copy_style": {...},
    "visual_preferences": {...},
    "call_to_action_style": {...}
  },
  "offline_behavioral": {
    "greetings_and_titles": {...},
    "business_meetings": {...},
    "negotiations": {...},
    "dining_and_entertainment": {...},
    "gift_giving": {...},
    "relationship_building": {...}
  }
}
```

---

## Usage Examples

### Query: How should I adapt my sales approach for Vietnam?

1. Start with `TC_T1_Eastern.json` for baseline Eastern patterns
2. Apply `TC_T2_Asia.json` regional overrides (Southeast Asia section)
3. Apply `TC_T3_Vietnam.json` country-specific protocols
4. Consider HCMC vs Hanoi differences based on target location

### Query: What's the difference between US and Indian business communication?

1. Compare `TC_T1_Western.json` (US) vs `TC_T1_Eastern.json` (India)
2. Apply regional context from `TC_T2_NorthAmerica.json` and `TC_T2_Asia.json`
3. Review country specifics in `TC_T3_USA.json` and `TC_T3_India.json`

---

## Quality Standards

- **Source Citations:** All profiles include academic and industry sources
- **Confidence Rating:** All Phase 1 profiles rated "high" confidence
- **Last Updated:** February 2026
- **Verification:** Cross-referenced with Hofstede Insights, Erin Meyer's Culture Map, and regional business experts

---

## Sources Referenced

- Hofstede Insights (hofstede-insights.com)
- Meyer, Erin - "The Culture Map" (2014)
- Hall, Edward T. - High-context vs Low-context framework
- Regional business culture research from Harvard Business Review, McKinsey, and academic journals
- Country-specific guides from AHK, Global Business Culture, and regional chambers of commerce

---

## Future Expansion

Phase 2 will include additional country profiles:
- China, Japan, South Korea
- Germany, UK, France
- Brazil, Mexico
- UAE, Saudi Arabia, Israel
- Australia, Singapore

---

## License & Usage

This database is proprietary to TrueCulture AI. For licensing inquiries, contact the development team.

---

*Built with rigorous research methodology and cross-cultural expertise.*
# TrueCulture
# TrueCulture
