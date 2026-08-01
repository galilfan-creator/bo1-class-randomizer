import random
import json
import os
from collections import defaultdict

# ============================================
# DATA DEFINITIONS
# ============================================

# ----- PRIMARY WEAPONS (31) -----
primary_weapons = {
    # Assault Rifles
    "M16": {
        "category": "AR",
        "attachments": ["Extended Mag", "Dual Mag", "ACOG Scope", "Infrared Scope", "Reflex Sight", "Red Dot Sight", "Masterkey", "Flamethrower", "Suppressor", "Grenade Launcher"]
    },
    "Enfield": {
        "category": "AR",
        "attachments": ["Extended Mag", "Dual Mag", "ACOG Scope", "Infrared Scope", "Reflex Sight", "Red Dot Sight", "Masterkey", "Flamethrower", "Suppressor", "Grenade Launcher"]
    },
    "M14": {
        "category": "AR",
        "attachments": ["Extended Mag", "Grip", "ACOG Scope", "Infrared Scope", "Reflex Sight", "Red Dot Sight", "Masterkey", "Flamethrower", "Suppressor", "Grenade Launcher"]
    },
    "Famas": {
        "category": "AR",
        "attachments": ["Extended Mag", "Dual Mag", "ACOG Scope", "Infrared Scope", "Reflex Sight", "Red Dot Sight", "Masterkey", "Flamethrower", "Suppressor", "Grenade Launcher"]
    },
    "Galil": {
        "category": "AR",
        "attachments": ["Extended Mag", "Dual Mag", "ACOG Scope", "Infrared Scope", "Reflex Sight", "Red Dot Sight", "Masterkey", "Flamethrower", "Suppressor", "Grenade Launcher"]
    },
    "AUG": {
        "category": "AR",
        "attachments": ["Extended Mag", "Dual Mag", "ACOG Scope", "Infrared Scope", "Reflex Sight", "Red Dot Sight", "Masterkey", "Flamethrower", "Suppressor", "Grenade Launcher"]
    },
    "FN FAL": {
        "category": "AR",
        "attachments": ["Extended Mag", "Dual Mag", "ACOG Scope", "Infrared Scope", "Reflex Sight", "Red Dot Sight", "Masterkey", "Flamethrower", "Suppressor", "Grenade Launcher"]
    },
    "AK-47": {
        "category": "AR",
        "attachments": ["Extended Mag", "Dual Mag", "ACOG Scope", "Infrared Scope", "Reflex Sight", "Red Dot Sight", "Masterkey", "Flamethrower", "Suppressor", "Grenade Launcher"]
    },
    "Commando": {
        "category": "AR",
        "attachments": ["Extended Mag", "Dual Mag", "ACOG Scope", "Infrared Scope", "Reflex Sight", "Red Dot Sight", "Masterkey", "Flamethrower", "Suppressor", "Grenade Launcher"]
    },
    "G11": {
        "category": "AR",
        "attachments": ["Low Power Scope", "Variable Zoom"],
        "special_rule": "CANNOT USE BOTH"
    },
    
    # SMGs
    "MP5K": {
        "category": "SMG",
        "attachments": ["Extended Mag", "ACOG Scope", "Red Dot Sight", "Reflex Sight", "Suppressor", "Rapid Fire"]
    },
    "Scorpion": {
        "category": "SMG",
        "attachments": ["Extended Mag", "Grip", "Dual Wield", "Suppressor", "Rapid Fire"]
    },
    "MAC-11": {
        "category": "SMG",
        "attachments": ["Extended Mag", "Red Dot Sight", "Reflex Sight", "Grip", "Dual Wield", "Suppressor", "Rapid Fire"]
    },
    "AK-74u": {
        "category": "SMG",
        "attachments": ["Extended Mag", "Dual Mag", "ACOG Scope", "Red Dot Sight", "Reflex Sight", "Grip", "Suppressor", "Grenade Launcher", "Rapid Fire"]
    },
    "Uzi": {
        "category": "SMG",
        "attachments": ["Extended Mag", "ACOG Scope", "Red Dot Sight", "Reflex Sight", "Grip", "Suppressor", "Rapid Fire"]
    },
    "PM-63": {
        "category": "SMG",
        "attachments": ["Extended Mag", "Grip", "Dual Wield", "Rapid Fire"]
    },
    "MPL": {
        "category": "SMG",
        "attachments": ["Dual Mag", "ACOG Scope", "Red Dot Sight", "Reflex Sight", "Grip", "Suppressor", "Rapid Fire"]
    },
    "Spectre": {
        "category": "SMG",
        "attachments": ["Extended Mag", "ACOG Scope", "Red Dot Sight", "Reflex Sight", "Grip", "Suppressor", "Rapid Fire"]
    },
    "Kiparis": {
        "category": "SMG",
        "attachments": ["Extended Mag", "ACOG Scope", "Red Dot Sight", "Reflex Sight", "Grip", "Dual Wield", "Suppressor", "Rapid Fire"]
    },
    
    # LMGs
    "HK21": {
        "category": "LMG",
        "attachments": ["Extended Mag", "ACOG Scope", "Red Dot Sight", "Reflex Sight", "Infrared Scope"]
    },
    "RPK": {
        "category": "LMG",
        "attachments": ["Drum Mag", "Dual Mag", "ACOG Scope", "Red Dot Sight", "Reflex Sight", "Infrared Scope"]
    },
    "M60": {
        "category": "LMG",
        "attachments": ["Extended Mag", "ACOG Scope", "Red Dot Sight", "Reflex Sight", "Grip", "Infrared Scope"]
    },
    "Stoner63": {
        "category": "LMG",
        "attachments": ["Extended Mag", "ACOG Scope", "Red Dot Sight", "Reflex Sight", "Infrared Scope"]
    },
    
    # Snipers
    "Dragunov": {
        "category": "Sniper",
        "attachments": ["Extended Mag", "ACOG Scope", "Infrared Scope", "Suppressor", "Variable Zoom"]
    },
    "WA2000": {
        "category": "Sniper",
        "attachments": ["Extended Mag", "ACOG Scope", "Infrared Scope", "Suppressor", "Variable Zoom"]
    },
    "L96A1": {
        "category": "Sniper",
        "attachments": ["Extended Mag", "ACOG Scope", "Infrared Scope", "Suppressor", "Variable Zoom"]
    },
    "PSG1": {
        "category": "Sniper",
        "attachments": ["Extended Mag", "ACOG Scope", "Infrared Scope", "Suppressor", "Variable Zoom"]
    },
    
    # Shotguns
    "Olympia": {
        "category": "Shotgun",
        "attachments": []
    },
    "Stakeout": {
        "category": "Shotgun",
        "attachments": ["Grip"]
    },
    "SPAS-12": {
        "category": "Shotgun",
        "attachments": ["Suppressor"]
    },
    "HS-10": {
        "category": "Shotgun",
        "attachments": ["Dual Wield"]
    }
}

