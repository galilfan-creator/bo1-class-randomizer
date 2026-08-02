import random
from collections import defaultdict

# ============================================
# EMOJI TOGGLE
# ============================================

show_emojis = True  # Toggle emojis ON/OFF

def emoji(text, emoji_char=""):
    """Return text with or without emoji based on toggle"""
    if show_emojis:
        return f"{emoji_char} {text}"
    return text

def emoji_only(emoji_char):
    """Return emoji or empty string based on toggle"""
    return emoji_char if show_emojis else ""

# ============================================
# DATA DEFINITIONS
# ============================================

# ----- PRIMARY WEAPONS (31) -----
primary_weapons = {
    "M16": {"category": "AR", "attachments": ["Extended Mag", "Dual Mag", "ACOG Scope", "Infrared Scope", "Reflex Sight", "Red Dot Sight", "Masterkey", "Flamethrower", "Suppressor", "Grenade Launcher"]},
    "Enfield": {"category": "AR", "attachments": ["Extended Mag", "Dual Mag", "ACOG Scope", "Infrared Scope", "Reflex Sight", "Red Dot Sight", "Masterkey", "Flamethrower", "Suppressor", "Grenade Launcher"]},
    "M14": {"category": "AR", "attachments": ["Extended Mag", "Grip", "ACOG Scope", "Infrared Scope", "Reflex Sight", "Red Dot Sight", "Masterkey", "Flamethrower", "Suppressor", "Grenade Launcher"]},
    "Famas": {"category": "AR", "attachments": ["Extended Mag", "Dual Mag", "ACOG Scope", "Infrared Scope", "Reflex Sight", "Red Dot Sight", "Masterkey", "Flamethrower", "Suppressor", "Grenade Launcher"]},
    "Galil": {"category": "AR", "attachments": ["Extended Mag", "Dual Mag", "ACOG Scope", "Infrared Scope", "Reflex Sight", "Red Dot Sight", "Masterkey", "Flamethrower", "Suppressor", "Grenade Launcher"]},
    "AUG": {"category": "AR", "attachments": ["Extended Mag", "Dual Mag", "ACOG Scope", "Infrared Scope", "Reflex Sight", "Red Dot Sight", "Masterkey", "Flamethrower", "Suppressor", "Grenade Launcher"]},
    "FN FAL": {"category": "AR", "attachments": ["Extended Mag", "Dual Mag", "ACOG Scope", "Infrared Scope", "Reflex Sight", "Red Dot Sight", "Masterkey", "Flamethrower", "Suppressor", "Grenade Launcher"]},
    "AK-47": {"category": "AR", "attachments": ["Extended Mag", "Dual Mag", "ACOG Scope", "Infrared Scope", "Reflex Sight", "Red Dot Sight", "Masterkey", "Flamethrower", "Suppressor", "Grenade Launcher"]},
    "Commando": {"category": "AR", "attachments": ["Extended Mag", "Dual Mag", "ACOG Scope", "Infrared Scope", "Reflex Sight", "Red Dot Sight", "Masterkey", "Flamethrower", "Suppressor", "Grenade Launcher"]},
    "G11": {"category": "AR", "attachments": ["Low Power Scope", "Variable Zoom"], "special_rule": "CANNOT USE BOTH"},
    "MP5K": {"category": "SMG", "attachments": ["Extended Mag", "ACOG Scope", "Red Dot Sight", "Reflex Sight", "Suppressor", "Rapid Fire"]},
    "Scorpion": {"category": "SMG", "attachments": ["Extended Mag", "Grip", "Dual Wield", "Suppressor", "Rapid Fire"]},
    "MAC-11": {"category": "SMG", "attachments": ["Extended Mag", "Red Dot Sight", "Reflex Sight", "Grip", "Dual Wield", "Suppressor", "Rapid Fire"]},
    "AK-74u": {"category": "SMG", "attachments": ["Extended Mag", "Dual Mag", "ACOG Scope", "Red Dot Sight", "Reflex Sight", "Grip", "Suppressor", "Grenade Launcher", "Rapid Fire"]},
    "Uzi": {"category": "SMG", "attachments": ["Extended Mag", "ACOG Scope", "Red Dot Sight", "Reflex Sight", "Grip", "Suppressor", "Rapid Fire"]},
    "PM-63": {"category": "SMG", "attachments": ["Extended Mag", "Grip", "Dual Wield", "Rapid Fire"]},
    "MPL": {"category": "SMG", "attachments": ["Dual Mag", "ACOG Scope", "Red Dot Sight", "Reflex Sight", "Grip", "Suppressor", "Rapid Fire"]},
    "Spectre": {"category": "SMG", "attachments": ["Extended Mag", "ACOG Scope", "Red Dot Sight", "Reflex Sight", "Grip", "Suppressor", "Rapid Fire"]},
    "Kiparis": {"category": "SMG", "attachments": ["Extended Mag", "ACOG Scope", "Red Dot Sight", "Reflex Sight", "Grip", "Dual Wield", "Suppressor", "Rapid Fire"]},
    "HK21": {"category": "LMG", "attachments": ["Extended Mag", "ACOG Scope", "Red Dot Sight", "Reflex Sight", "Infrared Scope"]},
    "RPK": {"category": "LMG", "attachments": ["Drum Mag", "Dual Mag", "ACOG Scope", "Red Dot Sight", "Reflex Sight", "Infrared Scope"]},
    "M60": {"category": "LMG", "attachments": ["Extended Mag", "ACOG Scope", "Red Dot Sight", "Reflex Sight", "Grip", "Infrared Scope"]},
    "Stoner63": {"category": "LMG", "attachments": ["Extended Mag", "ACOG Scope", "Red Dot Sight", "Reflex Sight", "Infrared Scope"]},
    "Dragunov": {"category": "Sniper", "attachments": ["Extended Mag", "ACOG Scope", "Infrared Scope", "Suppressor", "Variable Zoom"]},
    "WA2000": {"category": "Sniper", "attachments": ["Extended Mag", "ACOG Scope", "Infrared Scope", "Suppressor", "Variable Zoom"]},
    "L96A1": {"category": "Sniper", "attachments": ["Extended Mag", "ACOG Scope", "Infrared Scope", "Suppressor", "Variable Zoom"]},
    "PSG1": {"category": "Sniper", "attachments": ["Extended Mag", "ACOG Scope", "Infrared Scope", "Suppressor", "Variable Zoom"]},
    "Olympia": {"category": "Shotgun", "attachments": []},
    "Stakeout": {"category": "Shotgun", "attachments": ["Grip"]},
    "SPAS-12": {"category": "Shotgun", "attachments": ["Suppressor"]},
    "HS-10": {"category": "Shotgun", "attachments": ["Dual Wield"]}
}

