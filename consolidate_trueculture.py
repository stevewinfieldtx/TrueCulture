"""
TrueCulture AI Database Consolidation Script
Standardizes all files to TC_ naming convention,
strips product references, and rebuilds TC_INDEX.json
"""

import json
import os
import shutil
import re
from datetime import datetime

DB_PATH = r"C:\Users\steve\Documents\trueculture_database"
BACKUP_PATH = os.path.join(DB_PATH, "_backup_originals")

PRODUCT_REFERENCES = [
    "AppLaunch Pro",
    "SalesStack AI",
    "TrueConnect",
    "NYN Golf",
    "LifeStages AI",
]

UNIVERSAL_APPLICATIONS = [
    "digital_marketing",
    "enterprise_sales",
    "negotiations",
    "partnership_outreach",
    "customer_communications",
    "content_marketing",
    "app_store_optimization",
    "executive_presentations",
    "in_person_meetings",
]

# Canonical name mapping — deepseek filename -> TC_ filename + metadata
FILE_MAP = {
    # Already canonical TC_ files (just need product ref cleanup)
    "TC_T1_Eastern.json":        {"tc_name": "TC_T1_Eastern.json",        "tier": 1, "type": "baseline",  "label": "Eastern"},
    "TC_T1_Western.json":        {"tc_name": "TC_T1_Western.json",        "tier": 1, "type": "baseline",  "label": "Western"},
    "TC_T2_Asia.json":           {"tc_name": "TC_T2_Asia.json",           "tier": 2, "type": "regional",  "region": "Asia"},
    "TC_T2_MENA.json":           {"tc_name": "TC_T2_MENA.json",           "tier": 2, "type": "regional",  "region": "Middle East & North Africa"},
    "TC_T2_NorthAmerica.json":   {"tc_name": "TC_T2_NorthAmerica.json",   "tier": 2, "type": "regional",  "region": "North America"},
    "TC_T3_Vietnam.json":        {"tc_name": "TC_T3_Vietnam.json",        "tier": 3, "type": "country",   "country": "Vietnam"},
    "TC_T3_India.json":          {"tc_name": "TC_T3_India.json",          "tier": 3, "type": "country",   "country": "India"},
    "TC_T3_USA.json":            {"tc_name": "TC_T3_USA.json",            "tier": 3, "type": "country",   "country": "United States"},

    # DeepSeek Tier 1 duplicates -> merge with canonical
    "DeepSeek-TrueCulture-Eastern.json": {"tc_name": "TC_T1_Eastern.json",  "tier": 1, "type": "baseline", "label": "Eastern",  "is_supplement": True},
    "DeepSeek-TrueCulture-Western.json": {"tc_name": "TC_T1_Western.json",  "tier": 1, "type": "baseline", "label": "Western",  "is_supplement": True},

    # DeepSeek country/regional duplicates -> merge with canonical
    "DeepSeek-TrueCulture-US.json":      {"tc_name": "TC_T3_USA.json",      "tier": 3, "type": "country",  "country": "United States", "is_supplement": True},
    "deepseek-TrueCulture-Vietnam.json": {"tc_name": "TC_T3_Vietnam.json",  "tier": 3, "type": "country",  "country": "Vietnam",       "is_supplement": True},
    "deepseek-US.json":                  {"tc_name": "TC_T3_USA.json",      "tier": 3, "type": "country",  "country": "United States", "is_supplement": True},

    # DeepSeek regional profiles
    "deepseek_Asia.json":         {"tc_name": "TC_T2_Asia.json",          "tier": 2, "type": "regional", "region": "Asia",                      "is_supplement": True},
    "deepseek_MENA.json":         {"tc_name": "TC_T2_MENA.json",          "tier": 2, "type": "regional", "region": "Middle East & North Africa", "is_supplement": True},
    "deepseek_NorthAmerica.json": {"tc_name": "TC_T2_NorthAmerica.json",  "tier": 2, "type": "regional", "region": "North America",             "is_supplement": True},
    "deepseek_LATAM.json":        {"tc_name": "TC_T2_LatinAmerica.json",  "tier": 2, "type": "regional", "region": "Latin America"},
    "deepseek_WesternEurope.json":{"tc_name": "TC_T2_WesternEurope.json", "tier": 2, "type": "regional", "region": "Western Europe"},
    "deepseek_EasternEurope.json":{"tc_name": "TC_T2_EasternEurope.json", "tier": 2, "type": "regional", "region": "Eastern Europe"},
    "deepseek_Africa.json":       {"tc_name": "TC_T2_Africa.json",        "tier": 2, "type": "regional", "region": "Africa"},
    "deepseek_ANZAC.json":        {"tc_name": "TC_T2_ANZAC.json",         "tier": 2, "type": "regional", "region": "Australia & New Zealand"},

    # DeepSeek country profiles — new entries
    "deepseek_Chin.json":         {"tc_name": "TC_T3_China.json",         "tier": 3, "type": "country",  "country": "China"},
    "deepseek_japan.json":        {"tc_name": "TC_T3_Japan.json",         "tier": 3, "type": "country",  "country": "Japan"},
    "deepseek_Sing.json":         {"tc_name": "TC_T3_Singapore.json",     "tier": 3, "type": "country",  "country": "Singapore"},
    "deepseek_Australia.json":    {"tc_name": "TC_T3_Australia.json",     "tier": 3, "type": "country",  "country": "Australia"},
    "deepseek_Germany.json":      {"tc_name": "TC_T3_Germany.json",       "tier": 3, "type": "country",  "country": "Germany"},
    "deepseek_Brazil.json":       {"tc_name": "TC_T3_Brazil.json",        "tier": 3, "type": "country",  "country": "Brazil"},
    "deepseek_Mexico.json":       {"tc_name": "TC_T3_Mexico.json",        "tier": 3, "type": "country",  "country": "Mexico"},
    "deepseek_Arg.json":          {"tc_name": "TC_T3_Argentina.json",     "tier": 3, "type": "country",  "country": "Argentina"},
    "deepseek_Egypt.json":        {"tc_name": "TC_T3_Egypt.json",         "tier": 3, "type": "country",  "country": "Egypt"},
    "deepseek_Malaysia.json":     {"tc_name": "TC_T3_Malaysia.json",      "tier": 3, "type": "country",  "country": "Malaysia"},
    "deepseek_Philippines.json":  {"tc_name": "TC_T3_Philippines.json",   "tier": 3, "type": "country",  "country": "Philippines"},
    "deepseek_Thailand.json":     {"tc_name": "TC_T3_Thailand.json",      "tier": 3, "type": "country",  "country": "Thailand"},
    "deepseek_HongKong.json":     {"tc_name": "TC_T3_HongKong.json",      "tier": 3, "type": "country",  "country": "Hong Kong"},
    "deepseek_Netherlands.json":  {"tc_name": "TC_T3_Netherlands.json",   "tier": 3, "type": "country",  "country": "Netherlands"},
    "deepseek_Belgium.json":      {"tc_name": "TC_T3_Belgium.json",       "tier": 3, "type": "country",  "country": "Belgium"},
    "deepseek_Portugal.json":     {"tc_name": "TC_T3_Portugal.json",      "tier": 3, "type": "country",  "country": "Portugal"},
    "deepseek_CostaRica.json":    {"tc_name": "TC_T3_CostaRica.json",     "tier": 3, "type": "country",  "country": "Costa Rica"},
}