# ----- SECONDARY WEAPONS (11) -----
secondary_weapons = {
    # Pistols
    "ASP": {
        "category": "Pistol",
        "attachments": ["Dual Wield"]
    },
    "M1911": {
        "category": "Pistol",
        "attachments": ["Upgraded Iron Sights", "Extended Mag", "Dual Wield", "Suppressor"]
    },
    "Makarov": {
        "category": "Pistol",
        "attachments": ["Upgraded Iron Sights", "Extended Mag", "Dual Wield", "Suppressor"]
    },
    "Python": {
        "category": "Pistol",
        "attachments": ["ACOG Scope", "Snub Nose", "Speed Reloader", "Dual Wield"]
    },
    "CZ75": {
        "category": "Pistol",
        "attachments": ["Upgraded Iron Sights", "Extended Mag", "Dual Wield", "Suppressor", "Full-Auto Upgrade"]
    },
    # Launchers (no attachments)
    "M72 LAW": {
        "category": "Launcher",
        "attachments": []
    },
    "RPG-7": {
        "category": "Launcher",
        "attachments": []
    },
    "Strela-3": {
        "category": "Launcher",
        "attachments": []
    },
    "China Lake": {
        "category": "Launcher",
        "attachments": []
    },
    # Specials (no attachments)
    "Crossbow": {
        "category": "Special",
        "attachments": []
    },
    "Ballistic Knife": {
        "category": "Special",
        "attachments": []
    }
}

# ----- LETHALS -----
lethals = ["Frag", "Semtex", "Tomahawk"]