# ----- SECONDARY WEAPONS (11) -----
secondary_weapons = {
    "ASP": {"category": "Pistol", "attachments": ["Dual Wield"]},
    "M1911": {"category": "Pistol", "attachments": ["Upgraded Iron Sights", "Extended Mag", "Dual Wield", "Suppressor"]},
    "Makarov": {"category": "Pistol", "attachments": ["Upgraded Iron Sights", "Extended Mag", "Dual Wield", "Suppressor"]},
    "Python": {"category": "Pistol", "attachments": ["ACOG Scope", "Snub Nose", "Speed Reloader", "Dual Wield"]},
    "CZ75": {"category": "Pistol", "attachments": ["Upgraded Iron Sights", "Extended Mag", "Dual Wield", "Suppressor", "Full-Auto Upgrade"]},
    "M72 LAW": {"category": "Launcher", "attachments": []},
    "RPG-7": {"category": "Launcher", "attachments": []},
    "Strela-3": {"category": "Launcher", "attachments": []},
    "China Lake": {"category": "Launcher", "attachments": []},
    "Crossbow": {"category": "Special", "attachments": []},
    "Ballistic Knife": {"category": "Special", "attachments": []}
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

# ----- MAPS (Base + DLC) -----
base_maps = [
    "Array", "Cracked", "Crisis", "Firing Range", "Grid", "Hanoi",
    "Havana", "Jungle", "Launch", "Nuketown", "Radiation", "Summit",
    "Villa", "WMD"
]

dlc_maps = {
    "First Strike": ["Discovery", "Stadium", "Kowloon", "Berlin Wall"],
    "Escalation": ["Hotel", "Convoy", "Stockpile", "Zoo"],
    "Annihilation": ["Hangar 18", "Drive-In", "Silo", "Hazard"],
    "Rezurrection": ["Moon"]
}

dlc_enabled = {
    "First Strike": True,
    "Escalation": True,
    "Annihilation": True,
    "Rezurrection": True
}

# ----- SCORESTREAKS -----
scorestreaks = [
    "RC-XD", "Spy Plane", "Counter-Spy Plane", "SAM Turret",
    "Care Package", "Napalm Strike", "Sentry Gun", "Mortar Team",
    "Attack Helicopter", "Valkyrie Rockets", "Blackbird",
    "Rolling Thunder", "Chopper Gunner", "Gunship", "Dogs"
]

# ----- COSMETICS -----
camos = ["Dusty", "Olive", "Ice", "Red", "Sahara", "Nevada", "Tiger", "ERDL", "Warsaw", "Berlin", "Yukon", "Siberia", "Flora", "Woodland", "Gold"]
face_paints = ["Clean", "Stalker", "Highlander", "Banshee", "Mantis", "Sidewinder", "Militia", "Apache", "Zulu", "Sandman", "Dutch", "Blitz", "Smoke", "Ranger", "Death", "Black Widow", "Jester", "Reaper", "Lion", "Dragon", "Spider", "Demon"]
reticles = ["Dots", "Semi-Circles", "Lines with Dot", "Hollow Circle", "Smiley Face", "Arrows Vertical", "Arrows Horizontal", "Arrows With Dot", "Bones", "Burst", "Circle Within a Circle", "Circle", "Circle Outline", "Circle Outline with Dot", "Circle With Cross-hairs", "Circle With Outer Lines", "Circle With Inner Lines", "Circle With Arrows", "Circle With Triangles", "Outer Cross-hairs", "Small Cross-hairs", "Large Cross-hairs", "Cross-hairs", "Cross-hairs With Dot", "Diamond", "Diamond Outline", "Heart", "Radiation", "Skull", "Square", "Square Outline", "Square With Cross-hairs", "Star", "Three Dots", "Treyarch", "Triangle", "Outer Triangles", "X", "X With Dot", "Yin Yang"]
reticle_colors = ["Green", "Blue", "Purple", "Teal", "Yellow", "Orange"]
lens_colors = ["Red", "Green", "Blue", "Yellow", "Orange"]
emblems = ["Eagle", "Skull", "Star", "Cross", "Shield", "Sword", "Wings", "Crown", "Dragon", "Wolf", "Lightning", "Anchor", "Tiger", "Snake", "Phoenix"]


# ============================================
# BLACKLIST SYSTEM (ADVANCED)
# ============================================

# Blacklist categories: each category has a set of blacklisted items
blacklist_data = {
    "maps": set(),
    "scorestreaks": set(),
    "primaries": set(),
    "secondaries": set(),
    "perk1": set(),
    "perk2": set(),
    "perk3": set(),
    "lethals": set(),
    "tacticals": set(),
    "equipment": set(),
    "camos": set(),
    "face_paints": set(),
    "emblems": set(),
    "reticles": set(),
    "reticle_colors": set(),
    "lens_colors": set()
}

# Blacklist mode: "simple" or "advanced"
blacklist_mode = "simple"

def get_blacklist_count():
    """Get total number of blacklisted items across all categories"""
    total = 0
    for category in blacklist_data.values():
        total += len(category)
    return total

def is_blacklisted(item, category):
    """Check if an item is blacklisted in a specific category"""
    if category in blacklist_data:
        return item in blacklist_data[category]
    return False

def toggle_blacklist_item(item, category):
    """Toggle an item in a specific category"""
    if category not in blacklist_data:
        return False, "Unknown category"
    
    if item in blacklist_data[category]:
        blacklist_data[category].remove(item)
        return True, f"Removed '{item}' from {category}"
    else:
        blacklist_data[category].add(item)
        return True, f"Added '{item}' to {category}"

def get_all_items_by_category(category):
    """Get all available items for a category"""
    if category == "maps":
        return base_maps + [m for maps in dlc_maps.values() for m in maps]
    elif category == "scorestreaks":
        return scorestreaks
    elif category == "primaries":
        return list(primary_weapons.keys())
    elif category == "secondaries":
        return list(secondary_weapons.keys())
    elif category == "perk1":
        return perk1_list
    elif category == "perk2":
        return perk2_list
    elif category == "perk3":
        return perk3_list
    elif category == "lethals":
        return lethals
    elif category == "tacticals":
        return tacticals
    elif category == "equipment":
        return equipment
    elif category == "camos":
        return camos
    elif category == "face_paints":
        return face_paints
    elif category == "emblems":
        return emblems
    elif category == "reticles":
        return reticles
    elif category == "reticle_colors":
        return reticle_colors
    elif category == "lens_colors":
        return lens_colors
    return []

def show_blacklist_menu():
    """Main blacklist menu"""
    print("\n" + "="*50)
    print(f"{emoji_only('🚫')} BLACKLIST MENU")
    print("="*50)
    print(f"\nMode: {blacklist_mode.upper()}")
    print(f"Total blacklisted items: {get_blacklist_count()}")
    print("\nCategories:")
    categories = list(blacklist_data.keys())
    for i, cat in enumerate(categories, 1):
        count = len(blacklist_data[cat])
        print(f"  {i}. {cat}: {count} items blacklisted")
    
    print("\nCommands:")
    print("  [number]  - View/edit a category")
    print("  m         - Toggle mode (Simple/Advanced)")
    print("  clear     - Clear ALL blacklist items")
    print("  back      - Return to main")
    print("="*50)

def show_category_menu(category):
    """Show items in a specific category for blacklisting"""
    items = get_all_items_by_category(category)
    if not items:
        print(f"\n⚠️ No items found in '{category}'")
        return
    
    print(f"\n" + "="*50)
    print(f"{emoji_only('📋')} BLACKLIST: {category.upper()}")
    print("="*50)
    print(f"Blacklisted: {len(blacklist_data[category])}/{len(items)}")
    print("\nItems:")
    
    for i, item in enumerate(items, 1):
        status = "🚫" if item in blacklist_data[category] else "  "
        print(f"  {status} {i}. {item}")
    
    print("\nCommands:")
    print("  [number]  - Toggle item ON/OFF")
    print("  all       - Blacklist ALL items")
    print("  none      - Clear ALL from this category")
    print("  back      - Return to blacklist menu")
    print("="*50)

def handle_category_selection(category, choice):
    """Handle item toggling in a category"""
    items = get_all_items_by_category(category)
    if not items:
        return
    
    if choice.lower() == "all":
        for item in items:
            blacklist_data[category].add(item)
        print(f"\n✅ All items in '{category}' blacklisted!")
        return
    
    if choice.lower() == "none":
        blacklist_data[category].clear()
        print(f"\n✅ All items in '{category}' cleared from blacklist!")
        return
    
    try:
        idx = int(choice) - 1
        if 0 <= idx < len(items):
            item = items[idx]
            added, msg = toggle_blacklist_item(item, category)
            print(f"\n{msg}")
        else:
            print("\n❌ Invalid selection.")
    except ValueError:
        print("\n❌ Please enter a valid number.")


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

def get_filtered_primary_list():
    """Return list of primary weapon names based on current filter AND blacklist"""
    if current_filter == "all":
        all_weapons = list(primary_weapons.keys())
    else:
        filtered = []
        for name, data in primary_weapons.items():
            if data["category"].lower() == current_filter:
                filtered.append(name)
        all_weapons = filtered
    
    # Remove blacklisted weapons (if in simple mode, use old behavior)
    if blacklist_mode == "simple":
        # Simple mode: use the old blacklist (backwards compatible)
        # For now, we use the primaries blacklist
        available = [w for w in all_weapons if w not in blacklist_data["primaries"]]
    else:
        # Advanced mode: use the category blacklist
        available = [w for w in all_weapons if w not in blacklist_data["primaries"]]
    
    if not available:
        print(f"⚠️ All weapons in filter are blacklisted! Using all weapons.")
        all_weapons_full = list(primary_weapons.keys())
        return [w for w in all_weapons_full if w not in blacklist_data["primaries"]]
    
    return available


# ============================================
# FORCE ATTACHMENTS MODE
# ============================================

# Options: "off", "min1", "exact1", "exact2"
force_attachments_mode = "off"

def get_force_attachments_status():
    """Get readable status of force attachments mode"""
    statuses = {
        "off": "OFF (Normal 50%)",
        "min1": "Min 1 (At least 1 attachment)",
        "exact1": "Exactly 1 attachment",
        "exact2": "Exactly 2 attachments (Warlord still applies)"
    }
    return statuses.get(force_attachments_mode, "OFF")

def show_force_attachments_menu():
    """Menu for force attachments options"""
    print("\n" + "="*50)
    print(f"{emoji_only('🔧')} FORCE ATTACHMENTS MODE")
    print("="*50)
    print(f"\nCurrent: {get_force_attachments_status()}")
    print("\nSelect mode:")
    print("  1. OFF (Normal 50% chance)")
    print("  2. Min 1 (Always at least 1 attachment)")
    print("  3. Exactly 1 (Always exactly 1 attachment)")
    print("  4. Exactly 2 (Always exactly 2 attachments)")
    print("  0. Cancel")
    print("="*50)


# ============================================
# STAT TRACKER
# ============================================

stats = {
    "maps": defaultdict(int),
    "scorestreaks": defaultdict(int),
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
    global total_classes_generated
    total_classes_generated += 1
    
    stats["maps"][class_data["map"]] += 1
    for streak in class_data["scorestreaks"]:
        stats["scorestreaks"][streak] += 1
    stats["primaries"][class_data["primary"]] += 1
    stats["secondaries"][class_data["secondary"]] += 1
    stats["perk1"][class_data["perk1"]] += 1
    stats["perk2"][class_data["perk2"]] += 1
    stats["perk3"][class_data["perk3"]] += 1
    stats["lethals"][class_data["lethal"]] += 1
    stats["tacticals"][class_data["tactical"]] += 1
    stats["equipment"][class_data["equipment"]] += 1
    
    stats["camos"][class_data["camo"] if class_data["camo"] else "None"] += 1
    stats["face_paints"][class_data["face_paint"] if class_data["face_paint"] else "None"] += 1
    stats["emblems"][class_data["emblem"] if class_data["emblem"] else "None"] += 1
    stats["reticles"][class_data["reticle"] if class_data["reticle"] else "None"] += 1
    stats["reticle_colors"][class_data["reticle_color"] if class_data["reticle_color"] else "None"] += 1
    stats["lens_colors"][class_data["lens_color"] if class_data["lens_color"] else "None"] += 1

def display_stats():
    if total_classes_generated == 0:
        print("\n📊 No classes generated yet!")
        return
    
    print("\n" + "="*50)
    print(f"{emoji_only('📊')} STAT TRACKER")
    print("="*50)
    print(f"Total classes generated: {total_classes_generated}")
    print("="*50)
    
    categories = [
        ("Maps", "maps"),
        ("Scorestreaks", "scorestreaks"),
        ("Primary Weapons", "primaries"),
        ("Secondary Weapons", "secondaries"),
        ("Perk 1", "perk1"),
        ("Perk 2", "perk2"),
        ("Perk 3", "perk3"),
        ("Lethals", "lethals"),
        ("Tacticals", "tacticals"),
        ("Equipment", "equipment"),
        ("Camos", "camos"),
        ("Face Paints", "face_paints"),
        ("Emblems", "emblems"),
        ("Reticles", "reticles"),
        ("Reticle Colors", "reticle_colors"),
        ("Lens Colors", "lens_colors")
    ]
    
    for label, key in categories:
        data = stats[key]
        if not data:
            continue
        
        sorted_items = sorted(data.items(), key=lambda x: x[1], reverse=True)
        top_items = sorted_items[:5]
        
        print(f"\n{label}:")
        for i, (item, count) in enumerate(top_items, 1):
            percentage = (count / total_classes_generated) * 100
            print(f"  {i}. {item}: {count} ({percentage:.1f}%)")

def reset_stats():
    global total_classes_generated
    for key in stats:
        stats[key].clear()
    total_classes_generated = 0
    print("\n✅ Stats reset!")


# ============================================
# HELPER FUNCTIONS
# ============================================

def random_bool():
    return random.choice([True, False])

def random_choice_or_none(items):
    if random_bool():
        return random.choice(items)
    return None

def get_all_maps():
    """Return list of all enabled maps based on DLC toggle AND blacklist"""
    maps = base_maps.copy()
    for pack, enabled in dlc_enabled.items():
        if enabled:
            maps.extend(dlc_maps[pack])
    
    # Remove blacklisted maps (if any)
    if blacklist_mode == "advanced" or blacklist_mode == "simple":
        # In both modes, use the maps blacklist
        maps = [m for m in maps if m not in blacklist_data["maps"]]
    
    if not maps:
        print("⚠️ All maps are blacklisted! Using all maps.")
        all_maps = base_maps.copy()
        for pack, enabled in dlc_enabled.items():
            if enabled:
                all_maps.extend(dlc_maps[pack])
        return all_maps
    
    return maps

def get_filtered_primaries():
    """Get primary weapons with blacklist applied"""
    if current_filter == "all":
        all_weapons = list(primary_weapons.keys())
    else:
        all_weapons = [name for name, data in primary_weapons.items() 
                      if data["category"].lower() == current_filter]
    
    # Remove blacklisted primaries
    available = [w for w in all_weapons if w not in blacklist_data["primaries"]]
    
    if not available:
        print("⚠️ All weapons in filter are blacklisted! Using all weapons.")
        return [w for w in list(primary_weapons.keys()) if w not in blacklist_data["primaries"]]
    
    return available

def get_filtered_items(items, category):
    """Get items with blacklist applied for any category"""
    if category not in blacklist_data:
        return items
    
    available = [item for item in items if item not in blacklist_data[category]]
    
    if not available:
        print(f"⚠️ All items in {category} are blacklisted! Using all.")
        return items
    
    return available


# ============================================
# ATTACHMENT SELECTION
# ============================================

def choose_attachments(available_attachments, max_attachments, special_rule=None, weapon_name=None):
    if not available_attachments or max_attachments == 0:
        return []
    
    # Force Attachments Mode
    if force_attachments_mode == "off":
        # Normal: 50% chance
        if not random_bool():
            return []
        # Determine how many attachments (1 or 2 if Warlord)
        if max_attachments == 2:
            max_attachments = 1 if random_bool() else 2
        else:
            max_attachments = 1
    
    elif force_attachments_mode == "min1":
        # Always at least 1
        if max_attachments == 2:
            max_attachments = 1 if random_bool() else 2
        else:
            max_attachments = 1
    
    elif force_attachments_mode == "exact1":
        max_attachments = 1
    
    elif force_attachments_mode == "exact2":
        max_attachments = 2
    
    selected = []
    temp = available_attachments.copy()
    
    while len(selected) < max_attachments and temp:
        choice = random.choice(temp)
        temp.remove(choice)
        
        valid = True
        
        if choice == "Dual Wield":
            return [choice]
        
        optic_attachments = ["ACOG Scope", "Infrared Scope", "Reflex Sight", "Red Dot Sight", "Low Power Scope", "Variable Zoom"]
        underbarrel_attachments = ["Masterkey", "Flamethrower", "Grenade Launcher", "Grip"]
        
        is_optic = choice in optic_attachments
        is_underbarrel = choice in underbarrel_attachments
        
        for s in selected:
            s_optic = s in optic_attachments
            s_under = s in underbarrel_attachments
            
            if (is_optic and s_under) or (is_underbarrel and s_optic):
                valid = False
            if is_underbarrel and s_under:
                valid = False
            if is_optic and s_optic:
                valid = False
        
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
    # ----- PRIMARY -----
    primary_list = get_filtered_primaries()
    primary_name = random.choice(primary_list)
    primary_data = primary_weapons[primary_name]
    primary_attachments_available = primary_data["attachments"]
    primary_special_rule = primary_data.get("special_rule", None)
    
    # ----- SECONDARY -----
    sec_list = get_filtered_items(list(secondary_weapons.keys()), "secondaries")
    secondary_name = random.choice(sec_list)
    secondary_data = secondary_weapons[secondary_name]
    secondary_attachments_available = secondary_data["attachments"]
    
    # ----- PERKS -----
    perk1_list_filtered = get_filtered_items(perk1_list, "perk1")
    perk2_list_filtered = get_filtered_items(perk2_list, "perk2")
    perk3_list_filtered = get_filtered_items(perk3_list, "perk3")
    
    perk1 = random.choice(perk1_list_filtered)
    perk2 = random.choice(perk2_list_filtered)
    perk3 = random.choice(perk3_list_filtered)
    
    while perk2 == perk1:
        perk2 = random.choice(perk2_list_filtered)
    while perk3 == perk1 or perk3 == perk2:
        perk3 = random.choice(perk3_list_filtered)
    
    has_warlord = (perk2 == "Warlord")
    
    # ----- PRIMARY ATTACHMENTS -----
    max_primary_attachments = 2 if has_warlord else 1
    primary_attachments = choose_attachments(
        primary_attachments_available, 
        max_primary_attachments,
        primary_special_rule,
        primary_name
    )
    
    has_optic = any(att in primary_attachments for att in ["Reflex Sight", "Red Dot Sight"])
    if primary_name == "AUG":
        has_optic = False
    
    # ----- SECONDARY ATTACHMENTS -----
    secondary_attachments = choose_attachments(
        secondary_attachments_available,
        1,
        None,
        secondary_name
    )
    
    # ----- EQUIPMENT -----
    lethal = random.choice(get_filtered_items(lethals, "lethals"))
    tactical = random.choice(get_filtered_items(tacticals, "tacticals"))
    equipment_choice = random.choice(get_filtered_items(equipment, "equipment"))
    
    # ----- MAP -----
    available_maps = get_all_maps()
    map_choice = random.choice(available_maps)
    
    # ----- SCORESTREAKS -----
    streak_pool = get_filtered_items(scorestreaks, "scorestreaks")
    chosen_streaks = []
    temp_pool = streak_pool.copy()
    for _ in range(3):
        if temp_pool:
            choice = random.choice(temp_pool)
            chosen_streaks.append(choice)
            temp_pool.remove(choice)
    
    # ----- COSMETICS -----
    camo = random_choice_or_none(get_filtered_items(camos, "camos"))
    face_paint = random_choice_or_none(get_filtered_items(face_paints, "face_paints"))
    emblem = random_choice_or_none(get_filtered_items(emblems, "emblems"))
    
    if random_bool():
        chars = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
        clan_tag = "".join(random.choice(chars) for _ in range(4))
    else:
        clan_tag = None
    
    if has_optic:
        reticle = random.choice(get_filtered_items(reticles, "reticles"))
        reticle_color = random.choice(get_filtered_items(reticle_colors, "reticle_colors"))
        lens_color = random.choice(get_filtered_items(lens_colors, "lens_colors"))
    else:
        reticle = None
        reticle_color = None
        lens_color = None
    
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
        "map": map_choice,
        "scorestreaks": chosen_streaks,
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
    return "None" if not attachments else ", ".join(attachments)

def format_optional(value):
    return value if value else "None"

def format_scorestreaks(streaks):
    return ", ".join(streaks)

def get_dlc_status():
    enabled = [pack for pack, enabled in dlc_enabled.items() if enabled]
    return "None (Base maps only)" if not enabled else ", ".join(enabled)

def display_class(class_data):
    print("\n" + "="*50)
    print(f"{emoji_only('🎯')} BO1 CLASS RANDOMIZER")
    print("="*50)
    
    filter_display = FILTER_MODES.get(current_filter, "Unknown")
    print(f"Filter: {filter_display}")
    print(f"Force Attachments: {get_force_attachments_status()}")
    print(f"Blacklist Mode: {blacklist_mode.upper()} ({get_blacklist_count()} items)")
    print(f"DLC Enabled: {get_dlc_status()}")
    print("="*50)
    
    print(f"\n{emoji_only('🗺️')} MAP: {class_data['map']}")
    
    print(f"\n{emoji_only('🔫')} PRIMARY: {class_data['primary']}")
    print(f"   Attachments: {format_attachments(class_data['primary_attachments'])}")
    
    print(f"\n{emoji_only('🔫')} SECONDARY: {class_data['secondary']}")
    print(f"   Attachments: {format_attachments(class_data['secondary_attachments'])}")
    
    print(f"\n{emoji_only('⭐')} PERKS")
    print(f"   Perk 1: {class_data['perk1']}")
    print(f"   Perk 2: {class_data['perk2']}")
    print(f"   Perk 3: {class_data['perk3']}")
    
    print(f"\n{emoji_only('💥')} SCORESTREAKS")
    for i, streak in enumerate(class_data['scorestreaks'], 1):
        print(f"   {i}. {streak}")
    
    print(f"\n{emoji_only('💣')} EQUIPMENT")
    print(f"   Lethal: {class_data['lethal']}")
    print(f"   Tactical: {class_data['tactical']}")
    print(f"   Equipment: {class_data['equipment']}")
    
    print(f"\n{emoji_only('🎨')} COSMETICS")
    print(f"   Camo: {format_optional(class_data['camo'])}")
    print(f"   Face Paint: {format_optional(class_data['face_paint'])}")
    print(f"   Emblem: {format_optional(class_data['emblem'])}")
    print(f"   Clan Tag: {format_optional(class_data['clan_tag'])}")
    
    if class_data['has_optic']:
        print(f"   Reticle: {class_data['reticle']}")
        print(f"   Reticle Color: {class_data['reticle_color']}")
        print(f"   Lens Color: {class_data['lens_color']}")
    else:
        print("   (No optic equipped)")
    
    print("\n" + "="*50)
    print(f"Warlord: {'Yes' if class_data['has_warlord'] else 'No'}")
    print(f"Optic: {'Yes' if class_data['has_optic'] else 'No'}")
    print("="*50)


# ============================================
# HISTORY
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
            print(f"\n{i}. Map: {cls['map']}")
            print(f"   Primary: {cls['primary']} | Secondary: {cls['secondary']}")
            print(f"   Perks: {cls['perk1']}, {cls['perk2']}, {cls['perk3']}")
            print(f"   Streaks: {format_scorestreaks(cls['scorestreaks'])}")
            print(f"   Attachments: P: {format_attachments(cls['primary_attachments'])} | S: {format_attachments(cls['secondary_attachments'])}")


# ============================================
# MENU FUNCTIONS
# ============================================

def show_filter_menu():
    print("\n" + "="*50)
    print(f"{emoji_only('🎯')} FILTER SETTINGS")
    print("="*50)
    print(f"\nCurrent filter: {FILTER_MODES.get(current_filter, 'All Weapons')}")
    print("\nSelect a filter:")
    options = list(FILTER_MODES.keys())
    for i, key in enumerate(options, 1):
        print(f"  {i}. {FILTER_MODES[key]}")
    print("  0. Cancel")
    print("="*50)

def show_dlc_menu():
    print("\n" + "="*50)
    print(f"{emoji_only('🗺️')} DLC TOGGLE")
    print("="*50)
    print("\nToggle DLC packs ON/OFF:")
    packs = list(dlc_enabled.keys())
    for i, pack in enumerate(packs, 1):
        status = "ON" if dlc_enabled[pack] else "OFF"
        print(f"  {i}. {pack}: {status}")
    print("  0. Back")
    print("="*50)


# ============================================
# MAIN PROGRAM
# ============================================

def main():
    history = History()
    global current_filter, force_attachments_mode, blacklist_mode, show_emojis
    
    print("="*50)
    print("🎯 BO1 CLASS RANDOMIZER 🎯")
    print("="*50)
    print("\nCommands:")
    print("  [Enter]  - Generate new class")
    print("  [f]      - Filter (weapon type)")
    print("  [b]      - Blacklist (Simple/Advanced)")
    print("  [a]      - Force Attachments (with options)")
    print("  [d]      - DLC Toggle")
    print("  [s]      - Stat Tracker")
    print("  [s reset] - Reset Stats")
    print("  [r]      - Random Class Streak")
    print("  [h]      - History")
    print("  [e]      - Toggle Emojis ON/OFF")
    print("  [q]      - Quit")
    
    while True:
        user_input = input("\n> ").strip()
        
        if not user_input:
            class_data = generate_class()
            history.add(class_data)
            update_stats(class_data)
            display_class(class_data)
            continue
        
        parts = user_input.split()
        cmd = parts[0].lower()
        
        if cmd == 'q':
            print("\nGoodbye!")
            break
        
        elif cmd == 'h':
            history.display()
            continue
        
        elif cmd == 'f':
            show_filter_menu()
            try:
                choice = input("\nEnter number: ").strip()
                if choice == '0':
                    continue
                options = list(FILTER_MODES.keys())
                idx = int(choice) - 1
                if 0 <= idx < len(options):
                    current_filter = options[idx]
                    print(f"\n✅ Filter set to: {FILTER_MODES[current_filter]}")
            except ValueError:
                print("❌ Invalid input.")
            continue
        
        elif cmd == 'd':
            show_dlc_menu()
            try:
                choice = input("\nEnter number: ").strip()
                if choice == '0':
                    continue
                idx = int(choice) - 1
                packs = list(dlc_enabled.keys())
                if 0 <= idx < len(packs):
                    pack = packs[idx]
                    dlc_enabled[pack] = not dlc_enabled[pack]
                    status = "ON" if dlc_enabled[pack] else "OFF"
                    print(f"\n✅ {pack}: {status}")
            except ValueError:
                print("❌ Invalid input.")
            continue
        
        elif cmd == 'e':
            show_emojis = not show_emojis
            print(f"\n✅ Emojis: {'ON' if show_emojis else 'OFF'}")
            continue
        
        elif cmd == 'a':
            show_force_attachments_menu()
            try:
                choice = input("\nSelect mode: ").strip()
                modes = ["off", "min1", "exact1", "exact2"]
                if choice == '0':
                    continue
                idx = int(choice) - 1
                if 0 <= idx < len(modes):
                    force_attachments_mode = modes[idx]
                    print(f"\n✅ Force Attachments: {get_force_attachments_status()}")
            except ValueError:
                print("❌ Invalid input.")
            continue
        
        elif cmd == 'b':
            if not parts[1:] or parts[1].lower() == 'menu':
                show_blacklist_menu()
                try:
                    choice = input("\n> ").strip()
                    if choice.lower() == 'm':
                        if blacklist_mode == "simple":
                            blacklist_mode = "advanced"
                            print("\n✅ Blacklist mode: ADVANCED")
                        else:
                            blacklist_mode = "simple"
                            print("\n✅ Blacklist mode: SIMPLE")
                        continue
                    elif choice.lower() == 'clear':
                        for cat in blacklist_data:
                            blacklist_data[cat].clear()
                        print("\n✅ All blacklists cleared!")
                        continue
                    elif choice.lower() == 'back':
                        continue
                    else:
                        try:
                            idx = int(choice) - 1
                            categories = list(blacklist_data.keys())
                            if 0 <= idx < len(categories):
                                cat = categories[idx]
                                show_category_menu(cat)
                                sub_choice = input("\n> ").strip()
                                if sub_choice.lower() == 'back':
                                    continue
                                handle_category_selection(cat, sub_choice)
                        except ValueError:
                            print("❌ Invalid input.")
                except:
                    pass
            continue
        
        elif cmd == 's':
            if len(parts) > 1 and parts[1].lower() == 'reset':
                reset_stats()
            else:
                display_stats()
            continue
        
        elif cmd == 'r':
            try:
                count = int(input("\nHow many classes? (1-20): ").strip())
                count = max(1, min(20, count))
                for i in range(count):
                    class_data = generate_class()
                    history.add(class_data)
                    update_stats(class_data)
                    print(f"\n--- Class {i+1} ---")
                    display_class(class_data)
                    if i < count - 1:
                        print("\n" + "-"*30)
                print(f"\n✅ Generated {count} classes!")
            except ValueError:
                print("❌ Enter a valid number.")
            continue
        
        else:
            print(f"❌ Unknown command: '{cmd}'")
            print("Type [h] for help")


if __name__ == "__main__":
    main()