def strip_product_refs(obj):
    """Recursively replace product-specific fields with universal equivalents."""
    if isinstance(obj, dict):
        new_obj = {}
        for k, v in obj.items():
            if k == "priority_applications":
                new_obj["commercial_applications"] = UNIVERSAL_APPLICATIONS
            else:
                new_obj[k] = strip_product_refs(v)
        return new_obj
    elif isinstance(obj, list):
        cleaned = []
        for item in obj:
            if isinstance(item, str) and item in PRODUCT_REFERENCES:
                continue  # drop bare product name strings
            cleaned.append(strip_product_refs(item))
        return cleaned
    elif isinstance(obj, str):
        result = obj
        for prod in PRODUCT_REFERENCES:
            result = result.replace(prod, "")
        result = re.sub(r'\s{2,}', ' ', result).strip()
        return result
    return obj


def load_json(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)


def save_json(filepath, data):
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def backup_originals():
    os.makedirs(BACKUP_PATH, exist_ok=True)
    for fname in os.listdir(DB_PATH):
        if fname.endswith(".json") or fname == "README.md":
            src = os.path.join(DB_PATH, fname)
            dst = os.path.join(BACKUP_PATH, fname)
            if os.path.isfile(src):
                shutil.copy2(src, dst)
    print(f"  Backed up originals to {BACKUP_PATH}")