# ----- TACTICALS -----
tacticals = ["Willy Pete", "Nova Gas", "Decoy", "Flashbang", "Concussion"]

# ----- EQUIPMENT -----
equipment = ["C4", "Camera Spike", "Claymore", "Tactical Insertion", "Motion Sensor", "Jammer"]

# ----- PERKS -----
perk1_list = ["Lightweight", "Flak Jacket", "Scavenger", "Hardline", "Ghost"]
perk2_list = ["Scout", "Warlord", "Hardened", "Sleight of Hand", "Steady Aim"]
perk3_list = ["Marathon", "Second Chance", "Tactical Mask", "Ninja", "Hacker"]

# ----- CAMOS (14) -----
camos = ["Dusty", "Olive", "Ice", "Red", "Sahara", "Nevada", "Tiger", "ERDL", "Warsaw", "Berlin", "Yukon", "Siberia", "Flora", "Woodland", "Gold"]

# ----- FACE PAINTS (21 + Clean) -----
face_paints = ["Clean", "Stalker", "Highlander", "Banshee", "Mantis", "Sidewinder", "Militia", "Apache", "Zulu", "Sandman", "Dutch", "Blitz", "Smoke", "Ranger", "Death", "Black Widow", "Jester", "Reaper", "Lion", "Dragon", "Spider", "Demon"]

# ----- RETICLES (41) -----
reticles = [
    "Dots", "Semi-Circles", "Lines with Dot", "Hollow Circle", "Smiley Face",
    "Arrows Vertical", "Arrows Horizontal", "Arrows With Dot", "Bones", "Burst",
    "Circle Within a Circle", "Circle", "Circle Outline", "Circle Outline with Dot",
    "Circle With Cross-hairs", "Circle With Outer Lines", "Circle With Inner Lines",
    "Circle With Arrows", "Circle With Triangles", "Outer Cross-hairs",
    "Small Cross-hairs", "Large Cross-hairs", "Cross-hairs", "Cross-hairs With Dot",
    "Diamond", "Diamond Outline", "Heart", "Radiation", "Skull",
    "Square", "Square Outline", "Square With Cross-hairs", "Star", "Three Dots",
    "Treyarch", "Triangle", "Outer Triangles", "X", "X With Dot", "Yin Yang"
]

# ----- RETICLE COLORS -----
reticle_colors = ["Green", "Blue", "Purple", "Teal", "Yellow", "Orange"]

# ----- LENS COLORS -----
lens_colors = ["Red", "Green", "Blue", "Yellow", "Orange"]

# ----- EMBLEMS (for random selection) -----
emblems = ["Eagle", "Skull", "Star", "Cross", "Shield", "Sword", "Wings", "Crown", "Dragon", "Wolf", "Lightning", "Anchor", "Tiger", "Snake", "Phoenix"]


# ============================================
# FILTER SETTINGS
# ============================================

FILTER_MODES = {
    "all": "All Weapons (31)",
    "ar": "Assault Rifles (10)",
    "smg": "SMGs (9)",
    "lmg": "LMGs (4)",
    "sniper": "Snipers (4)",
    "shotgun": "Shotguns (4)"
}

current_filter = "all"

# ============================================
# BLACKLIST SETTINGS
# ============================================

blacklist = set()  # Set of weapon names to exclude

def is_blacklisted(weapon_name):
    """Check if a weapon is blacklisted"""
    return weapon_name in blacklist

def toggle_blacklist(weapon_name):
    """Add or remove a weapon from blacklist"""
    if weapon_name in blacklist:
        blacklist.remove(weapon_name)
        return f"✅ Removed '{weapon_name}' from blacklist"
    else:
        blacklist.add(weapon_name)
        return f"❌ Added '{weapon_name}' to blacklist"

def get_blacklist_status(weapon_name):
    """Check if weapon is blacklisted"""
    return weapon_name in blacklist

def get_filtered_primary_list():
    """Return list of primary weapon names based on current filter AND blacklist"""
    if current_filter == "all":
        all_weapons = list(primary_weapons.keys())
    else:
        # Filter by category
        filtered = []
        for name, data in primary_weapons.items():
            if data["category"].lower() == current_filter:
                filtered.append(name)
        all_weapons = filtered
    
    # Remove blacklisted weapons
    available = [w for w in all_weapons if w not in blacklist]
    
    # If no weapons available, use all (with warning)
    if not available:
        print(f"⚠️ All weapons in filter are blacklisted! Using all weapons.")
        return [w for w in list(primary_weapons.keys()) if w not in blacklist]
    
    return available


