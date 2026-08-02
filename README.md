#  BO1 Class Randomizer

### A Premium, Feature-Rich Class Randomizer for Call of Duty: Black Ops 1 Multiplayer

[![Version](https://img.shields.io/badge/version-2.0.0-brightgreen.svg)](https://github.com/galilfan-creator/bo1-class-randomizer)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.6+](https://img.shields.io/badge/python-3.6+-blue.svg)](https://www.python.org/downloads/)

---

##  Overview

**BO1 Class Randomizer** is a Python script that generates completely random Create-a-Class setups for Call of Duty: Black Ops 1 Multiplayer. Every item has an equal chance to appear, and all in-game restrictions are properly enforced.

Perfect for:
- **Casual players** looking for fresh loadouts
- **Content creators** needing random class challenges
- **Competitive players** wanting to test their skills with random setups
- **Anyone** who wants to experience BO1 in a new way

---

##  Features

###  Core Randomization
- **All 31 Primary Weapons** with correct attachments per weapon
- **All 11 Secondary Weapons** with correct attachments
- **All 3 Perk Tiers** (randomized with no duplicates)
- **All Lethals, Tacticals, and Equipment**
- **15 Scorestreaks** (3 randomly selected per class)
- **All 26 Maps** (14 Base + 12 DLC Maps)

###  Cosmetics
- **15 Camos** (including Gold)
- **22 Face Paints** (including Clean)
- **15 Emblems**
- **Random 4-Character Clan Tags**
- **41 Reticles** + 6 Colors + 5 Lens Colors
- *(All cosmetics are optional with 50% chance to appear)*

###  Attachment System (Fully Restricted)
The randomizer respects all BO1 attachment rules:
- **Dual Wield** blocks all other attachments
- **Optic + Underbarrel** cannot be combined
- **Two Underbarrels** cannot be combined
- **Two Optics/Scopes** cannot be combined
- **G11** cannot use both scopes
- **Weapons with no attachments** (Olympia, Launchers, Specials) respect that

###  Modes & Filters
- **Filter Mode** – Limit classes to ARs, SMGs, LMGs, Snipers, or Shotguns
- **DLC Toggle** – Enable/disable individual DLC map packs
- **Blacklist Mode** (Simple/Advanced) – Exclude any item from any category
- **Force Attachments Mode** – Choose between OFF, Min 1, Exactly 1, or Exactly 2 attachments
- **Emoji Toggle** – Turn emojis ON/OFF for cleaner text output

###  Stat Tracker
- Tracks usage of **every item** across all categories
- Shows **top 5 most used** items per category with percentages
- Perfect for finding trends and favorite loadouts
- Reset stats with a single command

###  Class Streak
- Generate **multiple classes at once** (1-20)
- All classes added to history and stats automatically

###  History
- Stores **last 10 generated classes**
- Quick reference for previous loadouts

---

##  Quick Start

### Prerequisites
- **Python 3.6 or higher** installed on your system

- **Pydroid 3(Latest Version) installed on your Android phone 

### Installation

1. **Download the script:**
   ```bash
   git clone https://github.com/galilfan-creator/bo1-class-randomizer.git
   cd bo1-class-randomizer

2. **Run the script:**
python bo1-class-randomizer.py

3. **Follow on-screen commands**


Command Action
[Enter] - Generate a new random class
f - Open Filter menu (AR/SMG/LMG/Sniper/Shotgun/All)
b - Open Blacklist menu (Simple or Advanced mode)
a - Open Force Attachments menu with options
d - Open DLC Toggle menu
s - Show Stat Tracker



Advanced Blacklist Commands:

b - Open blacklist menu
b m - Toggle between Simple and Advanced mode
b [number] - Edit a specific category


Advanced categories you can blacklist:

· Maps
· Scorestreaks
· Primary Weapons
· Secondary Weapons
· Perk 1, 2, and 3
· Lethals, Tacticals, Equipment
· Camos, Face Paints, Emblems
· Reticles, Reticle Colors, Lens Colors



 Example Output:

```
==================================================
 BO1 CLASS RANDOMIZER
==================================================
Filter: All Weapons (31)
Force Attachments: OFF
Blacklist Mode: SIMPLE (0 items)
DLC Enabled: First Strike, Escalation, Annihilation
==================================================

   MAP: Firing Range

   PRIMARY: AK-47
   Attachments: Extended Mag, Grenade Launcher

   SECONDARY: Python
   Attachments: Snub Nose

   PERKS
   Perk 1: Ghost
   Perk 2: Warlord
   Perk 3: Ninja

   SCORESTREAKS
   1. Blackbird
   2. Napalm Strike
   3. Dogs

   EQUIPMENT
   Lethal: Semtex
   Tactical: Flashbang
   Equipment: Claymore

   COSMETICS
   Camo: Red
   Face Paint: Reaper
   Emblem: Dragon
   Clan Tag: X7K9
   Reticle: Skull
   Reticle Color: Purple
   Lens Color: Blue

==================================================
Warlord: Yes
Optic: No
==================================================


📜 License

This project is licensed under the MIT License – see the LICENSE file for details.

---

🤝 Contributing

Found a bug? Have a feature request? Want to contribute?

1. Fork the repository
2. Create your feature branch (git checkout -b feature/amazing-feature)
3. Commit your changes (git commit -m 'Add some amazing feature')
4. Push to the branch (git push origin feature/amazing-feature)
5. Open a Pull Request

---

🙏 Credits

· Developer: galilfan-creator
· Data Compilation: Based on extensive research of Call of Duty: Black Ops 1
· Special Thanks: The BO1 community for keeping the game alive

---

⭐ Support the Project

If you find this useful:

·  Star the repository on GitHub
·  Report issues you find
·  Suggest new features
·  Share it with other BO1 players

---

Made with ❤️ for the BO1 Community

https://img.shields.io/badge/GitHub-View%20on%20GitHub-blue?logo=github