def get_description(meta):
    if meta["type"] == "baseline":
        return f"Tier 1 {meta['label']} baseline — 8 cultural dimensions with Hofstede anchors"
    elif meta["type"] == "regional":
        return f"Tier 2 {meta['region']} regional profile — inherits from Tier 1 with regional overrides and intra-regional variations"
    else:
        return f"Tier 3 {meta['country']} country profile — inherits from Tier 2 with country-specific overrides, digital communication, and offline behavioral intelligence"


def build_index(processed_files):
    """Build a comprehensive TC_INDEX.json."""
    tier1 = []
    tier2 = []
    tier3 = []

    seen = set()
    for tc_name, meta in sorted(processed_files.items()):
        if tc_name in seen:
            continue
        seen.add(tc_name)

        entry = {
            "filename": tc_name,
            "tier": meta["tier"],
            "type": meta["type"],
            "description": get_description(meta),
            "confidence": "high",
            "review_status": "pending_human_review",
            "last_updated": "2026-02",
        }

        if meta["type"] == "baseline":
            entry["label"] = meta["label"]
            tier1.append(entry)
        elif meta["type"] == "regional":
            entry["region"] = meta["region"]
            tier2.append(entry)
        else:
            entry["country"] = meta["country"]
            tier3.append(entry)

    index = {
        "database_name": "TrueCulture AI",
        "version": "2.0",
        "phase": "Phase 1-3 Consolidated",
        "last_consolidated": datetime.now().strftime("%Y-%m-%d"),
        "total_profiles": len(seen),
        "inheritance_structure": {
            "Tier 1": "Eastern vs Western baseline orientations — 8 dimensions each",
            "Tier 2": "7 regional profiles — inherit from Tier 1, add regional overrides and intra-regional variations",
            "Tier 3": "Country profiles — inherit from Tier 2, add country-specific overrides, digital communication norms, and offline behavioral intelligence",
        },
        "review_instructions": (
            "All profiles marked 'pending_human_review'. "
            "Review each file against first-hand commercial experience. "
            "Where experience contradicts research, document as founder_override. "
            "Mark as 'accepted' only after personal verification."
        ),
        "tier1_profiles": tier1,
        "tier2_profiles": tier2,
        "tier3_profiles": tier3,
        "pending_profiles": [
            {"country": "South Korea",  "priority": "Phase 2", "note": "High priority — major trading partner"},
            {"country": "Indonesia",    "priority": "Phase 2", "note": "Largest SE Asia market"},
            {"country": "UAE",          "priority": "Phase 2", "note": "Gulf business hub"},
            {"country": "Saudi Arabia", "priority": "Phase 2", "note": "Vision 2030 market"},
            {"country": "Nigeria",      "priority": "Phase 2", "note": "Largest African economy"},
            {"country": "India",        "priority": "Phase 2", "note": "Already in TC_ but needs deeper review"},
            {"country": "UK",           "priority": "Phase 3", "note": ""},
            {"country": "France",       "priority": "Phase 3", "note": ""},
            {"country": "Israel",       "priority": "Phase 3", "note": "Critical MENA exception"},
            {"country": "Turkey",       "priority": "Phase 3", "note": "East-West bridge"},
            {"country": "Colombia",     "priority": "Phase 3", "note": ""},
            {"country": "Chile",        "priority": "Phase 3", "note": ""},
            {"country": "Vietnam",      "priority": "Complete", "note": "Highest quality profile in database"},
        ],
    }
    return index