# ============================================
# FORCE ATTACHMENTS MODE
# ============================================

force_attachments_mode = False  # Toggle ON/OFF


# ============================================
# STAT TRACKER
# ============================================

stats = {
    "primaries": defaultdict(int),
    "secondaries": defaultdict(int),
    "perk1": defaultdict(int),
    "perk2": defaultdict(int),
    "perk3": defaultdict(int),
    "lethals": defaultdict(int),
    "tacticals": defaultdict(int),
    "equipment": defaultdict(int),
    "camos": defaultdict(int),
    "face_paints": defaultdict(int),
    "emblems": defaultdict(int),
    "reticles": defaultdict(int),
    "reticle_colors": defaultdict(int),
    "lens_colors": defaultdict(int)
}

total_classes_generated = 0

def update_stats(class_data):
    """Update statistics with the latest class"""
    global total_classes_generated
    total_classes_generated += 1
    
    stats["primaries"][class_data["primary"]] += 1
    stats["secondaries"][class_data["secondary"]] += 1
    stats["perk1"][class_data["perk1"]] += 1
    stats["perk2"][class_data["perk2"]] += 1
    stats["perk3"][class_data["perk3"]] += 1
    stats["lethals"][class_data["lethal"]] += 1
    stats["tacticals"][class_data["tactical"]] += 1
    stats["equipment"][class_data["equipment"]] += 1
    
    if class_data["camo"]:
        stats["camos"][class_data["camo"]] += 1
    else:
        stats["camos"]["None"] += 1
    
    if class_data["face_paint"]:
        stats["face_paints"][class_data["face_paint"]] += 1
    else:
        stats["face_paints"]["None"] += 1
    
    if class_data["emblem"]:
        stats["emblems"][class_data["emblem"]] += 1
    else:
        stats["emblems"]["None"] += 1
    
    if class_data["reticle"]:
        stats["reticles"][class_data["reticle"]] += 1
    else:
        stats["reticles"]["None"] += 1
    
    if class_data["reticle_color"]:
        stats["reticle_colors"][class_data["reticle_color"]] += 1
    else:
        stats["reticle_colors"]["None"] += 1
    
    if class_data["lens_color"]:
        stats["lens_colors"][class_data["lens_color"]] += 1
    else:
        stats["lens_colors"]["None"] += 1

def display_stats():
    """Display statistics"""
    if total_classes_generated == 0:
        print("\n📊 No classes generated yet!")
        return
    
    print("\n" + "="*50)
    print("📊 STAT TRACKER")
    print("="*50)
    print(f"📋 Total classes generated: {total_classes_generated}")
    print("="*50)
    
    categories = [
        ("🔫 Primary Weapons", "primaries"),
        ("🔫 Secondary Weapons", "secondaries"),
        ("⭐ Perk 1", "perk1"),
        ("⭐ Perk 2", "perk2"),
        ("⭐ Perk 3", "perk3"),
        ("💣 Lethals", "lethals"),
        ("💣 Tacticals", "tacticals"),
        ("💣 Equipment", "equipment"),
        ("🎨 Camos", "camos"),
        ("🎨 Face Paints", "face_paints"),
        ("🎨 Emblems", "emblems"),
        ("🎨 Reticles", "reticles"),
        ("🎨 Reticle Colors", "reticle_colors"),
        ("🎨 Lens Colors", "lens_colors")
    ]
    
    for label, key in categories:
        data = stats[key]
        if not data:
            print(f"\n{label}: No data yet")
            continue
        
        # Sort by count (highest first)
        sorted_items = sorted(data.items(), key=lambda x: x[1], reverse=True)
        top_items = sorted_items[:5]  # Show top 5
        
        print(f"\n{label}:")
        for i, (item, count) in enumerate(top_items, 1):
            percentage = (count / total_classes_generated) * 100
            print(f"  {i}. {item}: {count} ({percentage:.1f}%)")
        
        if len(sorted_items) > 5:
            print(f"  ... and {len(sorted_items) - 5} more")

def reset_stats():
    """Reset all statistics"""
    global total_classes_generated
    for key in stats:
        stats[key].clear()
    total_classes_generated = 0
    print("\n✅ Stats have been reset!")


# ============================================
# HELPER FUNCTIONS
# ============================================

def random_bool():
    """50% chance True, 50% chance False"""
    return random.choice([True, False])

def random_choice_or_none(items):
    """50% chance pick random item, 50% chance return None"""
    if random_bool():
        return random.choice(items)
    return None


# ============================================
# ATTACHMENT SELECTION WITH FULL RESTRICTIONS
# ============================================

def choose_attachments(available_attachments, max_attachments, special_rule=None, weapon_name=None):
    """
    Choose attachments with restrictions:
    - Dual Wield blocks everything else
    - Can't have optic + underbarrel
    - Can't have two underbarrel attachments
    - Can't have two optics (scopes/sights)
    - G11 special rule
    - Force Attachments mode (if enabled)
    """
    if not available_attachments or max_attachments == 0:
        return []
    
    # FORCE ATTACHMENTS MODE: Override the 50% chance
    if force_attachments_mode:
        # Force at least 1 attachment
        pass  # Continue to attachment selection
    else:
        # Normal mode: 50% chance of 0 attachments
        if not random_bool():
            return []
    
    selected = []
    # For Warlord, max can be 1 or 2 (equal chance)
    if max_attachments == 2:
        max_attachments = 1 if random_bool() else 2
    
    temp = available_attachments.copy()
    
    while len(selected) < max_attachments and temp:
        choice = random.choice(temp)
        temp.remove(choice)
        
        valid = True
        
        # DUAL WIELD blocks everything else
        if choice == "Dual Wield":
            return [choice]
        
        # Check for optic vs underbarrel
        optic_attachments = ["ACOG Scope", "Infrared Scope", "Reflex Sight", "Red Dot Sight", "Low Power Scope", "Variable Zoom"]
        underbarrel_attachments = ["Masterkey", "Flamethrower", "Grenade Launcher", "Grip"]
        
        is_optic = choice in optic_attachments
        is_underbarrel = choice in underbarrel_attachments
        
        for s in selected:
            s_optic = s in optic_attachments
            s_under = s in underbarrel_attachments
            
            # Can't have optic + underbarrel
            if (is_optic and s_under) or (is_underbarrel and s_optic):
                valid = False
            
            # Can't have two underbarrels
            if is_underbarrel and s_under:
                valid = False
            
            # Can't have two optics (scopes/sights)
            if is_optic and s_optic:
                valid = False
        
        # G11 special rule: cannot use both scopes
        if weapon_name == "G11" and choice in ["Low Power Scope", "Variable Zoom"]:
            for s in selected:
                if s in ["Low Power Scope", "Variable Zoom"]:
                    valid = False
        
        if valid:
            selected.append(choice)
    
    return selected


# ============================================
# MAIN CLASS GENERATION
# ============================================