def main():
    print("\n=== TrueCulture AI Database Consolidation ===\n")

    # Step 1 — Backup
    print("[1/5] Backing up original files...")
    backup_originals()

    # Step 2 — Process and rename files
    print("[2/5] Processing and standardizing files...")
    processed = {}   # tc_name -> meta
    supplements = {} # tc_name -> list of supplement data (for future merge review)

    for orig_name, meta in FILE_MAP.items():
        src_path = os.path.join(DB_PATH, orig_name)
        tc_name  = meta["tc_name"]
        dst_path = os.path.join(DB_PATH, tc_name)

        if not os.path.exists(src_path):
            print(f"  SKIP (not found): {orig_name}")
            continue

        data = load_json(src_path)
        data = strip_product_refs(data)

        # Add consolidation metadata
        data["consolidated_from"] = orig_name
        data["consolidation_date"] = datetime.now().strftime("%Y-%m-%d")
        data["review_status"] = "pending_human_review"

        is_supplement = meta.get("is_supplement", False)

        if is_supplement:
            # Save supplement with a _supplement suffix for human review
            supp_name = tc_name.replace(".json", f"_supplement_{orig_name.replace('.json','').replace('-','_')}.json")
            supp_path = os.path.join(DB_PATH, supp_name)
            save_json(supp_path, data)
            supplements.setdefault(tc_name, []).append(supp_name)
            print(f"  SUPPLEMENT: {orig_name} -> {supp_name}")
        else:
            save_json(dst_path, data)
            processed[tc_name] = meta
            if orig_name != tc_name:
                print(f"  RENAMED: {orig_name} -> {tc_name}")
            else:
                print(f"  CLEANED: {tc_name}")

    # Step 3 — Delete original deepseek_ files that were renamed
    print("\n[3/5] Removing original non-canonical files...")
    for orig_name, meta in FILE_MAP.items():
        orig_path = os.path.join(DB_PATH, orig_name)
        tc_name   = meta["tc_name"]
        if orig_name != tc_name and os.path.exists(orig_path):
            os.remove(orig_path)
            print(f"  REMOVED original: {orig_name}")

    # Step 4 — Build and save new TC_INDEX
    print("\n[4/5] Building new TC_INDEX.json...")
    index = build_index(processed)
    save_json(os.path.join(DB_PATH, "TC_INDEX.json"), index)
    print(f"  INDEX written: {index['total_profiles']} canonical profiles indexed")

    # Step 5 — Build supplement notes file
    print("\n[5/5] Writing supplement review notes...")
    if supplements:
        notes = {
            "purpose": (
                "These supplement files contain alternative or additional content for profiles "
                "that already exist in canonical TC_ files. Review each supplement against the "
                "canonical file and merge any useful content manually. Delete supplement files "
                "after review."
            ),
            "supplements": {
                tc_name: supp_list
                for tc_name, supp_list in supplements.items()
            },
        }
        save_json(os.path.join(DB_PATH, "_supplement_review_notes.json"), notes)
        print(f"  {sum(len(v) for v in supplements.values())} supplement files flagged for review")

    print("\n=== Consolidation Complete ===")
    print(f"  Canonical profiles: {len(processed)}")
    print(f"  Supplement files for review: {sum(len(v) for v in supplements.values())}")
    print(f"  Originals backed up to: {BACKUP_PATH}")
    print(f"\nNext step: Open TC_INDEX.json and work through the review_status fields.")
    print("Mark each profile 'accepted' after personal verification.\n")


if __name__ == "__main__":
    main()