def generate_class():
    # ----- PRIMARY WEAPON (with filter and blacklist) -----
    primary_list = get_filtered_primary_list()
    
    # If no weapons available, use all (fallback)
    if not primary_list:
        primary_list = [w for w in list(primary_weapons.keys()) if w not in blacklist]
    
    primary_name = random.choice(primary_list)
    primary_data = primary_weapons[primary_name]
    primary_attachments_available = primary_data["attachments"]
    primary_special_rule = primary_data.get("special_rule", None)
    
    # ----- SECONDARY WEAPON -----
    secondary_name = random.choice(list(secondary_weapons.keys()))
    secondary_data = secondary_weapons[secondary_name]
    secondary_attachments_available = secondary_data["attachments"]
    
    # ----- PERKS -----
    perk1 = random.choice(perk1_list)
    perk2 = random.choice(perk2_list)
    perk3 = random.choice(perk3_list)
    
    # Ensure perks are different
    while perk2 == perk1:
        perk2 = random.choice(perk2_list)
    while perk3 == perk1 or perk3 == perk2:
        perk3 = random.choice(perk3_list)
    
    # Check if Warlord is active
    has_warlord = (perk2 == "Warlord")
    
    # ----- PRIMARY ATTACHMENTS -----
    max_primary_attachments = 2 if has_warlord else 1
    primary_attachments = choose_attachments(
        primary_attachments_available, 
        max_primary_attachments,
        primary_special_rule,
        primary_name
    )
    
    # Check if optic is equipped (for reticle/lens)
    has_optic = any(att in primary_attachments for att in ["Reflex Sight", "Red Dot Sight"])
    # AUG default optic doesn't count
    if primary_name == "AUG":
        has_optic = False
    
    # ----- SECONDARY ATTACHMENTS -----
    # Secondary always max 1 attachment
    secondary_attachments = choose_attachments(
        secondary_attachments_available,
        1,
        None,
        secondary_name
    )
    
    # ----- LETHAL -----
    lethal = random.choice(lethals)
    
    # ----- TACTICAL -----
    tactical = random.choice(tacticals)
    
    # ----- EQUIPMENT -----
    equipment_choice = random.choice(equipment)
    
    # ----- COSMETICS (all optional) -----
    camo = random_choice_or_none(camos)
    face_paint = random_choice_or_none(face_paints)
    emblem = random_choice_or_none(emblems)
    
    # Clan Tag (random 4 characters)
    if random_bool():
        chars = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
        clan_tag = "".join(random.choice(chars) for _ in range(4))
    else:
        clan_tag = None
    
    # Reticle, Color, Lens (only if optic is equipped)
    if has_optic:
        reticle = random.choice(reticles)
        reticle_color = random.choice(reticle_colors)
        lens_color = random.choice(lens_colors)
    else:
        reticle = None
        reticle_color = None
        lens_color = None
    
    # Return everything
    return {
        "primary": primary_name,
        "primary_attachments": primary_attachments,
        "secondary": secondary_name,
        "secondary_attachments": secondary_attachments,
        "lethal": lethal,
        "tactical": tactical,
        "equipment": equipment_choice,
        "perk1": perk1,
        "perk2": perk2,
        "perk3": perk3,
        "camo": camo,
        "face_paint": face_paint,
        "emblem": emblem,
        "clan_tag": clan_tag,
        "reticle": reticle,
        "reticle_color": reticle_color,
        "lens_color": lens_color,
        "has_warlord": has_warlord,
        "has_optic": has_optic
    }


# ============================================
# DISPLAY FUNCTIONS
# ============================================

def format_attachments(attachments):
    if not attachments:
        return "None"
    return ", ".join(attachments)

def format_optional(value, default="None"):
    return value if value else default

def display_class(class_data):
    print("\n" + "="*50)
    print("🎯 BO1 CLASS RANDOMIZER")
    print("="*50)
    
    # Show active filter and modes
    filter_display = FILTER_MODES.get(current_filter, "Unknown")
    print(f"📋 Filter: {filter_display}")
    print(f"🔧 Force Attachments: {'ON' if force_attachments_mode else 'OFF'}")
    print(f"🚫 Blacklist: {len(blacklist)} weapons excluded")
    print("="*50)
    
    # Weapons & Attachments
    print(f"\n🔫 PRIMARY: {class_data['primary']}")
    print(f"   Attachments: {format_attachments(class_data['primary_attachments'])}")
    
    print(f"\n🔫 SECONDARY: {class_data['secondary']}")
    print(f"   Attachments: {format_attachments(class_data['secondary_attachments'])}")
    
    # Perks
    print("\n⭐ PERKS")
    print(f"   Perk 1: {class_data['perk1']}")
    print(f"   Perk 2: {class_data['perk2']}")
    print(f"   Perk 3: {class_data['perk3']}")
    
    # Equipment
    print("\n💣 EQUIPMENT")
    print(f"   Lethal: {class_data['lethal']}")
    print(f"   Tactical: {class_data['tactical']}")
    print(f"   Equipment: {class_data['equipment']}")
    
    # Cosmetics
    print("\n🎨 COSMETICS")
    print(f"   Camo: {format_optional(class_data['camo'])}")
    print(f"   Face Paint: {format_optional(class_data['face_paint'])}")
    print(f"   Emblem: {format_optional(class_data['emblem'])}")
    print(f"   Clan Tag: {format_optional(class_data['clan_tag'])}")
    
    if class_data['has_optic']:
        print(f"   Reticle: {class_data['reticle']}")
        print(f"   Reticle Color: {class_data['reticle_color']}")
        print(f"   Lens Color: {class_data['lens_color']}")
    else:
        print("   (No optic equipped - reticle/lens not applicable)")
    
    print("\n" + "="*50)
    print(f"💡 Warlord active: {'Yes' if class_data['has_warlord'] else 'No'}")
    print(f"💡 Optic equipped: {'Yes' if class_data['has_optic'] else 'No'}")
    print("="*50)


# ============================================
# HISTORY TRACKING
# ============================================

class History:
    def __init__(self, max_size=10):
        self.classes = []
        self.max_size = max_size
    
    def add(self, class_data):
        self.classes.append(class_data)
        if len(self.classes) > self.max_size:
            self.classes.pop(0)
    
    def display(self):
        if not self.classes:
            print("\n📜 No classes in history yet.")
            return
        
        print("\n" + "="*50)
        print(f"📜 LAST {len(self.classes)} CLASSES")
        print("="*50)
        
        for i, cls in enumerate(self.classes, 1):
            print(f"\n{i}. {cls['primary']} | {cls['secondary']} | {cls['perk1']}, {cls['perk2']}, {cls['perk3']}")
            print(f"   Attachments: P: {format_attachments(cls['primary_attachments'])} | S: {format_attachments(cls['secondary_attachments'])}")
            print(f"   Equipment: {cls['lethal']} / {cls['tactical']} / {cls['equipment']}")


# ============================================
# FILTER FUNCTIONS
# ============================================

def show_filter_menu():
    """Display filter selection menu"""
    print("\n" + "="*50)
    print("🎯 FILTER SETTINGS")
    print("="*50)
    print("\nCurrent filter:", FILTER_MODES.get(current_filter, "All Weapons"))
    print("\nSelect a filter:")
    
    options = list(FILTER_MODES.keys())
    for i, key in enumerate(options, 1):
        print(f"  {i}. {FILTER_MODES[key]}")
    
    print("  0. Cancel / Keep current")
    print("="*50)

def set_filter(choice):
    """Set the filter based on user choice"""
    global current_filter
    options = list(FILTER_MODES.keys())
    
    if 1 <= choice <= len(options):
        current_filter = options[choice - 1]
        print(f"\n✅ Filter set to: {FILTER_MODES[current_filter]}")
        return True
    else:
        print("\n❌ Invalid choice. Filter unchanged.")
        return False


# ============================================
# BLACKLIST FUNCTIONS
# ============================================

def show_blacklist_menu():
    """Display blacklist management options"""
    print("\n" + "="*50)
    print("🚫 BLACKLIST MANAGEMENT")
    print("="*50)
    print(f"\nBlacklisted weapons ({len(blacklist)}):")
    if blacklist:
        for i, weapon in enumerate(sorted(blacklist), 1):
            print(f"  {i}. {weapon}")
    else:
        print("  (No weapons blacklisted)")
    
    print("\nCommands:")
    print("  b add [weapon]  - Add weapon to blacklist")
    print("  b remove [weapon] - Remove weapon from blacklist")
    print("  b list         - Show blacklist (this menu)")
    print("  b clear        - Clear all blacklisted weapons")
    print("  b back         - Return to main")
    print("="*50)

def handle_blacklist_command(args):
    """Handle blacklist sub-commands"""
    if not args:
        show_blacklist_menu()
        return
    
    cmd = args[0].lower()
    
    if cmd == "list" or cmd == "show":
        show_blacklist_menu()
    
    elif cmd == "clear":
        blacklist.clear()
        print("\n✅ Blacklist cleared!")
    
    elif cmd == "add" and len(args) > 1:
        weapon = " ".join(args[1:])
        # Find matching weapon (case insensitive)
        matched = None
        for w in primary_weapons.keys():
            if w.lower() == weapon.lower():
                matched = w
                break
        if matched:
            blacklist.add(matched)
            print(f"\n❌ Added '{matched}' to blacklist")
        else:
            print(f"\n❌ Weapon '{weapon}' not found!")
    
    elif cmd == "remove" and len(args) > 1:
        weapon = " ".join(args[1:])
        # Find matching weapon (case insensitive)
        matched = None
        for w in primary_weapons.keys():
            if w.lower() == weapon.lower():
                matched = w
                break
        if matched and matched in blacklist:
            blacklist.remove(matched)
            print(f"\n✅ Removed '{matched}' from blacklist")
        elif matched:
            print(f"\n⚠️ '{matched}' is not blacklisted")
        else:
            print(f"\n❌ Weapon '{weapon}' not found!")
    
    elif cmd == "back":
        pass
    
    else:
        print("\n❌ Unknown blacklist command.")
        print("Commands: add, remove, list, clear, back")


# ============================================
# STREAK FUNCTIONS
# ============================================

def generate_streak(count):
    """Generate multiple classes in a row"""
    print("\n" + "="*50)
    print(f"🏃 RANDOM CLASS STREAK ({count} classes)")
    print("="*50)
    
    generated = []
    for i in range(count):
        class_data = generate_class()
        generated.append(class_data)
        print(f"\n--- Class {i+1} ---")
        print(f"🔫 {class_data['primary']} | {class_data['secondary']}")
        print(f"⭐ {class_data['perk1']}, {class_data['perk2']}, {class_data['perk3']}")
        print(f"💣 {class_data['lethal']} / {class_data['tactical']} / {class_data['equipment']}")
        prim_att = format_attachments(class_data['primary_attachments'])
        sec_att = format_attachments(class_data['secondary_attachments'])
        if prim_att != "None" or sec_att != "None":
            print(f"🔧 P: {prim_att} | S: {sec_att}")
    
    print("\n" + "="*50)
    print(f"✅ Generated {count} classes!")
    return generated


# ============================================
# MAIN PROGRAM
# ============================================

def main():
    history = History()
    global current_filter, force_attachments_mode
    
    print("="*50)
    print("🎯 BO1 CLASS RANDOMIZER 🎯")
    print("="*50)
    print("\nCommands:")
    print("  [Enter]  - Generate new class")
    print("  [f]      - Change filter (weapon type)")
    print("  [b]      - Blacklist weapons (add/remove/view)")
    print("  [a]      - Toggle Force Attachments mode")
    print("  [s]      - Show Stat Tracker")
    print("  [s reset] - Reset Stat Tracker")
    print("  [r]      - Random class streak (generate multiple)")
    print("  [h]      - Show history")
    print("  [q]      - Quit")
    
    print(f"\n📋 Current filter: {FILTER_MODES[current_filter]}")
    print(f"🔧 Force Attachments: {'ON' if force_attachments_mode else 'OFF'}")
    print(f"🚫 Blacklist: {len(blacklist)} weapons excluded")
    
    while True:
        user_input = input("\n> ").strip()
        
        if not user_input:  # Enter key
            class_data = generate_class()
            history.add(class_data)
            update_stats(class_data)  # Track stats
            display_class(class_data)
            continue
        
        parts = user_input.split()
        cmd = parts[0].lower()
        
        if cmd == 'q':
            print("\nGoodbye! 🎯")
            break
        
        elif cmd == 'h':
            history.display()
            continue
        
        elif cmd == 'f':
            show_filter_menu()
            try:
                choice = input("\nEnter number: ").strip()
                if choice == '0':
                    print("Filter unchanged.")
                    continue
                set_filter(int(choice))
            except ValueError:
                print("❌ Please enter a valid number.")
            continue
        
        elif cmd == 'b':
            handle_blacklist_command(parts[1:] if len(parts) > 1 else [])
            continue
        
        elif cmd == 'a':
            force_attachments_mode = not force_attachments_mode
            status = "ON" if force_attachments_mode else "OFF"
            print(f"\n🔧 Force Attachments mode: {status}")
            continue
        
        elif cmd == 's':
            if len(parts) > 1 and parts[1].lower() == 'reset':
                reset_stats()
            else:
                display_stats()
            continue
        
        elif cmd == 'r':
            try:
                count = int(input("\nHow many classes to generate? (1-20): ").strip())
                count = max(1, min(20, count))
                classes = generate_streak(count)
                # Add to history and stats
                for cls in classes:
                    history.add(cls)
                    update_stats(cls)
            except ValueError:
                print("❌ Please enter a valid number.")
            continue
        
        else:
            print(f"❌ Unknown command: '{cmd}'")
            print("Type [h] for help")
            continue


# ============================================
# RUN
# ============================================

if __name__ == "__main__":
    main()