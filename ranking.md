# Star Citizen 4.10.3-LIVE – Quantum range per ship × quantum drive

Formula: **range (Gm) = QT tank (SCU) × 1,000 / QuantumFuel consumption (mSCU/Gm)**, using the `ItemResourceDeltaConsumption` QuantumFuel value in the Travelling state. Only drives of matching size are combined. Only purchasable ships (UEX purchase price). Size and tank come from the stock loadout. ★ = stock drive.

Sources: local ship and drive records from the Star Citizen Wiki API or `database.json`; the API resource network and database imports provide the QuantumFuel consumption rate. Placeholder drives and the Mauler drive are excluded.

When neither source provides the raw QuantumFuel value, `quantum_fuel_requirement` is converted to mSCU/Gm as a compatibility fallback.


## Quantum drive size 1 (74 ships, 1480 combinations)

| # | Ship | Quantum drive | Grade | Class | Tank SCU | mSCU/Gm | Range Gm | Speed Mm/s |
|--|--|--|--|--|--|--|--|--|
| 1 | Drake Cutter Rambler | Spectre | A | Quantum Drive | 1.7 | 4.0 | 425.0 | 218 |
| 2 | Drake Cutter Rambler | Zephyr | B | Quantum Drive | 1.7 | 4.0 | 425.0 | 184 |
| 3 | Drake Cutter Rambler | Drift | C | Quantum Drive | 1.7 | 4.0 | 425.0 | 167 |
| 4 | Anvil Terrapin | Spectre | A | Quantum Drive | 1.6 | 4.0 | 400.0 | 218 |
| 5 | Anvil Terrapin | Zephyr | B | Quantum Drive | 1.6 | 4.0 | 400.0 | 184 |
| 6 | Anvil Terrapin | Drift | C | Quantum Drive | 1.6 | 4.0 | 400.0 | 167 |
| 7 | Anvil Terrapin Medic | Spectre | A | Quantum Drive | 1.4 | 4.0 | 350.0 | 218 |
| 8 | Anvil Terrapin Medic | Zephyr | B | Quantum Drive | 1.4 | 4.0 | 350.0 | 184 |
| 9 | Anvil Terrapin Medic | Drift | C | Quantum Drive | 1.4 | 4.0 | 350.0 | 167 |
| 10 | Drake Cutter Rambler | Goliath | C | Quantum Drive | 1.7 | 5.0 | 340.0 | 219 |
| 11 | Drake Cutter Rambler | Siren | B | Quantum Drive | 1.7 | 5.0 | 340.0 | 178 |
| 12 | Drake Cutter Rambler | Voyage | B | Quantum Drive | 1.7 | 5.0 | 340.0 | 208 |
| 13 | Drake Cutter Rambler | Eos | C | Quantum Drive | 1.7 | 5.0 | 340.0 | 199 |
| 14 | Drake Cutter Rambler | Flood | D | Quantum Drive | 1.7 | 5.0 | 340.0 | 188 |
| 15 | Drake Cutter Rambler | LightFire | C | Quantum Drive | 1.7 | 5.0 | 340.0 | 239 |
| 16 | Drake Cutter Rambler | Hyperion | B | Quantum Drive | 1.7 | 5.0 | 340.0 | 219 |
| 17 | Drake Cutter Rambler | Atlas | A | Quantum Drive | 1.7 | 5.0 | 340.0 | 259 |
| 18 | Drake Cutter Rambler | FoxFire ★ | B | Quantum Drive | 1.7 | 5.0 | 340.0 | 263 |
| 19 | Drake Cutter Rambler | Burst | B | Quantum Drive | 1.7 | 5.0 | 340.0 | 230 |
| 20 | Drake Cutter Rambler | Beacon | C | Quantum Drive | 1.7 | 5.0 | 340.0 | 161 |
| 21 | Drake Cutter Rambler | Colossus | B | Quantum Drive | 1.7 | 5.0 | 340.0 | 241 |
| 22 | Drake Cutter Rambler | VK-00 | A | Quantum Drive | 1.7 | 5.0 | 340.0 | 210 |
| 23 | Drake Cutter Rambler | Vulcan | D | Quantum Drive | 1.7 | 5.0 | 340.0 | 197 |
| 24 | Drake Cutter Rambler | Wayfare | D | Quantum Drive | 1.7 | 5.0 | 340.0 | 170 |
| 25 | Drake Cutter Rambler | Expedition | C | Quantum Drive | 1.7 | 5.0 | 340.0 | 189 |
| 26 | Drake Cutter Rambler | Rush | C | Quantum Drive | 1.7 | 5.0 | 340.0 | 209 |
| 27 | Anvil Terrapin | Goliath | C | Quantum Drive | 1.6 | 5.0 | 320.0 | 219 |
| 28 | Anvil Terrapin | Siren | B | Quantum Drive | 1.6 | 5.0 | 320.0 | 178 |
| 29 | Anvil Terrapin | Voyage | B | Quantum Drive | 1.6 | 5.0 | 320.0 | 208 |
| 30 | Anvil Terrapin | Eos ★ | C | Quantum Drive | 1.6 | 5.0 | 320.0 | 199 |
| 31 | Anvil Terrapin | Flood | D | Quantum Drive | 1.6 | 5.0 | 320.0 | 188 |
| 32 | Anvil Terrapin | LightFire | C | Quantum Drive | 1.6 | 5.0 | 320.0 | 239 |
| 33 | Anvil Terrapin | Hyperion | B | Quantum Drive | 1.6 | 5.0 | 320.0 | 219 |
| 34 | Anvil Terrapin | Atlas | A | Quantum Drive | 1.6 | 5.0 | 320.0 | 259 |
| 35 | Anvil Terrapin | FoxFire | B | Quantum Drive | 1.6 | 5.0 | 320.0 | 263 |
| 36 | Anvil Terrapin | Burst | B | Quantum Drive | 1.6 | 5.0 | 320.0 | 230 |
| 37 | Anvil Terrapin | Beacon | C | Quantum Drive | 1.6 | 5.0 | 320.0 | 161 |
| 38 | Anvil Terrapin | Colossus | B | Quantum Drive | 1.6 | 5.0 | 320.0 | 241 |
| 39 | Anvil Terrapin | VK-00 | A | Quantum Drive | 1.6 | 5.0 | 320.0 | 210 |
| 40 | Anvil Terrapin | Vulcan | D | Quantum Drive | 1.6 | 5.0 | 320.0 | 197 |
| 41 | Anvil Terrapin | Wayfare | D | Quantum Drive | 1.6 | 5.0 | 320.0 | 170 |
| 42 | Anvil Terrapin | Expedition | C | Quantum Drive | 1.6 | 5.0 | 320.0 | 189 |
| 43 | Anvil Terrapin | Rush | C | Quantum Drive | 1.6 | 5.0 | 320.0 | 209 |
| 44 | MISC Hull A | Spectre | A | Quantum Drive | 1.2 | 4.0 | 300.0 | 218 |
| 45 | MISC Hull A | Zephyr | B | Quantum Drive | 1.2 | 4.0 | 300.0 | 184 |
| 46 | MISC Hull A | Drift | C | Quantum Drive | 1.2 | 4.0 | 300.0 | 167 |
| 47 | Anvil Terrapin Medic | Goliath | C | Quantum Drive | 1.4 | 5.0 | 280.0 | 219 |
| 48 | Anvil Terrapin Medic | Siren | B | Quantum Drive | 1.4 | 5.0 | 280.0 | 178 |
| 49 | Anvil Terrapin Medic | Voyage | B | Quantum Drive | 1.4 | 5.0 | 280.0 | 208 |
| 50 | Anvil Terrapin Medic | Eos ★ | C | Quantum Drive | 1.4 | 5.0 | 280.0 | 199 |
| 51 | Anvil Terrapin Medic | Flood | D | Quantum Drive | 1.4 | 5.0 | 280.0 | 188 |
| 52 | Anvil Terrapin Medic | LightFire | C | Quantum Drive | 1.4 | 5.0 | 280.0 | 239 |
| 53 | Anvil Terrapin Medic | Hyperion | B | Quantum Drive | 1.4 | 5.0 | 280.0 | 219 |
| 54 | Anvil Terrapin Medic | Atlas | A | Quantum Drive | 1.4 | 5.0 | 280.0 | 259 |
| 55 | Anvil Terrapin Medic | FoxFire | B | Quantum Drive | 1.4 | 5.0 | 280.0 | 263 |
| 56 | Anvil Terrapin Medic | Burst | B | Quantum Drive | 1.4 | 5.0 | 280.0 | 230 |
| 57 | Anvil Terrapin Medic | Beacon | C | Quantum Drive | 1.4 | 5.0 | 280.0 | 161 |
| 58 | Anvil Terrapin Medic | Colossus | B | Quantum Drive | 1.4 | 5.0 | 280.0 | 241 |
| 59 | Anvil Terrapin Medic | VK-00 | A | Quantum Drive | 1.4 | 5.0 | 280.0 | 210 |
| 60 | Anvil Terrapin Medic | Vulcan | D | Quantum Drive | 1.4 | 5.0 | 280.0 | 197 |
| 61 | Anvil Terrapin Medic | Wayfare | D | Quantum Drive | 1.4 | 5.0 | 280.0 | 170 |
| 62 | Anvil Terrapin Medic | Expedition | C | Quantum Drive | 1.4 | 5.0 | 280.0 | 189 |
| 63 | Anvil Terrapin Medic | Rush | C | Quantum Drive | 1.4 | 5.0 | 280.0 | 209 |
| 64 | Anvil Gladiator | Spectre | A | Quantum Drive | 1.1 | 4.0 | 275.0 | 218 |
| 65 | Anvil Gladiator | Zephyr | B | Quantum Drive | 1.1 | 4.0 | 275.0 | 184 |
| 66 | Anvil Gladiator | Drift | C | Quantum Drive | 1.1 | 4.0 | 275.0 | 167 |
| 67 | Banu Defender | Spectre | A | Quantum Drive | 1.1 | 4.0 | 275.0 | 218 |
| 68 | Banu Defender | Zephyr | B | Quantum Drive | 1.1 | 4.0 | 275.0 | 184 |
| 69 | Banu Defender | Drift | C | Quantum Drive | 1.1 | 4.0 | 275.0 | 167 |
| 70 | Drake Golem OX | Spectre | A | Quantum Drive | 1.1 | 4.0 | 275.0 | 218 |
| 71 | Drake Golem OX | Zephyr | B | Quantum Drive | 1.1 | 4.0 | 275.0 | 184 |
| 72 | Drake Golem OX | Drift | C | Quantum Drive | 1.1 | 4.0 | 275.0 | 167 |
| 73 | C.O. Nomad | Spectre | A | Quantum Drive | 1 | 4.0 | 250.0 | 218 |
| 74 | C.O. Nomad | Zephyr | B | Quantum Drive | 1 | 4.0 | 250.0 | 184 |
| 75 | C.O. Nomad | Drift | C | Quantum Drive | 1 | 4.0 | 250.0 | 167 |
| 76 | Drake Clipper | Spectre | A | Quantum Drive | 1 | 4.0 | 250.0 | 218 |
| 77 | Drake Clipper | Zephyr | B | Quantum Drive | 1 | 4.0 | 250.0 | 184 |
| 78 | Drake Clipper | Drift | C | Quantum Drive | 1 | 4.0 | 250.0 | 167 |
| 79 | Drake Golem | Spectre | A | Quantum Drive | 1 | 4.0 | 250.0 | 218 |
| 80 | Drake Golem | Zephyr | B | Quantum Drive | 1 | 4.0 | 250.0 | 184 |
| 81 | Drake Golem | Drift | C | Quantum Drive | 1 | 4.0 | 250.0 | 167 |
| 82 | Drake Herald | Spectre | A | Quantum Drive | 1 | 4.0 | 250.0 | 218 |
| 83 | Drake Herald | Zephyr | B | Quantum Drive | 1 | 4.0 | 250.0 | 184 |
| 84 | Drake Herald | Drift | C | Quantum Drive | 1 | 4.0 | 250.0 | 167 |
| 85 | MISC Starlite | Spectre | A | Quantum Drive | 1 | 4.0 | 250.0 | 218 |
| 86 | MISC Starlite | Zephyr | B | Quantum Drive | 1 | 4.0 | 250.0 | 184 |
| 87 | MISC Starlite | Drift | C | Quantum Drive | 1 | 4.0 | 250.0 | 167 |
| 88 | MISC Hull A | Goliath ★ | C | Quantum Drive | 1.2 | 5.0 | 240.0 | 219 |
| 89 | MISC Hull A | Siren | B | Quantum Drive | 1.2 | 5.0 | 240.0 | 178 |
| 90 | MISC Hull A | Voyage | B | Quantum Drive | 1.2 | 5.0 | 240.0 | 208 |
| 91 | MISC Hull A | Eos | C | Quantum Drive | 1.2 | 5.0 | 240.0 | 199 |
| 92 | MISC Hull A | Flood | D | Quantum Drive | 1.2 | 5.0 | 240.0 | 188 |
| 93 | MISC Hull A | LightFire | C | Quantum Drive | 1.2 | 5.0 | 240.0 | 239 |
| 94 | MISC Hull A | Hyperion | B | Quantum Drive | 1.2 | 5.0 | 240.0 | 219 |
| 95 | MISC Hull A | Atlas | A | Quantum Drive | 1.2 | 5.0 | 240.0 | 259 |
| 96 | MISC Hull A | FoxFire | B | Quantum Drive | 1.2 | 5.0 | 240.0 | 263 |
| 97 | MISC Hull A | Burst | B | Quantum Drive | 1.2 | 5.0 | 240.0 | 230 |
| 98 | MISC Hull A | Beacon | C | Quantum Drive | 1.2 | 5.0 | 240.0 | 161 |
| 99 | MISC Hull A | Colossus | B | Quantum Drive | 1.2 | 5.0 | 240.0 | 241 |
| 100 | MISC Hull A | VK-00 | A | Quantum Drive | 1.2 | 5.0 | 240.0 | 210 |
| 101 | MISC Hull A | Vulcan | D | Quantum Drive | 1.2 | 5.0 | 240.0 | 197 |
| 102 | MISC Hull A | Wayfare | D | Quantum Drive | 1.2 | 5.0 | 240.0 | 170 |
| 103 | MISC Hull A | Expedition | C | Quantum Drive | 1.2 | 5.0 | 240.0 | 189 |
| 104 | MISC Hull A | Rush | C | Quantum Drive | 1.2 | 5.0 | 240.0 | 209 |
| 105 | Aegis Eclipse | Spectre | A | Quantum Drive | 0.9 | 4.0 | 225.0 | 218 |
| 106 | Aegis Eclipse | Zephyr | B | Quantum Drive | 0.9 | 4.0 | 225.0 | 184 |
| 107 | Aegis Eclipse | Drift ★ | C | Quantum Drive | 0.9 | 4.0 | 225.0 | 167 |
| 108 | Aegis Sabre | Spectre | A | Quantum Drive | 0.9 | 4.0 | 225.0 | 218 |
| 109 | Aegis Sabre | Zephyr | B | Quantum Drive | 0.9 | 4.0 | 225.0 | 184 |
| 110 | Aegis Sabre | Drift ★ | C | Quantum Drive | 0.9 | 4.0 | 225.0 | 167 |
| 111 | Aegis Sabre Comet | Spectre | A | Quantum Drive | 0.9 | 4.0 | 225.0 | 218 |
| 112 | Aegis Sabre Comet | Zephyr | B | Quantum Drive | 0.9 | 4.0 | 225.0 | 184 |
| 113 | Aegis Sabre Comet | Drift ★ | C | Quantum Drive | 0.9 | 4.0 | 225.0 | 167 |
| 114 | Aegis Sabre Firebird | Spectre | A | Quantum Drive | 0.9 | 4.0 | 225.0 | 218 |
| 115 | Aegis Sabre Firebird | Zephyr | B | Quantum Drive | 0.9 | 4.0 | 225.0 | 184 |
| 116 | Aegis Sabre Firebird | Drift ★ | C | Quantum Drive | 0.9 | 4.0 | 225.0 | 167 |
| 117 | Aegis Sabre Peregrine | Spectre | A | Quantum Drive | 0.9 | 4.0 | 225.0 | 218 |
| 118 | Aegis Sabre Peregrine | Zephyr | B | Quantum Drive | 0.9 | 4.0 | 225.0 | 184 |
| 119 | Aegis Sabre Peregrine | Drift ★ | C | Quantum Drive | 0.9 | 4.0 | 225.0 | 167 |
| 120 | Anvil C8 Pisces | Spectre | A | Quantum Drive | 0.9 | 4.0 | 225.0 | 218 |
| 121 | Anvil C8 Pisces | Zephyr | B | Quantum Drive | 0.9 | 4.0 | 225.0 | 184 |
| 122 | Anvil C8 Pisces | Drift | C | Quantum Drive | 0.9 | 4.0 | 225.0 | 167 |
| 123 | Anvil C8R Pisces Rescue | Spectre | A | Quantum Drive | 0.9 | 4.0 | 225.0 | 218 |
| 124 | Anvil C8R Pisces Rescue | Zephyr | B | Quantum Drive | 0.9 | 4.0 | 225.0 | 184 |
| 125 | Anvil C8R Pisces Rescue | Drift | C | Quantum Drive | 0.9 | 4.0 | 225.0 | 167 |
| 126 | Anvil C8X Pisces Expedition | Spectre | A | Quantum Drive | 0.9 | 4.0 | 225.0 | 218 |
| 127 | Anvil C8X Pisces Expedition | Zephyr | B | Quantum Drive | 0.9 | 4.0 | 225.0 | 184 |
| 128 | Anvil C8X Pisces Expedition | Drift | C | Quantum Drive | 0.9 | 4.0 | 225.0 | 167 |
| 129 | Anvil F7C Hornet Mk II | Spectre | A | Quantum Drive | 0.9 | 4.0 | 225.0 | 218 |
| 130 | Anvil F7C Hornet Mk II | Zephyr | B | Quantum Drive | 0.9 | 4.0 | 225.0 | 184 |
| 131 | Anvil F7C Hornet Mk II | Drift | C | Quantum Drive | 0.9 | 4.0 | 225.0 | 167 |
| 132 | Anvil F7C-R Hornet Tracker Mk II | Spectre | A | Quantum Drive | 0.9 | 4.0 | 225.0 | 218 |
| 133 | Anvil F7C-R Hornet Tracker Mk II | Zephyr | B | Quantum Drive | 0.9 | 4.0 | 225.0 | 184 |
| 134 | Anvil F7C-R Hornet Tracker Mk II | Drift | C | Quantum Drive | 0.9 | 4.0 | 225.0 | 167 |
| 135 | Anvil F7C-S Hornet Ghost Mk II | Spectre | A | Quantum Drive | 0.9 | 4.0 | 225.0 | 218 |
| 136 | Anvil F7C-S Hornet Ghost Mk II | Zephyr | B | Quantum Drive | 0.9 | 4.0 | 225.0 | 184 |
| 137 | Anvil F7C-S Hornet Ghost Mk II | Drift ★ | C | Quantum Drive | 0.9 | 4.0 | 225.0 | 167 |
| 138 | Anvil Hurricane | Spectre | A | Quantum Drive | 0.9 | 4.0 | 225.0 | 218 |
| 139 | Anvil Hurricane | Zephyr | B | Quantum Drive | 0.9 | 4.0 | 225.0 | 184 |
| 140 | Anvil Hurricane | Drift | C | Quantum Drive | 0.9 | 4.0 | 225.0 | 167 |
| 141 | Aopoa San'tok.yāi | Spectre | A | Quantum Drive | 0.9 | 4.0 | 225.0 | 218 |
| 142 | Aopoa San'tok.yāi | Zephyr | B | Quantum Drive | 0.9 | 4.0 | 225.0 | 184 |
| 143 | Aopoa San'tok.yāi | Drift | C | Quantum Drive | 0.9 | 4.0 | 225.0 | 167 |
| 144 | Crusader Intrepid | Spectre | A | Quantum Drive | 0.9 | 4.0 | 225.0 | 218 |
| 145 | Crusader Intrepid | Zephyr | B | Quantum Drive | 0.9 | 4.0 | 225.0 | 184 |
| 146 | Crusader Intrepid | Drift | C | Quantum Drive | 0.9 | 4.0 | 225.0 | 167 |
| 147 | Drake Vulture | Spectre | A | Quantum Drive | 0.9 | 4.0 | 225.0 | 218 |
| 148 | Drake Vulture | Zephyr | B | Quantum Drive | 0.9 | 4.0 | 225.0 | 184 |
| 149 | Drake Vulture | Drift | C | Quantum Drive | 0.9 | 4.0 | 225.0 | 167 |
| 150 | Gatac Syulen | Spectre | A | Quantum Drive | 0.9 | 4.0 | 225.0 | 218 |
| 151 | Gatac Syulen | Zephyr | B | Quantum Drive | 0.9 | 4.0 | 225.0 | 184 |
| 152 | Gatac Syulen | Drift | C | Quantum Drive | 0.9 | 4.0 | 225.0 | 167 |
| 153 | MISC Fortune | Spectre | A | Quantum Drive | 0.9 | 4.0 | 225.0 | 218 |
| 154 | MISC Fortune | Zephyr | B | Quantum Drive | 0.9 | 4.0 | 225.0 | 184 |
| 155 | MISC Fortune | Drift | C | Quantum Drive | 0.9 | 4.0 | 225.0 | 167 |
| 156 | MISC Prospector | Spectre | A | Quantum Drive | 0.9 | 4.0 | 225.0 | 218 |
| 157 | MISC Prospector | Zephyr | B | Quantum Drive | 0.9 | 4.0 | 225.0 | 184 |
| 158 | MISC Prospector | Drift | C | Quantum Drive | 0.9 | 4.0 | 225.0 | 167 |
| 159 | Origin 100i | Spectre | A | Quantum Drive | 0.9 | 4.0 | 225.0 | 218 |
| 160 | Origin 100i | Zephyr | B | Quantum Drive | 0.9 | 4.0 | 225.0 | 184 |
| 161 | Origin 100i | Drift | C | Quantum Drive | 0.9 | 4.0 | 225.0 | 167 |
| 162 | Origin 125a | Spectre | A | Quantum Drive | 0.9 | 4.0 | 225.0 | 218 |
| 163 | Origin 125a | Zephyr | B | Quantum Drive | 0.9 | 4.0 | 225.0 | 184 |
| 164 | Origin 125a | Drift | C | Quantum Drive | 0.9 | 4.0 | 225.0 | 167 |
| 165 | Origin 135c | Spectre | A | Quantum Drive | 0.9 | 4.0 | 225.0 | 218 |
| 166 | Origin 135c | Zephyr | B | Quantum Drive | 0.9 | 4.0 | 225.0 | 184 |
| 167 | Origin 135c | Drift | C | Quantum Drive | 0.9 | 4.0 | 225.0 | 167 |
| 168 | Origin 315p | Spectre | A | Quantum Drive | 0.9 | 4.0 | 225.0 | 218 |
| 169 | Origin 315p | Zephyr | B | Quantum Drive | 0.9 | 4.0 | 225.0 | 184 |
| 170 | Origin 315p | Drift | C | Quantum Drive | 0.9 | 4.0 | 225.0 | 167 |
| 171 | RSI Aurora Mk II | Spectre | A | Quantum Drive | 0.9 | 4.0 | 225.0 | 218 |
| 172 | RSI Aurora Mk II | Zephyr | B | Quantum Drive | 0.9 | 4.0 | 225.0 | 184 |
| 173 | RSI Aurora Mk II | Drift | C | Quantum Drive | 0.9 | 4.0 | 225.0 | 167 |
| 174 | RSI Mantis | Spectre | A | Quantum Drive | 0.9 | 4.0 | 225.0 | 218 |
| 175 | RSI Mantis | Zephyr | B | Quantum Drive | 0.9 | 4.0 | 225.0 | 184 |
| 176 | RSI Mantis | Drift | C | Quantum Drive | 0.9 | 4.0 | 225.0 | 167 |
| 177 | RSI Meteor | Spectre | A | Quantum Drive | 0.9 | 4.0 | 225.0 | 218 |
| 178 | RSI Meteor | Zephyr | B | Quantum Drive | 0.9 | 4.0 | 225.0 | 184 |
| 179 | RSI Meteor | Drift | C | Quantum Drive | 0.9 | 4.0 | 225.0 | 167 |
| 180 | RSI Scorpius | Spectre | A | Quantum Drive | 0.9 | 4.0 | 225.0 | 218 |
| 181 | RSI Scorpius | Zephyr | B | Quantum Drive | 0.9 | 4.0 | 225.0 | 184 |
| 182 | RSI Scorpius | Drift | C | Quantum Drive | 0.9 | 4.0 | 225.0 | 167 |
| 183 | RSI Scorpius Antares | Spectre | A | Quantum Drive | 0.9 | 4.0 | 225.0 | 218 |
| 184 | RSI Scorpius Antares | Zephyr | B | Quantum Drive | 0.9 | 4.0 | 225.0 | 184 |
| 185 | RSI Scorpius Antares | Drift | C | Quantum Drive | 0.9 | 4.0 | 225.0 | 167 |
| 186 | Anvil Gladiator | Goliath | C | Quantum Drive | 1.1 | 5.0 | 220.0 | 219 |
| 187 | Anvil Gladiator | Siren | B | Quantum Drive | 1.1 | 5.0 | 220.0 | 178 |
| 188 | Anvil Gladiator | Voyage | B | Quantum Drive | 1.1 | 5.0 | 220.0 | 208 |
| 189 | Anvil Gladiator | Eos | C | Quantum Drive | 1.1 | 5.0 | 220.0 | 199 |
| 190 | Anvil Gladiator | Flood | D | Quantum Drive | 1.1 | 5.0 | 220.0 | 188 |
| 191 | Anvil Gladiator | LightFire | C | Quantum Drive | 1.1 | 5.0 | 220.0 | 239 |
| 192 | Anvil Gladiator | Hyperion | B | Quantum Drive | 1.1 | 5.0 | 220.0 | 219 |
| 193 | Anvil Gladiator | Atlas | A | Quantum Drive | 1.1 | 5.0 | 220.0 | 259 |
| 194 | Anvil Gladiator | FoxFire | B | Quantum Drive | 1.1 | 5.0 | 220.0 | 263 |
| 195 | Anvil Gladiator | Burst | B | Quantum Drive | 1.1 | 5.0 | 220.0 | 230 |
| 196 | Anvil Gladiator | Beacon ★ | C | Quantum Drive | 1.1 | 5.0 | 220.0 | 161 |
| 197 | Anvil Gladiator | Colossus | B | Quantum Drive | 1.1 | 5.0 | 220.0 | 241 |
| 198 | Anvil Gladiator | VK-00 | A | Quantum Drive | 1.1 | 5.0 | 220.0 | 210 |
| 199 | Anvil Gladiator | Vulcan | D | Quantum Drive | 1.1 | 5.0 | 220.0 | 197 |
| 200 | Anvil Gladiator | Wayfare | D | Quantum Drive | 1.1 | 5.0 | 220.0 | 170 |
| 201 | Anvil Gladiator | Expedition | C | Quantum Drive | 1.1 | 5.0 | 220.0 | 189 |
| 202 | Anvil Gladiator | Rush | C | Quantum Drive | 1.1 | 5.0 | 220.0 | 209 |
| 203 | Banu Defender | Goliath | C | Quantum Drive | 1.1 | 5.0 | 220.0 | 219 |
| 204 | Banu Defender | Siren | B | Quantum Drive | 1.1 | 5.0 | 220.0 | 178 |
| 205 | Banu Defender | Voyage | B | Quantum Drive | 1.1 | 5.0 | 220.0 | 208 |
| 206 | Banu Defender | Eos | C | Quantum Drive | 1.1 | 5.0 | 220.0 | 199 |
| 207 | Banu Defender | Flood | D | Quantum Drive | 1.1 | 5.0 | 220.0 | 188 |
| 208 | Banu Defender | LightFire | C | Quantum Drive | 1.1 | 5.0 | 220.0 | 239 |
| 209 | Banu Defender | Hyperion | B | Quantum Drive | 1.1 | 5.0 | 220.0 | 219 |
| 210 | Banu Defender | Atlas | A | Quantum Drive | 1.1 | 5.0 | 220.0 | 259 |
| 211 | Banu Defender | FoxFire | B | Quantum Drive | 1.1 | 5.0 | 220.0 | 263 |
| 212 | Banu Defender | Burst | B | Quantum Drive | 1.1 | 5.0 | 220.0 | 230 |
| 213 | Banu Defender | Beacon ★ | C | Quantum Drive | 1.1 | 5.0 | 220.0 | 161 |
| 214 | Banu Defender | Colossus | B | Quantum Drive | 1.1 | 5.0 | 220.0 | 241 |
| 215 | Banu Defender | VK-00 | A | Quantum Drive | 1.1 | 5.0 | 220.0 | 210 |
| 216 | Banu Defender | Vulcan | D | Quantum Drive | 1.1 | 5.0 | 220.0 | 197 |
| 217 | Banu Defender | Wayfare | D | Quantum Drive | 1.1 | 5.0 | 220.0 | 170 |
| 218 | Banu Defender | Expedition | C | Quantum Drive | 1.1 | 5.0 | 220.0 | 189 |
| 219 | Banu Defender | Rush | C | Quantum Drive | 1.1 | 5.0 | 220.0 | 209 |
| 220 | Drake Golem OX | Goliath ★ | C | Quantum Drive | 1.1 | 5.0 | 220.0 | 219 |
| 221 | Drake Golem OX | Siren | B | Quantum Drive | 1.1 | 5.0 | 220.0 | 178 |
| 222 | Drake Golem OX | Voyage | B | Quantum Drive | 1.1 | 5.0 | 220.0 | 208 |
| 223 | Drake Golem OX | Eos | C | Quantum Drive | 1.1 | 5.0 | 220.0 | 199 |
| 224 | Drake Golem OX | Flood | D | Quantum Drive | 1.1 | 5.0 | 220.0 | 188 |
| 225 | Drake Golem OX | LightFire | C | Quantum Drive | 1.1 | 5.0 | 220.0 | 239 |
| 226 | Drake Golem OX | Hyperion | B | Quantum Drive | 1.1 | 5.0 | 220.0 | 219 |
| 227 | Drake Golem OX | Atlas | A | Quantum Drive | 1.1 | 5.0 | 220.0 | 259 |
| 228 | Drake Golem OX | FoxFire | B | Quantum Drive | 1.1 | 5.0 | 220.0 | 263 |
| 229 | Drake Golem OX | Burst | B | Quantum Drive | 1.1 | 5.0 | 220.0 | 230 |
| 230 | Drake Golem OX | Beacon | C | Quantum Drive | 1.1 | 5.0 | 220.0 | 161 |
| 231 | Drake Golem OX | Colossus | B | Quantum Drive | 1.1 | 5.0 | 220.0 | 241 |
| 232 | Drake Golem OX | VK-00 | A | Quantum Drive | 1.1 | 5.0 | 220.0 | 210 |
| 233 | Drake Golem OX | Vulcan | D | Quantum Drive | 1.1 | 5.0 | 220.0 | 197 |
| 234 | Drake Golem OX | Wayfare | D | Quantum Drive | 1.1 | 5.0 | 220.0 | 170 |
| 235 | Drake Golem OX | Expedition | C | Quantum Drive | 1.1 | 5.0 | 220.0 | 189 |
| 236 | Drake Golem OX | Rush | C | Quantum Drive | 1.1 | 5.0 | 220.0 | 209 |
| 237 | C.O. Nomad | Goliath | C | Quantum Drive | 1 | 5.0 | 200.0 | 219 |
| 238 | C.O. Nomad | Siren | B | Quantum Drive | 1 | 5.0 | 200.0 | 178 |
| 239 | C.O. Nomad | Voyage | B | Quantum Drive | 1 | 5.0 | 200.0 | 208 |
| 240 | C.O. Nomad | Eos | C | Quantum Drive | 1 | 5.0 | 200.0 | 199 |
| 241 | C.O. Nomad | Flood | D | Quantum Drive | 1 | 5.0 | 200.0 | 188 |
| 242 | C.O. Nomad | LightFire | C | Quantum Drive | 1 | 5.0 | 200.0 | 239 |
| 243 | C.O. Nomad | Hyperion | B | Quantum Drive | 1 | 5.0 | 200.0 | 219 |
| 244 | C.O. Nomad | Atlas | A | Quantum Drive | 1 | 5.0 | 200.0 | 259 |
| 245 | C.O. Nomad | FoxFire | B | Quantum Drive | 1 | 5.0 | 200.0 | 263 |
| 246 | C.O. Nomad | Burst | B | Quantum Drive | 1 | 5.0 | 200.0 | 230 |
| 247 | C.O. Nomad | Beacon | C | Quantum Drive | 1 | 5.0 | 200.0 | 161 |
| 248 | C.O. Nomad | Colossus | B | Quantum Drive | 1 | 5.0 | 200.0 | 241 |
| 249 | C.O. Nomad | VK-00 | A | Quantum Drive | 1 | 5.0 | 200.0 | 210 |
| 250 | C.O. Nomad | Vulcan | D | Quantum Drive | 1 | 5.0 | 200.0 | 197 |
| 251 | C.O. Nomad | Wayfare | D | Quantum Drive | 1 | 5.0 | 200.0 | 170 |
| 252 | C.O. Nomad | Expedition ★ | C | Quantum Drive | 1 | 5.0 | 200.0 | 189 |
| 253 | C.O. Nomad | Rush | C | Quantum Drive | 1 | 5.0 | 200.0 | 209 |
| 254 | Drake Clipper | Goliath | C | Quantum Drive | 1 | 5.0 | 200.0 | 219 |
| 255 | Drake Clipper | Siren | B | Quantum Drive | 1 | 5.0 | 200.0 | 178 |
| 256 | Drake Clipper | Voyage | B | Quantum Drive | 1 | 5.0 | 200.0 | 208 |
| 257 | Drake Clipper | Eos | C | Quantum Drive | 1 | 5.0 | 200.0 | 199 |
| 258 | Drake Clipper | Flood ★ | D | Quantum Drive | 1 | 5.0 | 200.0 | 188 |
| 259 | Drake Clipper | LightFire | C | Quantum Drive | 1 | 5.0 | 200.0 | 239 |
| 260 | Drake Clipper | Hyperion | B | Quantum Drive | 1 | 5.0 | 200.0 | 219 |
| 261 | Drake Clipper | Atlas | A | Quantum Drive | 1 | 5.0 | 200.0 | 259 |
| 262 | Drake Clipper | FoxFire | B | Quantum Drive | 1 | 5.0 | 200.0 | 263 |
| 263 | Drake Clipper | Burst | B | Quantum Drive | 1 | 5.0 | 200.0 | 230 |
| 264 | Drake Clipper | Beacon | C | Quantum Drive | 1 | 5.0 | 200.0 | 161 |
| 265 | Drake Clipper | Colossus | B | Quantum Drive | 1 | 5.0 | 200.0 | 241 |
| 266 | Drake Clipper | VK-00 | A | Quantum Drive | 1 | 5.0 | 200.0 | 210 |
| 267 | Drake Clipper | Vulcan | D | Quantum Drive | 1 | 5.0 | 200.0 | 197 |
| 268 | Drake Clipper | Wayfare | D | Quantum Drive | 1 | 5.0 | 200.0 | 170 |
| 269 | Drake Clipper | Expedition | C | Quantum Drive | 1 | 5.0 | 200.0 | 189 |
| 270 | Drake Clipper | Rush | C | Quantum Drive | 1 | 5.0 | 200.0 | 209 |
| 271 | Drake Cutter | Spectre | A | Quantum Drive | 0.8 | 4.0 | 200.0 | 218 |
| 272 | Drake Cutter | Zephyr | B | Quantum Drive | 0.8 | 4.0 | 200.0 | 184 |
| 273 | Drake Cutter | Drift | C | Quantum Drive | 0.8 | 4.0 | 200.0 | 167 |
| 274 | Drake Cutter Scout | Spectre | A | Quantum Drive | 0.8 | 4.0 | 200.0 | 218 |
| 275 | Drake Cutter Scout | Zephyr | B | Quantum Drive | 0.8 | 4.0 | 200.0 | 184 |
| 276 | Drake Cutter Scout | Drift | C | Quantum Drive | 0.8 | 4.0 | 200.0 | 167 |
| 277 | Drake Golem | Goliath ★ | C | Quantum Drive | 1 | 5.0 | 200.0 | 219 |
| 278 | Drake Golem | Siren | B | Quantum Drive | 1 | 5.0 | 200.0 | 178 |
| 279 | Drake Golem | Voyage | B | Quantum Drive | 1 | 5.0 | 200.0 | 208 |
| 280 | Drake Golem | Eos | C | Quantum Drive | 1 | 5.0 | 200.0 | 199 |
| 281 | Drake Golem | Flood | D | Quantum Drive | 1 | 5.0 | 200.0 | 188 |
| 282 | Drake Golem | LightFire | C | Quantum Drive | 1 | 5.0 | 200.0 | 239 |
| 283 | Drake Golem | Hyperion | B | Quantum Drive | 1 | 5.0 | 200.0 | 219 |
| 284 | Drake Golem | Atlas | A | Quantum Drive | 1 | 5.0 | 200.0 | 259 |
| 285 | Drake Golem | FoxFire | B | Quantum Drive | 1 | 5.0 | 200.0 | 263 |
| 286 | Drake Golem | Burst | B | Quantum Drive | 1 | 5.0 | 200.0 | 230 |
| 287 | Drake Golem | Beacon | C | Quantum Drive | 1 | 5.0 | 200.0 | 161 |
| 288 | Drake Golem | Colossus | B | Quantum Drive | 1 | 5.0 | 200.0 | 241 |
| 289 | Drake Golem | VK-00 | A | Quantum Drive | 1 | 5.0 | 200.0 | 210 |
| 290 | Drake Golem | Vulcan | D | Quantum Drive | 1 | 5.0 | 200.0 | 197 |
| 291 | Drake Golem | Wayfare | D | Quantum Drive | 1 | 5.0 | 200.0 | 170 |
| 292 | Drake Golem | Expedition | C | Quantum Drive | 1 | 5.0 | 200.0 | 189 |
| 293 | Drake Golem | Rush | C | Quantum Drive | 1 | 5.0 | 200.0 | 209 |
| 294 | Drake Herald | Goliath | C | Quantum Drive | 1 | 5.0 | 200.0 | 219 |
| 295 | Drake Herald | Siren | B | Quantum Drive | 1 | 5.0 | 200.0 | 178 |
| 296 | Drake Herald | Voyage | B | Quantum Drive | 1 | 5.0 | 200.0 | 208 |
| 297 | Drake Herald | Eos | C | Quantum Drive | 1 | 5.0 | 200.0 | 199 |
| 298 | Drake Herald | Flood | D | Quantum Drive | 1 | 5.0 | 200.0 | 188 |
| 299 | Drake Herald | LightFire | C | Quantum Drive | 1 | 5.0 | 200.0 | 239 |
| 300 | Drake Herald | Hyperion | B | Quantum Drive | 1 | 5.0 | 200.0 | 219 |
| 301 | Drake Herald | Atlas | A | Quantum Drive | 1 | 5.0 | 200.0 | 259 |
| 302 | Drake Herald | FoxFire | B | Quantum Drive | 1 | 5.0 | 200.0 | 263 |
| 303 | Drake Herald | Burst | B | Quantum Drive | 1 | 5.0 | 200.0 | 230 |
| 304 | Drake Herald | Beacon | C | Quantum Drive | 1 | 5.0 | 200.0 | 161 |
| 305 | Drake Herald | Colossus | B | Quantum Drive | 1 | 5.0 | 200.0 | 241 |
| 306 | Drake Herald | VK-00 | A | Quantum Drive | 1 | 5.0 | 200.0 | 210 |
| 307 | Drake Herald | Vulcan | D | Quantum Drive | 1 | 5.0 | 200.0 | 197 |
| 308 | Drake Herald | Wayfare | D | Quantum Drive | 1 | 5.0 | 200.0 | 170 |
| 309 | Drake Herald | Expedition ★ | C | Quantum Drive | 1 | 5.0 | 200.0 | 189 |
| 310 | Drake Herald | Rush | C | Quantum Drive | 1 | 5.0 | 200.0 | 209 |
| 311 | MISC Reliant Sen | Spectre | A | Quantum Drive | 0.8 | 4.0 | 200.0 | 218 |
| 312 | MISC Reliant Sen | Zephyr | B | Quantum Drive | 0.8 | 4.0 | 200.0 | 184 |
| 313 | MISC Reliant Sen | Drift | C | Quantum Drive | 0.8 | 4.0 | 200.0 | 167 |
| 314 | MISC Starlite | Goliath ★ | C | Quantum Drive | 1 | 5.0 | 200.0 | 219 |
| 315 | MISC Starlite | Siren | B | Quantum Drive | 1 | 5.0 | 200.0 | 178 |
| 316 | MISC Starlite | Voyage | B | Quantum Drive | 1 | 5.0 | 200.0 | 208 |
| 317 | MISC Starlite | Eos | C | Quantum Drive | 1 | 5.0 | 200.0 | 199 |
| 318 | MISC Starlite | Flood | D | Quantum Drive | 1 | 5.0 | 200.0 | 188 |
| 319 | MISC Starlite | LightFire | C | Quantum Drive | 1 | 5.0 | 200.0 | 239 |
| 320 | MISC Starlite | Hyperion | B | Quantum Drive | 1 | 5.0 | 200.0 | 219 |
| 321 | MISC Starlite | Atlas | A | Quantum Drive | 1 | 5.0 | 200.0 | 259 |
| 322 | MISC Starlite | FoxFire | B | Quantum Drive | 1 | 5.0 | 200.0 | 263 |
| 323 | MISC Starlite | Burst | B | Quantum Drive | 1 | 5.0 | 200.0 | 230 |
| 324 | MISC Starlite | Beacon | C | Quantum Drive | 1 | 5.0 | 200.0 | 161 |
| 325 | MISC Starlite | Colossus | B | Quantum Drive | 1 | 5.0 | 200.0 | 241 |
| 326 | MISC Starlite | VK-00 | A | Quantum Drive | 1 | 5.0 | 200.0 | 210 |
| 327 | MISC Starlite | Vulcan | D | Quantum Drive | 1 | 5.0 | 200.0 | 197 |
| 328 | MISC Starlite | Wayfare | D | Quantum Drive | 1 | 5.0 | 200.0 | 170 |
| 329 | MISC Starlite | Expedition | C | Quantum Drive | 1 | 5.0 | 200.0 | 189 |
| 330 | MISC Starlite | Rush | C | Quantum Drive | 1 | 5.0 | 200.0 | 209 |
| 331 | RSI Salvation | Spectre | A | Quantum Drive | 0.8 | 4.0 | 200.0 | 218 |
| 332 | RSI Salvation | Zephyr | B | Quantum Drive | 0.8 | 4.0 | 200.0 | 184 |
| 333 | RSI Salvation | Drift | C | Quantum Drive | 0.8 | 4.0 | 200.0 | 167 |
| 334 | Aegis Eclipse | Goliath | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 219 |
| 335 | Aegis Eclipse | Siren | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 178 |
| 336 | Aegis Eclipse | Voyage | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 208 |
| 337 | Aegis Eclipse | Eos | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 199 |
| 338 | Aegis Eclipse | Flood | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 188 |
| 339 | Aegis Eclipse | LightFire | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 239 |
| 340 | Aegis Eclipse | Hyperion | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 219 |
| 341 | Aegis Eclipse | Atlas | A | Quantum Drive | 0.9 | 5.0 | 180.0 | 259 |
| 342 | Aegis Eclipse | FoxFire | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 263 |
| 343 | Aegis Eclipse | Burst | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 230 |
| 344 | Aegis Eclipse | Beacon | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 161 |
| 345 | Aegis Eclipse | Colossus | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 241 |
| 346 | Aegis Eclipse | VK-00 | A | Quantum Drive | 0.9 | 5.0 | 180.0 | 210 |
| 347 | Aegis Eclipse | Vulcan | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 197 |
| 348 | Aegis Eclipse | Wayfare | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 170 |
| 349 | Aegis Eclipse | Expedition | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 189 |
| 350 | Aegis Eclipse | Rush | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 209 |
| 351 | Aegis Sabre | Goliath | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 219 |
| 352 | Aegis Sabre | Siren | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 178 |
| 353 | Aegis Sabre | Voyage | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 208 |
| 354 | Aegis Sabre | Eos | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 199 |
| 355 | Aegis Sabre | Flood | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 188 |
| 356 | Aegis Sabre | LightFire | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 239 |
| 357 | Aegis Sabre | Hyperion | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 219 |
| 358 | Aegis Sabre | Atlas | A | Quantum Drive | 0.9 | 5.0 | 180.0 | 259 |
| 359 | Aegis Sabre | FoxFire | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 263 |
| 360 | Aegis Sabre | Burst | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 230 |
| 361 | Aegis Sabre | Beacon | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 161 |
| 362 | Aegis Sabre | Colossus | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 241 |
| 363 | Aegis Sabre | VK-00 | A | Quantum Drive | 0.9 | 5.0 | 180.0 | 210 |
| 364 | Aegis Sabre | Vulcan | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 197 |
| 365 | Aegis Sabre | Wayfare | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 170 |
| 366 | Aegis Sabre | Expedition | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 189 |
| 367 | Aegis Sabre | Rush | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 209 |
| 368 | Aegis Sabre Comet | Goliath | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 219 |
| 369 | Aegis Sabre Comet | Siren | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 178 |
| 370 | Aegis Sabre Comet | Voyage | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 208 |
| 371 | Aegis Sabre Comet | Eos | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 199 |
| 372 | Aegis Sabre Comet | Flood | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 188 |
| 373 | Aegis Sabre Comet | LightFire | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 239 |
| 374 | Aegis Sabre Comet | Hyperion | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 219 |
| 375 | Aegis Sabre Comet | Atlas | A | Quantum Drive | 0.9 | 5.0 | 180.0 | 259 |
| 376 | Aegis Sabre Comet | FoxFire | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 263 |
| 377 | Aegis Sabre Comet | Burst | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 230 |
| 378 | Aegis Sabre Comet | Beacon | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 161 |
| 379 | Aegis Sabre Comet | Colossus | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 241 |
| 380 | Aegis Sabre Comet | VK-00 | A | Quantum Drive | 0.9 | 5.0 | 180.0 | 210 |
| 381 | Aegis Sabre Comet | Vulcan | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 197 |
| 382 | Aegis Sabre Comet | Wayfare | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 170 |
| 383 | Aegis Sabre Comet | Expedition | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 189 |
| 384 | Aegis Sabre Comet | Rush | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 209 |
| 385 | Aegis Sabre Firebird | Goliath | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 219 |
| 386 | Aegis Sabre Firebird | Siren | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 178 |
| 387 | Aegis Sabre Firebird | Voyage | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 208 |
| 388 | Aegis Sabre Firebird | Eos | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 199 |
| 389 | Aegis Sabre Firebird | Flood | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 188 |
| 390 | Aegis Sabre Firebird | LightFire | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 239 |
| 391 | Aegis Sabre Firebird | Hyperion | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 219 |
| 392 | Aegis Sabre Firebird | Atlas | A | Quantum Drive | 0.9 | 5.0 | 180.0 | 259 |
| 393 | Aegis Sabre Firebird | FoxFire | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 263 |
| 394 | Aegis Sabre Firebird | Burst | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 230 |
| 395 | Aegis Sabre Firebird | Beacon | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 161 |
| 396 | Aegis Sabre Firebird | Colossus | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 241 |
| 397 | Aegis Sabre Firebird | VK-00 | A | Quantum Drive | 0.9 | 5.0 | 180.0 | 210 |
| 398 | Aegis Sabre Firebird | Vulcan | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 197 |
| 399 | Aegis Sabre Firebird | Wayfare | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 170 |
| 400 | Aegis Sabre Firebird | Expedition | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 189 |
| 401 | Aegis Sabre Firebird | Rush | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 209 |
| 402 | Aegis Sabre Peregrine | Goliath | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 219 |
| 403 | Aegis Sabre Peregrine | Siren | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 178 |
| 404 | Aegis Sabre Peregrine | Voyage | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 208 |
| 405 | Aegis Sabre Peregrine | Eos | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 199 |
| 406 | Aegis Sabre Peregrine | Flood | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 188 |
| 407 | Aegis Sabre Peregrine | LightFire | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 239 |
| 408 | Aegis Sabre Peregrine | Hyperion | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 219 |
| 409 | Aegis Sabre Peregrine | Atlas | A | Quantum Drive | 0.9 | 5.0 | 180.0 | 259 |
| 410 | Aegis Sabre Peregrine | FoxFire | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 263 |
| 411 | Aegis Sabre Peregrine | Burst | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 230 |
| 412 | Aegis Sabre Peregrine | Beacon | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 161 |
| 413 | Aegis Sabre Peregrine | Colossus | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 241 |
| 414 | Aegis Sabre Peregrine | VK-00 | A | Quantum Drive | 0.9 | 5.0 | 180.0 | 210 |
| 415 | Aegis Sabre Peregrine | Vulcan | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 197 |
| 416 | Aegis Sabre Peregrine | Wayfare | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 170 |
| 417 | Aegis Sabre Peregrine | Expedition | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 189 |
| 418 | Aegis Sabre Peregrine | Rush | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 209 |
| 419 | Anvil C8 Pisces | Goliath | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 219 |
| 420 | Anvil C8 Pisces | Siren | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 178 |
| 421 | Anvil C8 Pisces | Voyage | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 208 |
| 422 | Anvil C8 Pisces | Eos | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 199 |
| 423 | Anvil C8 Pisces | Flood | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 188 |
| 424 | Anvil C8 Pisces | LightFire | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 239 |
| 425 | Anvil C8 Pisces | Hyperion | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 219 |
| 426 | Anvil C8 Pisces | Atlas | A | Quantum Drive | 0.9 | 5.0 | 180.0 | 259 |
| 427 | Anvil C8 Pisces | FoxFire | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 263 |
| 428 | Anvil C8 Pisces | Burst | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 230 |
| 429 | Anvil C8 Pisces | Beacon | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 161 |
| 430 | Anvil C8 Pisces | Colossus | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 241 |
| 431 | Anvil C8 Pisces | VK-00 | A | Quantum Drive | 0.9 | 5.0 | 180.0 | 210 |
| 432 | Anvil C8 Pisces | Vulcan | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 197 |
| 433 | Anvil C8 Pisces | Wayfare | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 170 |
| 434 | Anvil C8 Pisces | Expedition ★ | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 189 |
| 435 | Anvil C8 Pisces | Rush | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 209 |
| 436 | Anvil C8R Pisces Rescue | Goliath | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 219 |
| 437 | Anvil C8R Pisces Rescue | Siren | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 178 |
| 438 | Anvil C8R Pisces Rescue | Voyage | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 208 |
| 439 | Anvil C8R Pisces Rescue | Eos | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 199 |
| 440 | Anvil C8R Pisces Rescue | Flood | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 188 |
| 441 | Anvil C8R Pisces Rescue | LightFire | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 239 |
| 442 | Anvil C8R Pisces Rescue | Hyperion | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 219 |
| 443 | Anvil C8R Pisces Rescue | Atlas | A | Quantum Drive | 0.9 | 5.0 | 180.0 | 259 |
| 444 | Anvil C8R Pisces Rescue | FoxFire | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 263 |
| 445 | Anvil C8R Pisces Rescue | Burst | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 230 |
| 446 | Anvil C8R Pisces Rescue | Beacon | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 161 |
| 447 | Anvil C8R Pisces Rescue | Colossus | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 241 |
| 448 | Anvil C8R Pisces Rescue | VK-00 | A | Quantum Drive | 0.9 | 5.0 | 180.0 | 210 |
| 449 | Anvil C8R Pisces Rescue | Vulcan | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 197 |
| 450 | Anvil C8R Pisces Rescue | Wayfare | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 170 |
| 451 | Anvil C8R Pisces Rescue | Expedition ★ | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 189 |
| 452 | Anvil C8R Pisces Rescue | Rush | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 209 |
| 453 | Anvil C8X Pisces Expedition | Goliath | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 219 |
| 454 | Anvil C8X Pisces Expedition | Siren | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 178 |
| 455 | Anvil C8X Pisces Expedition | Voyage | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 208 |
| 456 | Anvil C8X Pisces Expedition | Eos | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 199 |
| 457 | Anvil C8X Pisces Expedition | Flood | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 188 |
| 458 | Anvil C8X Pisces Expedition | LightFire | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 239 |
| 459 | Anvil C8X Pisces Expedition | Hyperion | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 219 |
| 460 | Anvil C8X Pisces Expedition | Atlas | A | Quantum Drive | 0.9 | 5.0 | 180.0 | 259 |
| 461 | Anvil C8X Pisces Expedition | FoxFire | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 263 |
| 462 | Anvil C8X Pisces Expedition | Burst | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 230 |
| 463 | Anvil C8X Pisces Expedition | Beacon | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 161 |
| 464 | Anvil C8X Pisces Expedition | Colossus | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 241 |
| 465 | Anvil C8X Pisces Expedition | VK-00 | A | Quantum Drive | 0.9 | 5.0 | 180.0 | 210 |
| 466 | Anvil C8X Pisces Expedition | Vulcan | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 197 |
| 467 | Anvil C8X Pisces Expedition | Wayfare | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 170 |
| 468 | Anvil C8X Pisces Expedition | Expedition ★ | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 189 |
| 469 | Anvil C8X Pisces Expedition | Rush | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 209 |
| 470 | Anvil F7C Hornet Mk II | Goliath | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 219 |
| 471 | Anvil F7C Hornet Mk II | Siren | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 178 |
| 472 | Anvil F7C Hornet Mk II | Voyage | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 208 |
| 473 | Anvil F7C Hornet Mk II | Eos ★ | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 199 |
| 474 | Anvil F7C Hornet Mk II | Flood | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 188 |
| 475 | Anvil F7C Hornet Mk II | LightFire | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 239 |
| 476 | Anvil F7C Hornet Mk II | Hyperion | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 219 |
| 477 | Anvil F7C Hornet Mk II | Atlas | A | Quantum Drive | 0.9 | 5.0 | 180.0 | 259 |
| 478 | Anvil F7C Hornet Mk II | FoxFire | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 263 |
| 479 | Anvil F7C Hornet Mk II | Burst | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 230 |
| 480 | Anvil F7C Hornet Mk II | Beacon | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 161 |
| 481 | Anvil F7C Hornet Mk II | Colossus | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 241 |
| 482 | Anvil F7C Hornet Mk II | VK-00 | A | Quantum Drive | 0.9 | 5.0 | 180.0 | 210 |
| 483 | Anvil F7C Hornet Mk II | Vulcan | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 197 |
| 484 | Anvil F7C Hornet Mk II | Wayfare | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 170 |
| 485 | Anvil F7C Hornet Mk II | Expedition | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 189 |
| 486 | Anvil F7C Hornet Mk II | Rush | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 209 |
| 487 | Anvil F7C-R Hornet Tracker Mk II | Goliath | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 219 |
| 488 | Anvil F7C-R Hornet Tracker Mk II | Siren | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 178 |
| 489 | Anvil F7C-R Hornet Tracker Mk II | Voyage | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 208 |
| 490 | Anvil F7C-R Hornet Tracker Mk II | Eos ★ | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 199 |
| 491 | Anvil F7C-R Hornet Tracker Mk II | Flood | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 188 |
| 492 | Anvil F7C-R Hornet Tracker Mk II | LightFire | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 239 |
| 493 | Anvil F7C-R Hornet Tracker Mk II | Hyperion | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 219 |
| 494 | Anvil F7C-R Hornet Tracker Mk II | Atlas | A | Quantum Drive | 0.9 | 5.0 | 180.0 | 259 |
| 495 | Anvil F7C-R Hornet Tracker Mk II | FoxFire | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 263 |
| 496 | Anvil F7C-R Hornet Tracker Mk II | Burst | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 230 |
| 497 | Anvil F7C-R Hornet Tracker Mk II | Beacon | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 161 |
| 498 | Anvil F7C-R Hornet Tracker Mk II | Colossus | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 241 |
| 499 | Anvil F7C-R Hornet Tracker Mk II | VK-00 | A | Quantum Drive | 0.9 | 5.0 | 180.0 | 210 |
| 500 | Anvil F7C-R Hornet Tracker Mk II | Vulcan | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 197 |
| 501 | Anvil F7C-R Hornet Tracker Mk II | Wayfare | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 170 |
| 502 | Anvil F7C-R Hornet Tracker Mk II | Expedition | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 189 |
| 503 | Anvil F7C-R Hornet Tracker Mk II | Rush | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 209 |
| 504 | Anvil F7C-S Hornet Ghost Mk II | Goliath | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 219 |
| 505 | Anvil F7C-S Hornet Ghost Mk II | Siren | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 178 |
| 506 | Anvil F7C-S Hornet Ghost Mk II | Voyage | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 208 |
| 507 | Anvil F7C-S Hornet Ghost Mk II | Eos | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 199 |
| 508 | Anvil F7C-S Hornet Ghost Mk II | Flood | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 188 |
| 509 | Anvil F7C-S Hornet Ghost Mk II | LightFire | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 239 |
| 510 | Anvil F7C-S Hornet Ghost Mk II | Hyperion | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 219 |
| 511 | Anvil F7C-S Hornet Ghost Mk II | Atlas | A | Quantum Drive | 0.9 | 5.0 | 180.0 | 259 |
| 512 | Anvil F7C-S Hornet Ghost Mk II | FoxFire | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 263 |
| 513 | Anvil F7C-S Hornet Ghost Mk II | Burst | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 230 |
| 514 | Anvil F7C-S Hornet Ghost Mk II | Beacon | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 161 |
| 515 | Anvil F7C-S Hornet Ghost Mk II | Colossus | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 241 |
| 516 | Anvil F7C-S Hornet Ghost Mk II | VK-00 | A | Quantum Drive | 0.9 | 5.0 | 180.0 | 210 |
| 517 | Anvil F7C-S Hornet Ghost Mk II | Vulcan | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 197 |
| 518 | Anvil F7C-S Hornet Ghost Mk II | Wayfare | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 170 |
| 519 | Anvil F7C-S Hornet Ghost Mk II | Expedition | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 189 |
| 520 | Anvil F7C-S Hornet Ghost Mk II | Rush | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 209 |
| 521 | Anvil Hurricane | Goliath | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 219 |
| 522 | Anvil Hurricane | Siren | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 178 |
| 523 | Anvil Hurricane | Voyage | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 208 |
| 524 | Anvil Hurricane | Eos | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 199 |
| 525 | Anvil Hurricane | Flood | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 188 |
| 526 | Anvil Hurricane | LightFire | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 239 |
| 527 | Anvil Hurricane | Hyperion | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 219 |
| 528 | Anvil Hurricane | Atlas | A | Quantum Drive | 0.9 | 5.0 | 180.0 | 259 |
| 529 | Anvil Hurricane | FoxFire | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 263 |
| 530 | Anvil Hurricane | Burst | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 230 |
| 531 | Anvil Hurricane | Beacon | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 161 |
| 532 | Anvil Hurricane | Colossus | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 241 |
| 533 | Anvil Hurricane | VK-00 | A | Quantum Drive | 0.9 | 5.0 | 180.0 | 210 |
| 534 | Anvil Hurricane | Vulcan | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 197 |
| 535 | Anvil Hurricane | Wayfare | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 170 |
| 536 | Anvil Hurricane | Expedition ★ | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 189 |
| 537 | Anvil Hurricane | Rush | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 209 |
| 538 | Aopoa San'tok.yāi | Goliath | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 219 |
| 539 | Aopoa San'tok.yāi | Siren | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 178 |
| 540 | Aopoa San'tok.yāi | Voyage | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 208 |
| 541 | Aopoa San'tok.yāi | Eos | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 199 |
| 542 | Aopoa San'tok.yāi | Flood | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 188 |
| 543 | Aopoa San'tok.yāi | LightFire | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 239 |
| 544 | Aopoa San'tok.yāi | Hyperion | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 219 |
| 545 | Aopoa San'tok.yāi | Atlas | A | Quantum Drive | 0.9 | 5.0 | 180.0 | 259 |
| 546 | Aopoa San'tok.yāi | FoxFire | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 263 |
| 547 | Aopoa San'tok.yāi | Burst | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 230 |
| 548 | Aopoa San'tok.yāi | Beacon ★ | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 161 |
| 549 | Aopoa San'tok.yāi | Colossus | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 241 |
| 550 | Aopoa San'tok.yāi | VK-00 | A | Quantum Drive | 0.9 | 5.0 | 180.0 | 210 |
| 551 | Aopoa San'tok.yāi | Vulcan | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 197 |
| 552 | Aopoa San'tok.yāi | Wayfare | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 170 |
| 553 | Aopoa San'tok.yāi | Expedition | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 189 |
| 554 | Aopoa San'tok.yāi | Rush | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 209 |
| 555 | Crusader Intrepid | Goliath | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 219 |
| 556 | Crusader Intrepid | Siren | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 178 |
| 557 | Crusader Intrepid | Voyage | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 208 |
| 558 | Crusader Intrepid | Eos | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 199 |
| 559 | Crusader Intrepid | Flood | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 188 |
| 560 | Crusader Intrepid | LightFire | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 239 |
| 561 | Crusader Intrepid | Hyperion | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 219 |
| 562 | Crusader Intrepid | Atlas | A | Quantum Drive | 0.9 | 5.0 | 180.0 | 259 |
| 563 | Crusader Intrepid | FoxFire ★ | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 263 |
| 564 | Crusader Intrepid | Burst | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 230 |
| 565 | Crusader Intrepid | Beacon | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 161 |
| 566 | Crusader Intrepid | Colossus | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 241 |
| 567 | Crusader Intrepid | VK-00 | A | Quantum Drive | 0.9 | 5.0 | 180.0 | 210 |
| 568 | Crusader Intrepid | Vulcan | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 197 |
| 569 | Crusader Intrepid | Wayfare | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 170 |
| 570 | Crusader Intrepid | Expedition | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 189 |
| 571 | Crusader Intrepid | Rush | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 209 |
| 572 | Drake Vulture | Goliath ★ | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 219 |
| 573 | Drake Vulture | Siren | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 178 |
| 574 | Drake Vulture | Voyage | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 208 |
| 575 | Drake Vulture | Eos | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 199 |
| 576 | Drake Vulture | Flood | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 188 |
| 577 | Drake Vulture | LightFire | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 239 |
| 578 | Drake Vulture | Hyperion | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 219 |
| 579 | Drake Vulture | Atlas | A | Quantum Drive | 0.9 | 5.0 | 180.0 | 259 |
| 580 | Drake Vulture | FoxFire | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 263 |
| 581 | Drake Vulture | Burst | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 230 |
| 582 | Drake Vulture | Beacon | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 161 |
| 583 | Drake Vulture | Colossus | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 241 |
| 584 | Drake Vulture | VK-00 | A | Quantum Drive | 0.9 | 5.0 | 180.0 | 210 |
| 585 | Drake Vulture | Vulcan | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 197 |
| 586 | Drake Vulture | Wayfare | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 170 |
| 587 | Drake Vulture | Expedition | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 189 |
| 588 | Drake Vulture | Rush | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 209 |
| 589 | Gatac Syulen | Goliath | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 219 |
| 590 | Gatac Syulen | Siren | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 178 |
| 591 | Gatac Syulen | Voyage | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 208 |
| 592 | Gatac Syulen | Eos | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 199 |
| 593 | Gatac Syulen | Flood | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 188 |
| 594 | Gatac Syulen | LightFire | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 239 |
| 595 | Gatac Syulen | Hyperion | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 219 |
| 596 | Gatac Syulen | Atlas | A | Quantum Drive | 0.9 | 5.0 | 180.0 | 259 |
| 597 | Gatac Syulen | FoxFire ★ | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 263 |
| 598 | Gatac Syulen | Burst | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 230 |
| 599 | Gatac Syulen | Beacon | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 161 |
| 600 | Gatac Syulen | Colossus | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 241 |
| 601 | Gatac Syulen | VK-00 | A | Quantum Drive | 0.9 | 5.0 | 180.0 | 210 |
| 602 | Gatac Syulen | Vulcan | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 197 |
| 603 | Gatac Syulen | Wayfare | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 170 |
| 604 | Gatac Syulen | Expedition | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 189 |
| 605 | Gatac Syulen | Rush | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 209 |
| 606 | MISC Fortune | Goliath ★ | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 219 |
| 607 | MISC Fortune | Siren | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 178 |
| 608 | MISC Fortune | Voyage | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 208 |
| 609 | MISC Fortune | Eos | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 199 |
| 610 | MISC Fortune | Flood | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 188 |
| 611 | MISC Fortune | LightFire | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 239 |
| 612 | MISC Fortune | Hyperion | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 219 |
| 613 | MISC Fortune | Atlas | A | Quantum Drive | 0.9 | 5.0 | 180.0 | 259 |
| 614 | MISC Fortune | FoxFire | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 263 |
| 615 | MISC Fortune | Burst | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 230 |
| 616 | MISC Fortune | Beacon | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 161 |
| 617 | MISC Fortune | Colossus | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 241 |
| 618 | MISC Fortune | VK-00 | A | Quantum Drive | 0.9 | 5.0 | 180.0 | 210 |
| 619 | MISC Fortune | Vulcan | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 197 |
| 620 | MISC Fortune | Wayfare | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 170 |
| 621 | MISC Fortune | Expedition | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 189 |
| 622 | MISC Fortune | Rush | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 209 |
| 623 | MISC Prospector | Goliath ★ | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 219 |
| 624 | MISC Prospector | Siren | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 178 |
| 625 | MISC Prospector | Voyage | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 208 |
| 626 | MISC Prospector | Eos | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 199 |
| 627 | MISC Prospector | Flood | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 188 |
| 628 | MISC Prospector | LightFire | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 239 |
| 629 | MISC Prospector | Hyperion | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 219 |
| 630 | MISC Prospector | Atlas | A | Quantum Drive | 0.9 | 5.0 | 180.0 | 259 |
| 631 | MISC Prospector | FoxFire | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 263 |
| 632 | MISC Prospector | Burst | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 230 |
| 633 | MISC Prospector | Beacon | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 161 |
| 634 | MISC Prospector | Colossus | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 241 |
| 635 | MISC Prospector | VK-00 | A | Quantum Drive | 0.9 | 5.0 | 180.0 | 210 |
| 636 | MISC Prospector | Vulcan | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 197 |
| 637 | MISC Prospector | Wayfare | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 170 |
| 638 | MISC Prospector | Expedition | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 189 |
| 639 | MISC Prospector | Rush | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 209 |
| 640 | Origin 100i | Goliath | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 219 |
| 641 | Origin 100i | Siren | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 178 |
| 642 | Origin 100i | Voyage | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 208 |
| 643 | Origin 100i | Eos | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 199 |
| 644 | Origin 100i | Flood | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 188 |
| 645 | Origin 100i | LightFire | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 239 |
| 646 | Origin 100i | Hyperion | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 219 |
| 647 | Origin 100i | Atlas | A | Quantum Drive | 0.9 | 5.0 | 180.0 | 259 |
| 648 | Origin 100i | FoxFire | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 263 |
| 649 | Origin 100i | Burst | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 230 |
| 650 | Origin 100i | Beacon | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 161 |
| 651 | Origin 100i | Colossus | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 241 |
| 652 | Origin 100i | VK-00 | A | Quantum Drive | 0.9 | 5.0 | 180.0 | 210 |
| 653 | Origin 100i | Vulcan | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 197 |
| 654 | Origin 100i | Wayfare | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 170 |
| 655 | Origin 100i | Expedition ★ | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 189 |
| 656 | Origin 100i | Rush | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 209 |
| 657 | Origin 125a | Goliath | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 219 |
| 658 | Origin 125a | Siren | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 178 |
| 659 | Origin 125a | Voyage | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 208 |
| 660 | Origin 125a | Eos | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 199 |
| 661 | Origin 125a | Flood | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 188 |
| 662 | Origin 125a | LightFire | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 239 |
| 663 | Origin 125a | Hyperion | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 219 |
| 664 | Origin 125a | Atlas | A | Quantum Drive | 0.9 | 5.0 | 180.0 | 259 |
| 665 | Origin 125a | FoxFire | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 263 |
| 666 | Origin 125a | Burst | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 230 |
| 667 | Origin 125a | Beacon | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 161 |
| 668 | Origin 125a | Colossus | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 241 |
| 669 | Origin 125a | VK-00 | A | Quantum Drive | 0.9 | 5.0 | 180.0 | 210 |
| 670 | Origin 125a | Vulcan | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 197 |
| 671 | Origin 125a | Wayfare | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 170 |
| 672 | Origin 125a | Expedition ★ | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 189 |
| 673 | Origin 125a | Rush | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 209 |
| 674 | Origin 135c | Goliath | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 219 |
| 675 | Origin 135c | Siren | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 178 |
| 676 | Origin 135c | Voyage | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 208 |
| 677 | Origin 135c | Eos | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 199 |
| 678 | Origin 135c | Flood | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 188 |
| 679 | Origin 135c | LightFire | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 239 |
| 680 | Origin 135c | Hyperion | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 219 |
| 681 | Origin 135c | Atlas | A | Quantum Drive | 0.9 | 5.0 | 180.0 | 259 |
| 682 | Origin 135c | FoxFire | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 263 |
| 683 | Origin 135c | Burst | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 230 |
| 684 | Origin 135c | Beacon | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 161 |
| 685 | Origin 135c | Colossus | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 241 |
| 686 | Origin 135c | VK-00 | A | Quantum Drive | 0.9 | 5.0 | 180.0 | 210 |
| 687 | Origin 135c | Vulcan | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 197 |
| 688 | Origin 135c | Wayfare | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 170 |
| 689 | Origin 135c | Expedition ★ | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 189 |
| 690 | Origin 135c | Rush | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 209 |
| 691 | Origin 315p | Goliath ★ | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 219 |
| 692 | Origin 315p | Siren | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 178 |
| 693 | Origin 315p | Voyage | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 208 |
| 694 | Origin 315p | Eos | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 199 |
| 695 | Origin 315p | Flood | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 188 |
| 696 | Origin 315p | LightFire | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 239 |
| 697 | Origin 315p | Hyperion | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 219 |
| 698 | Origin 315p | Atlas | A | Quantum Drive | 0.9 | 5.0 | 180.0 | 259 |
| 699 | Origin 315p | FoxFire | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 263 |
| 700 | Origin 315p | Burst | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 230 |
| 701 | Origin 315p | Beacon | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 161 |
| 702 | Origin 315p | Colossus | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 241 |
| 703 | Origin 315p | VK-00 | A | Quantum Drive | 0.9 | 5.0 | 180.0 | 210 |
| 704 | Origin 315p | Vulcan | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 197 |
| 705 | Origin 315p | Wayfare | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 170 |
| 706 | Origin 315p | Expedition | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 189 |
| 707 | Origin 315p | Rush | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 209 |
| 708 | RSI Aurora Mk II | Goliath | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 219 |
| 709 | RSI Aurora Mk II | Siren | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 178 |
| 710 | RSI Aurora Mk II | Voyage | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 208 |
| 711 | RSI Aurora Mk II | Eos ★ | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 199 |
| 712 | RSI Aurora Mk II | Flood | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 188 |
| 713 | RSI Aurora Mk II | LightFire | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 239 |
| 714 | RSI Aurora Mk II | Hyperion | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 219 |
| 715 | RSI Aurora Mk II | Atlas | A | Quantum Drive | 0.9 | 5.0 | 180.0 | 259 |
| 716 | RSI Aurora Mk II | FoxFire | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 263 |
| 717 | RSI Aurora Mk II | Burst | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 230 |
| 718 | RSI Aurora Mk II | Beacon | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 161 |
| 719 | RSI Aurora Mk II | Colossus | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 241 |
| 720 | RSI Aurora Mk II | VK-00 | A | Quantum Drive | 0.9 | 5.0 | 180.0 | 210 |
| 721 | RSI Aurora Mk II | Vulcan | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 197 |
| 722 | RSI Aurora Mk II | Wayfare | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 170 |
| 723 | RSI Aurora Mk II | Expedition | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 189 |
| 724 | RSI Aurora Mk II | Rush | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 209 |
| 725 | RSI Mantis | Goliath | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 219 |
| 726 | RSI Mantis | Siren | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 178 |
| 727 | RSI Mantis | Voyage | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 208 |
| 728 | RSI Mantis | Eos | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 199 |
| 729 | RSI Mantis | Flood | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 188 |
| 730 | RSI Mantis | LightFire | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 239 |
| 731 | RSI Mantis | Hyperion | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 219 |
| 732 | RSI Mantis | Atlas | A | Quantum Drive | 0.9 | 5.0 | 180.0 | 259 |
| 733 | RSI Mantis | FoxFire | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 263 |
| 734 | RSI Mantis | Burst | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 230 |
| 735 | RSI Mantis | Beacon ★ | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 161 |
| 736 | RSI Mantis | Colossus | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 241 |
| 737 | RSI Mantis | VK-00 | A | Quantum Drive | 0.9 | 5.0 | 180.0 | 210 |
| 738 | RSI Mantis | Vulcan | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 197 |
| 739 | RSI Mantis | Wayfare | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 170 |
| 740 | RSI Mantis | Expedition | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 189 |
| 741 | RSI Mantis | Rush | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 209 |
| 742 | RSI Meteor | Goliath | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 219 |
| 743 | RSI Meteor | Siren | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 178 |
| 744 | RSI Meteor | Voyage | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 208 |
| 745 | RSI Meteor | Eos | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 199 |
| 746 | RSI Meteor | Flood | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 188 |
| 747 | RSI Meteor | LightFire | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 239 |
| 748 | RSI Meteor | Hyperion | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 219 |
| 749 | RSI Meteor | Atlas | A | Quantum Drive | 0.9 | 5.0 | 180.0 | 259 |
| 750 | RSI Meteor | FoxFire | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 263 |
| 751 | RSI Meteor | Burst | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 230 |
| 752 | RSI Meteor | Beacon ★ | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 161 |
| 753 | RSI Meteor | Colossus | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 241 |
| 754 | RSI Meteor | VK-00 | A | Quantum Drive | 0.9 | 5.0 | 180.0 | 210 |
| 755 | RSI Meteor | Vulcan | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 197 |
| 756 | RSI Meteor | Wayfare | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 170 |
| 757 | RSI Meteor | Expedition | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 189 |
| 758 | RSI Meteor | Rush | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 209 |
| 759 | RSI Scorpius | Goliath | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 219 |
| 760 | RSI Scorpius | Siren | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 178 |
| 761 | RSI Scorpius | Voyage | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 208 |
| 762 | RSI Scorpius | Eos ★ | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 199 |
| 763 | RSI Scorpius | Flood | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 188 |
| 764 | RSI Scorpius | LightFire | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 239 |
| 765 | RSI Scorpius | Hyperion | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 219 |
| 766 | RSI Scorpius | Atlas | A | Quantum Drive | 0.9 | 5.0 | 180.0 | 259 |
| 767 | RSI Scorpius | FoxFire | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 263 |
| 768 | RSI Scorpius | Burst | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 230 |
| 769 | RSI Scorpius | Beacon | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 161 |
| 770 | RSI Scorpius | Colossus | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 241 |
| 771 | RSI Scorpius | VK-00 | A | Quantum Drive | 0.9 | 5.0 | 180.0 | 210 |
| 772 | RSI Scorpius | Vulcan | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 197 |
| 773 | RSI Scorpius | Wayfare | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 170 |
| 774 | RSI Scorpius | Expedition | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 189 |
| 775 | RSI Scorpius | Rush | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 209 |
| 776 | RSI Scorpius Antares | Goliath | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 219 |
| 777 | RSI Scorpius Antares | Siren | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 178 |
| 778 | RSI Scorpius Antares | Voyage | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 208 |
| 779 | RSI Scorpius Antares | Eos ★ | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 199 |
| 780 | RSI Scorpius Antares | Flood | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 188 |
| 781 | RSI Scorpius Antares | LightFire | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 239 |
| 782 | RSI Scorpius Antares | Hyperion | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 219 |
| 783 | RSI Scorpius Antares | Atlas | A | Quantum Drive | 0.9 | 5.0 | 180.0 | 259 |
| 784 | RSI Scorpius Antares | FoxFire | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 263 |
| 785 | RSI Scorpius Antares | Burst | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 230 |
| 786 | RSI Scorpius Antares | Beacon | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 161 |
| 787 | RSI Scorpius Antares | Colossus | B | Quantum Drive | 0.9 | 5.0 | 180.0 | 241 |
| 788 | RSI Scorpius Antares | VK-00 | A | Quantum Drive | 0.9 | 5.0 | 180.0 | 210 |
| 789 | RSI Scorpius Antares | Vulcan | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 197 |
| 790 | RSI Scorpius Antares | Wayfare | D | Quantum Drive | 0.9 | 5.0 | 180.0 | 170 |
| 791 | RSI Scorpius Antares | Expedition | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 189 |
| 792 | RSI Scorpius Antares | Rush | C | Quantum Drive | 0.9 | 5.0 | 180.0 | 209 |
| 793 | C.O. Mustang Beta | Spectre | A | Quantum Drive | 0.7 | 4.0 | 175.0 | 218 |
| 794 | C.O. Mustang Beta | Zephyr | B | Quantum Drive | 0.7 | 4.0 | 175.0 | 184 |
| 795 | C.O. Mustang Beta | Drift | C | Quantum Drive | 0.7 | 4.0 | 175.0 | 167 |
| 796 | Drake Buccaneer | Spectre | A | Quantum Drive | 0.7 | 4.0 | 175.0 | 218 |
| 797 | Drake Buccaneer | Zephyr | B | Quantum Drive | 0.7 | 4.0 | 175.0 | 184 |
| 798 | Drake Buccaneer | Drift | C | Quantum Drive | 0.7 | 4.0 | 175.0 | 167 |
| 799 | MISC Reliant Kore | Spectre | A | Quantum Drive | 0.7 | 4.0 | 175.0 | 218 |
| 800 | MISC Reliant Kore | Zephyr | B | Quantum Drive | 0.7 | 4.0 | 175.0 | 184 |
| 801 | MISC Reliant Kore | Drift | C | Quantum Drive | 0.7 | 4.0 | 175.0 | 167 |
| 802 | MISC Reliant Mako | Spectre | A | Quantum Drive | 0.7 | 4.0 | 175.0 | 218 |
| 803 | MISC Reliant Mako | Zephyr | B | Quantum Drive | 0.7 | 4.0 | 175.0 | 184 |
| 804 | MISC Reliant Mako | Drift ★ | C | Quantum Drive | 0.7 | 4.0 | 175.0 | 167 |
| 805 | MISC Reliant Tana | Spectre | A | Quantum Drive | 0.7 | 4.0 | 175.0 | 218 |
| 806 | MISC Reliant Tana | Zephyr | B | Quantum Drive | 0.7 | 4.0 | 175.0 | 184 |
| 807 | MISC Reliant Tana | Drift | C | Quantum Drive | 0.7 | 4.0 | 175.0 | 167 |
| 808 | Origin 300i | Spectre | A | Quantum Drive | 0.7 | 4.0 | 175.0 | 218 |
| 809 | Origin 300i | Zephyr | B | Quantum Drive | 0.7 | 4.0 | 175.0 | 184 |
| 810 | Origin 300i | Drift | C | Quantum Drive | 0.7 | 4.0 | 175.0 | 167 |
| 811 | Origin 325a | Spectre | A | Quantum Drive | 0.7 | 4.0 | 175.0 | 218 |
| 812 | Origin 325a | Zephyr | B | Quantum Drive | 0.7 | 4.0 | 175.0 | 184 |
| 813 | Origin 325a | Drift | C | Quantum Drive | 0.7 | 4.0 | 175.0 | 167 |
| 814 | Drake Cutter | Goliath | C | Quantum Drive | 0.8 | 5.0 | 160.0 | 219 |
| 815 | Drake Cutter | Siren | B | Quantum Drive | 0.8 | 5.0 | 160.0 | 178 |
| 816 | Drake Cutter | Voyage | B | Quantum Drive | 0.8 | 5.0 | 160.0 | 208 |
| 817 | Drake Cutter | Eos | C | Quantum Drive | 0.8 | 5.0 | 160.0 | 199 |
| 818 | Drake Cutter | Flood | D | Quantum Drive | 0.8 | 5.0 | 160.0 | 188 |
| 819 | Drake Cutter | LightFire | C | Quantum Drive | 0.8 | 5.0 | 160.0 | 239 |
| 820 | Drake Cutter | Hyperion | B | Quantum Drive | 0.8 | 5.0 | 160.0 | 219 |
| 821 | Drake Cutter | Atlas | A | Quantum Drive | 0.8 | 5.0 | 160.0 | 259 |
| 822 | Drake Cutter | FoxFire ★ | B | Quantum Drive | 0.8 | 5.0 | 160.0 | 263 |
| 823 | Drake Cutter | Burst | B | Quantum Drive | 0.8 | 5.0 | 160.0 | 230 |
| 824 | Drake Cutter | Beacon | C | Quantum Drive | 0.8 | 5.0 | 160.0 | 161 |
| 825 | Drake Cutter | Colossus | B | Quantum Drive | 0.8 | 5.0 | 160.0 | 241 |
| 826 | Drake Cutter | VK-00 | A | Quantum Drive | 0.8 | 5.0 | 160.0 | 210 |
| 827 | Drake Cutter | Vulcan | D | Quantum Drive | 0.8 | 5.0 | 160.0 | 197 |
| 828 | Drake Cutter | Wayfare | D | Quantum Drive | 0.8 | 5.0 | 160.0 | 170 |
| 829 | Drake Cutter | Expedition | C | Quantum Drive | 0.8 | 5.0 | 160.0 | 189 |
| 830 | Drake Cutter | Rush | C | Quantum Drive | 0.8 | 5.0 | 160.0 | 209 |
| 831 | Drake Cutter Scout | Goliath | C | Quantum Drive | 0.8 | 5.0 | 160.0 | 219 |
| 832 | Drake Cutter Scout | Siren | B | Quantum Drive | 0.8 | 5.0 | 160.0 | 178 |
| 833 | Drake Cutter Scout | Voyage | B | Quantum Drive | 0.8 | 5.0 | 160.0 | 208 |
| 834 | Drake Cutter Scout | Eos | C | Quantum Drive | 0.8 | 5.0 | 160.0 | 199 |
| 835 | Drake Cutter Scout | Flood | D | Quantum Drive | 0.8 | 5.0 | 160.0 | 188 |
| 836 | Drake Cutter Scout | LightFire | C | Quantum Drive | 0.8 | 5.0 | 160.0 | 239 |
| 837 | Drake Cutter Scout | Hyperion | B | Quantum Drive | 0.8 | 5.0 | 160.0 | 219 |
| 838 | Drake Cutter Scout | Atlas | A | Quantum Drive | 0.8 | 5.0 | 160.0 | 259 |
| 839 | Drake Cutter Scout | FoxFire ★ | B | Quantum Drive | 0.8 | 5.0 | 160.0 | 263 |
| 840 | Drake Cutter Scout | Burst | B | Quantum Drive | 0.8 | 5.0 | 160.0 | 230 |
| 841 | Drake Cutter Scout | Beacon | C | Quantum Drive | 0.8 | 5.0 | 160.0 | 161 |
| 842 | Drake Cutter Scout | Colossus | B | Quantum Drive | 0.8 | 5.0 | 160.0 | 241 |
| 843 | Drake Cutter Scout | VK-00 | A | Quantum Drive | 0.8 | 5.0 | 160.0 | 210 |
| 844 | Drake Cutter Scout | Vulcan | D | Quantum Drive | 0.8 | 5.0 | 160.0 | 197 |
| 845 | Drake Cutter Scout | Wayfare | D | Quantum Drive | 0.8 | 5.0 | 160.0 | 170 |
| 846 | Drake Cutter Scout | Expedition | C | Quantum Drive | 0.8 | 5.0 | 160.0 | 189 |
| 847 | Drake Cutter Scout | Rush | C | Quantum Drive | 0.8 | 5.0 | 160.0 | 209 |
| 848 | MISC Reliant Sen | Goliath ★ | C | Quantum Drive | 0.8 | 5.0 | 160.0 | 219 |
| 849 | MISC Reliant Sen | Siren | B | Quantum Drive | 0.8 | 5.0 | 160.0 | 178 |
| 850 | MISC Reliant Sen | Voyage | B | Quantum Drive | 0.8 | 5.0 | 160.0 | 208 |
| 851 | MISC Reliant Sen | Eos | C | Quantum Drive | 0.8 | 5.0 | 160.0 | 199 |
| 852 | MISC Reliant Sen | Flood | D | Quantum Drive | 0.8 | 5.0 | 160.0 | 188 |
| 853 | MISC Reliant Sen | LightFire | C | Quantum Drive | 0.8 | 5.0 | 160.0 | 239 |
| 854 | MISC Reliant Sen | Hyperion | B | Quantum Drive | 0.8 | 5.0 | 160.0 | 219 |
| 855 | MISC Reliant Sen | Atlas | A | Quantum Drive | 0.8 | 5.0 | 160.0 | 259 |
| 856 | MISC Reliant Sen | FoxFire | B | Quantum Drive | 0.8 | 5.0 | 160.0 | 263 |
| 857 | MISC Reliant Sen | Burst | B | Quantum Drive | 0.8 | 5.0 | 160.0 | 230 |
| 858 | MISC Reliant Sen | Beacon | C | Quantum Drive | 0.8 | 5.0 | 160.0 | 161 |
| 859 | MISC Reliant Sen | Colossus | B | Quantum Drive | 0.8 | 5.0 | 160.0 | 241 |
| 860 | MISC Reliant Sen | VK-00 | A | Quantum Drive | 0.8 | 5.0 | 160.0 | 210 |
| 861 | MISC Reliant Sen | Vulcan | D | Quantum Drive | 0.8 | 5.0 | 160.0 | 197 |
| 862 | MISC Reliant Sen | Wayfare | D | Quantum Drive | 0.8 | 5.0 | 160.0 | 170 |
| 863 | MISC Reliant Sen | Expedition | C | Quantum Drive | 0.8 | 5.0 | 160.0 | 189 |
| 864 | MISC Reliant Sen | Rush | C | Quantum Drive | 0.8 | 5.0 | 160.0 | 209 |
| 865 | RSI Salvation | Goliath | C | Quantum Drive | 0.8 | 5.0 | 160.0 | 219 |
| 866 | RSI Salvation | Siren | B | Quantum Drive | 0.8 | 5.0 | 160.0 | 178 |
| 867 | RSI Salvation | Voyage | B | Quantum Drive | 0.8 | 5.0 | 160.0 | 208 |
| 868 | RSI Salvation | Eos | C | Quantum Drive | 0.8 | 5.0 | 160.0 | 199 |
| 869 | RSI Salvation | Flood | D | Quantum Drive | 0.8 | 5.0 | 160.0 | 188 |
| 870 | RSI Salvation | LightFire | C | Quantum Drive | 0.8 | 5.0 | 160.0 | 239 |
| 871 | RSI Salvation | Hyperion | B | Quantum Drive | 0.8 | 5.0 | 160.0 | 219 |
| 872 | RSI Salvation | Atlas | A | Quantum Drive | 0.8 | 5.0 | 160.0 | 259 |
| 873 | RSI Salvation | FoxFire | B | Quantum Drive | 0.8 | 5.0 | 160.0 | 263 |
| 874 | RSI Salvation | Burst | B | Quantum Drive | 0.8 | 5.0 | 160.0 | 230 |
| 875 | RSI Salvation | Beacon | C | Quantum Drive | 0.8 | 5.0 | 160.0 | 161 |
| 876 | RSI Salvation | Colossus ★ | B | Quantum Drive | 0.8 | 5.0 | 160.0 | 241 |
| 877 | RSI Salvation | VK-00 | A | Quantum Drive | 0.8 | 5.0 | 160.0 | 210 |
| 878 | RSI Salvation | Vulcan | D | Quantum Drive | 0.8 | 5.0 | 160.0 | 197 |
| 879 | RSI Salvation | Wayfare | D | Quantum Drive | 0.8 | 5.0 | 160.0 | 170 |
| 880 | RSI Salvation | Expedition | C | Quantum Drive | 0.8 | 5.0 | 160.0 | 189 |
| 881 | RSI Salvation | Rush | C | Quantum Drive | 0.8 | 5.0 | 160.0 | 209 |
| 882 | Aegis Avenger Stalker | Spectre | A | Quantum Drive | 0.6 | 4.0 | 150.0 | 218 |
| 883 | Aegis Avenger Stalker | Zephyr | B | Quantum Drive | 0.6 | 4.0 | 150.0 | 184 |
| 884 | Aegis Avenger Stalker | Drift | C | Quantum Drive | 0.6 | 4.0 | 150.0 | 167 |
| 885 | Aegis Avenger Titan | Spectre | A | Quantum Drive | 0.6 | 4.0 | 150.0 | 218 |
| 886 | Aegis Avenger Titan | Zephyr | B | Quantum Drive | 0.6 | 4.0 | 150.0 | 184 |
| 887 | Aegis Avenger Titan | Drift | C | Quantum Drive | 0.6 | 4.0 | 150.0 | 167 |
| 888 | Aegis Avenger Titan Renegade | Spectre | A | Quantum Drive | 0.6 | 4.0 | 150.0 | 218 |
| 889 | Aegis Avenger Titan Renegade | Zephyr | B | Quantum Drive | 0.6 | 4.0 | 150.0 | 184 |
| 890 | Aegis Avenger Titan Renegade | Drift | C | Quantum Drive | 0.6 | 4.0 | 150.0 | 167 |
| 891 | Aegis Avenger Warlock | Spectre | A | Quantum Drive | 0.6 | 4.0 | 150.0 | 218 |
| 892 | Aegis Avenger Warlock | Zephyr | B | Quantum Drive | 0.6 | 4.0 | 150.0 | 184 |
| 893 | Aegis Avenger Warlock | Drift | C | Quantum Drive | 0.6 | 4.0 | 150.0 | 167 |
| 894 | Aegis Gladius | Spectre | A | Quantum Drive | 0.6 | 4.0 | 150.0 | 218 |
| 895 | Aegis Gladius | Zephyr | B | Quantum Drive | 0.6 | 4.0 | 150.0 | 184 |
| 896 | Aegis Gladius | Drift | C | Quantum Drive | 0.6 | 4.0 | 150.0 | 167 |
| 897 | Aegis Gladius Valiant | Spectre | A | Quantum Drive | 0.6 | 4.0 | 150.0 | 218 |
| 898 | Aegis Gladius Valiant | Zephyr | B | Quantum Drive | 0.6 | 4.0 | 150.0 | 184 |
| 899 | Aegis Gladius Valiant | Drift | C | Quantum Drive | 0.6 | 4.0 | 150.0 | 167 |
| 900 | Anvil Arrow | Spectre | A | Quantum Drive | 0.6 | 4.0 | 150.0 | 218 |
| 901 | Anvil Arrow | Zephyr | B | Quantum Drive | 0.6 | 4.0 | 150.0 | 184 |
| 902 | Anvil Arrow | Drift | C | Quantum Drive | 0.6 | 4.0 | 150.0 | 167 |
| 903 | Anvil Hawk | Spectre | A | Quantum Drive | 0.6 | 4.0 | 150.0 | 218 |
| 904 | Anvil Hawk | Zephyr | B | Quantum Drive | 0.6 | 4.0 | 150.0 | 184 |
| 905 | Anvil Hawk | Drift | C | Quantum Drive | 0.6 | 4.0 | 150.0 | 167 |
| 906 | Aopoa Khartu-al | Spectre | A | Quantum Drive | 0.6 | 4.0 | 150.0 | 218 |
| 907 | Aopoa Khartu-al | Zephyr | B | Quantum Drive | 0.6 | 4.0 | 150.0 | 184 |
| 908 | Aopoa Khartu-al | Drift | C | Quantum Drive | 0.6 | 4.0 | 150.0 | 167 |
| 909 | C.O. Mustang Alpha | Spectre | A | Quantum Drive | 0.6 | 4.0 | 150.0 | 218 |
| 910 | C.O. Mustang Alpha | Zephyr | B | Quantum Drive | 0.6 | 4.0 | 150.0 | 184 |
| 911 | C.O. Mustang Alpha | Drift | C | Quantum Drive | 0.6 | 4.0 | 150.0 | 167 |
| 912 | C.O. Mustang Delta | Spectre | A | Quantum Drive | 0.6 | 4.0 | 150.0 | 218 |
| 913 | C.O. Mustang Delta | Zephyr | B | Quantum Drive | 0.6 | 4.0 | 150.0 | 184 |
| 914 | C.O. Mustang Delta | Drift | C | Quantum Drive | 0.6 | 4.0 | 150.0 | 167 |
| 915 | C.O. Mustang Gamma | Spectre | A | Quantum Drive | 0.6 | 4.0 | 150.0 | 218 |
| 916 | C.O. Mustang Gamma | Zephyr | B | Quantum Drive | 0.6 | 4.0 | 150.0 | 184 |
| 917 | C.O. Mustang Gamma | Drift | C | Quantum Drive | 0.6 | 4.0 | 150.0 | 167 |
| 918 | Esperia Blade | Spectre | A | Quantum Drive | 0.6 | 4.0 | 150.0 | 218 |
| 919 | Esperia Blade | Zephyr | B | Quantum Drive | 0.6 | 4.0 | 150.0 | 184 |
| 920 | Esperia Blade | Drift | C | Quantum Drive | 0.6 | 4.0 | 150.0 | 167 |
| 921 | Esperia Talon | Spectre | A | Quantum Drive | 0.6 | 4.0 | 150.0 | 218 |
| 922 | Esperia Talon | Zephyr | B | Quantum Drive | 0.6 | 4.0 | 150.0 | 184 |
| 923 | Esperia Talon | Drift ★ | C | Quantum Drive | 0.6 | 4.0 | 150.0 | 167 |
| 924 | Esperia Talon Shrike | Spectre | A | Quantum Drive | 0.6 | 4.0 | 150.0 | 218 |
| 925 | Esperia Talon Shrike | Zephyr | B | Quantum Drive | 0.6 | 4.0 | 150.0 | 184 |
| 926 | Esperia Talon Shrike | Drift ★ | C | Quantum Drive | 0.6 | 4.0 | 150.0 | 167 |
| 927 | Grey's Basher | Spectre | A | Quantum Drive | 0.6 | 4.0 | 150.0 | 218 |
| 928 | Grey's Basher | Zephyr | B | Quantum Drive | 0.6 | 4.0 | 150.0 | 184 |
| 929 | Grey's Basher | Drift | C | Quantum Drive | 0.6 | 4.0 | 150.0 | 167 |
| 930 | Kruger L-21 Wolf | Spectre | A | Quantum Drive | 0.6 | 4.0 | 150.0 | 218 |
| 931 | Kruger L-21 Wolf | Zephyr | B | Quantum Drive | 0.6 | 4.0 | 150.0 | 184 |
| 932 | Kruger L-21 Wolf | Drift | C | Quantum Drive | 0.6 | 4.0 | 150.0 | 167 |
| 933 | Kruger L-22 Alpha Wolf | Spectre | A | Quantum Drive | 0.6 | 4.0 | 150.0 | 218 |
| 934 | Kruger L-22 Alpha Wolf | Zephyr | B | Quantum Drive | 0.6 | 4.0 | 150.0 | 184 |
| 935 | Kruger L-22 Alpha Wolf | Drift | C | Quantum Drive | 0.6 | 4.0 | 150.0 | 167 |
| 936 | Mirai Razor | Spectre | A | Quantum Drive | 0.6 | 4.0 | 150.0 | 218 |
| 937 | Mirai Razor | Zephyr | B | Quantum Drive | 0.6 | 4.0 | 150.0 | 184 |
| 938 | Mirai Razor | Drift | C | Quantum Drive | 0.6 | 4.0 | 150.0 | 167 |
| 939 | Mirai Razor EX | Spectre | A | Quantum Drive | 0.6 | 4.0 | 150.0 | 218 |
| 940 | Mirai Razor EX | Zephyr | B | Quantum Drive | 0.6 | 4.0 | 150.0 | 184 |
| 941 | Mirai Razor EX | Drift | C | Quantum Drive | 0.6 | 4.0 | 150.0 | 167 |
| 942 | Mirai Razor LX | Spectre | A | Quantum Drive | 0.6 | 4.0 | 150.0 | 218 |
| 943 | Mirai Razor LX | Zephyr | B | Quantum Drive | 0.6 | 4.0 | 150.0 | 184 |
| 944 | Mirai Razor LX | Drift | C | Quantum Drive | 0.6 | 4.0 | 150.0 | 167 |
| 945 | Origin 350r | Spectre | A | Quantum Drive | 0.6 | 4.0 | 150.0 | 218 |
| 946 | Origin 350r | Zephyr | B | Quantum Drive | 0.6 | 4.0 | 150.0 | 184 |
| 947 | Origin 350r | Drift | C | Quantum Drive | 0.6 | 4.0 | 150.0 | 167 |
| 948 | Origin 85X Limited | Spectre | A | Quantum Drive | 0.6 | 4.0 | 150.0 | 218 |
| 949 | Origin 85X Limited | Zephyr | B | Quantum Drive | 0.6 | 4.0 | 150.0 | 184 |
| 950 | Origin 85X Limited | Drift | C | Quantum Drive | 0.6 | 4.0 | 150.0 | 167 |
| 951 | Origin M50 Interceptor | Spectre | A | Quantum Drive | 0.6 | 4.0 | 150.0 | 218 |
| 952 | Origin M50 Interceptor | Zephyr | B | Quantum Drive | 0.6 | 4.0 | 150.0 | 184 |
| 953 | Origin M50 Interceptor | Drift | C | Quantum Drive | 0.6 | 4.0 | 150.0 | 167 |
| 954 | C.O. Mustang Beta | Goliath | C | Quantum Drive | 0.7 | 5.0 | 140.0 | 219 |
| 955 | C.O. Mustang Beta | Siren | B | Quantum Drive | 0.7 | 5.0 | 140.0 | 178 |
| 956 | C.O. Mustang Beta | Voyage | B | Quantum Drive | 0.7 | 5.0 | 140.0 | 208 |
| 957 | C.O. Mustang Beta | Eos | C | Quantum Drive | 0.7 | 5.0 | 140.0 | 199 |
| 958 | C.O. Mustang Beta | Flood | D | Quantum Drive | 0.7 | 5.0 | 140.0 | 188 |
| 959 | C.O. Mustang Beta | LightFire | C | Quantum Drive | 0.7 | 5.0 | 140.0 | 239 |
| 960 | C.O. Mustang Beta | Hyperion | B | Quantum Drive | 0.7 | 5.0 | 140.0 | 219 |
| 961 | C.O. Mustang Beta | Atlas | A | Quantum Drive | 0.7 | 5.0 | 140.0 | 259 |
| 962 | C.O. Mustang Beta | FoxFire | B | Quantum Drive | 0.7 | 5.0 | 140.0 | 263 |
| 963 | C.O. Mustang Beta | Burst | B | Quantum Drive | 0.7 | 5.0 | 140.0 | 230 |
| 964 | C.O. Mustang Beta | Beacon | C | Quantum Drive | 0.7 | 5.0 | 140.0 | 161 |
| 965 | C.O. Mustang Beta | Colossus | B | Quantum Drive | 0.7 | 5.0 | 140.0 | 241 |
| 966 | C.O. Mustang Beta | VK-00 | A | Quantum Drive | 0.7 | 5.0 | 140.0 | 210 |
| 967 | C.O. Mustang Beta | Vulcan | D | Quantum Drive | 0.7 | 5.0 | 140.0 | 197 |
| 968 | C.O. Mustang Beta | Wayfare | D | Quantum Drive | 0.7 | 5.0 | 140.0 | 170 |
| 969 | C.O. Mustang Beta | Expedition | C | Quantum Drive | 0.7 | 5.0 | 140.0 | 189 |
| 970 | C.O. Mustang Beta | Rush ★ | C | Quantum Drive | 0.7 | 5.0 | 140.0 | 209 |
| 971 | Drake Buccaneer | Goliath | C | Quantum Drive | 0.7 | 5.0 | 140.0 | 219 |
| 972 | Drake Buccaneer | Siren | B | Quantum Drive | 0.7 | 5.0 | 140.0 | 178 |
| 973 | Drake Buccaneer | Voyage | B | Quantum Drive | 0.7 | 5.0 | 140.0 | 208 |
| 974 | Drake Buccaneer | Eos | C | Quantum Drive | 0.7 | 5.0 | 140.0 | 199 |
| 975 | Drake Buccaneer | Flood | D | Quantum Drive | 0.7 | 5.0 | 140.0 | 188 |
| 976 | Drake Buccaneer | LightFire | C | Quantum Drive | 0.7 | 5.0 | 140.0 | 239 |
| 977 | Drake Buccaneer | Hyperion | B | Quantum Drive | 0.7 | 5.0 | 140.0 | 219 |
| 978 | Drake Buccaneer | Atlas | A | Quantum Drive | 0.7 | 5.0 | 140.0 | 259 |
| 979 | Drake Buccaneer | FoxFire | B | Quantum Drive | 0.7 | 5.0 | 140.0 | 263 |
| 980 | Drake Buccaneer | Burst | B | Quantum Drive | 0.7 | 5.0 | 140.0 | 230 |
| 981 | Drake Buccaneer | Beacon | C | Quantum Drive | 0.7 | 5.0 | 140.0 | 161 |
| 982 | Drake Buccaneer | Colossus | B | Quantum Drive | 0.7 | 5.0 | 140.0 | 241 |
| 983 | Drake Buccaneer | VK-00 | A | Quantum Drive | 0.7 | 5.0 | 140.0 | 210 |
| 984 | Drake Buccaneer | Vulcan | D | Quantum Drive | 0.7 | 5.0 | 140.0 | 197 |
| 985 | Drake Buccaneer | Wayfare | D | Quantum Drive | 0.7 | 5.0 | 140.0 | 170 |
| 986 | Drake Buccaneer | Expedition | C | Quantum Drive | 0.7 | 5.0 | 140.0 | 189 |
| 987 | Drake Buccaneer | Rush ★ | C | Quantum Drive | 0.7 | 5.0 | 140.0 | 209 |
| 988 | MISC Reliant Kore | Goliath | C | Quantum Drive | 0.7 | 5.0 | 140.0 | 219 |
| 989 | MISC Reliant Kore | Siren | B | Quantum Drive | 0.7 | 5.0 | 140.0 | 178 |
| 990 | MISC Reliant Kore | Voyage | B | Quantum Drive | 0.7 | 5.0 | 140.0 | 208 |
| 991 | MISC Reliant Kore | Eos | C | Quantum Drive | 0.7 | 5.0 | 140.0 | 199 |
| 992 | MISC Reliant Kore | Flood | D | Quantum Drive | 0.7 | 5.0 | 140.0 | 188 |
| 993 | MISC Reliant Kore | LightFire | C | Quantum Drive | 0.7 | 5.0 | 140.0 | 239 |
| 994 | MISC Reliant Kore | Hyperion | B | Quantum Drive | 0.7 | 5.0 | 140.0 | 219 |
| 995 | MISC Reliant Kore | Atlas | A | Quantum Drive | 0.7 | 5.0 | 140.0 | 259 |
| 996 | MISC Reliant Kore | FoxFire | B | Quantum Drive | 0.7 | 5.0 | 140.0 | 263 |
| 997 | MISC Reliant Kore | Burst | B | Quantum Drive | 0.7 | 5.0 | 140.0 | 230 |
| 998 | MISC Reliant Kore | Beacon | C | Quantum Drive | 0.7 | 5.0 | 140.0 | 161 |
| 999 | MISC Reliant Kore | Colossus | B | Quantum Drive | 0.7 | 5.0 | 140.0 | 241 |
| 1000 | MISC Reliant Kore | VK-00 | A | Quantum Drive | 0.7 | 5.0 | 140.0 | 210 |
| 1001 | MISC Reliant Kore | Vulcan | D | Quantum Drive | 0.7 | 5.0 | 140.0 | 197 |
| 1002 | MISC Reliant Kore | Wayfare | D | Quantum Drive | 0.7 | 5.0 | 140.0 | 170 |
| 1003 | MISC Reliant Kore | Expedition | C | Quantum Drive | 0.7 | 5.0 | 140.0 | 189 |
| 1004 | MISC Reliant Kore | Rush ★ | C | Quantum Drive | 0.7 | 5.0 | 140.0 | 209 |
| 1005 | MISC Reliant Mako | Goliath | C | Quantum Drive | 0.7 | 5.0 | 140.0 | 219 |
| 1006 | MISC Reliant Mako | Siren | B | Quantum Drive | 0.7 | 5.0 | 140.0 | 178 |
| 1007 | MISC Reliant Mako | Voyage | B | Quantum Drive | 0.7 | 5.0 | 140.0 | 208 |
| 1008 | MISC Reliant Mako | Eos | C | Quantum Drive | 0.7 | 5.0 | 140.0 | 199 |
| 1009 | MISC Reliant Mako | Flood | D | Quantum Drive | 0.7 | 5.0 | 140.0 | 188 |
| 1010 | MISC Reliant Mako | LightFire | C | Quantum Drive | 0.7 | 5.0 | 140.0 | 239 |
| 1011 | MISC Reliant Mako | Hyperion | B | Quantum Drive | 0.7 | 5.0 | 140.0 | 219 |
| 1012 | MISC Reliant Mako | Atlas | A | Quantum Drive | 0.7 | 5.0 | 140.0 | 259 |
| 1013 | MISC Reliant Mako | FoxFire | B | Quantum Drive | 0.7 | 5.0 | 140.0 | 263 |
| 1014 | MISC Reliant Mako | Burst | B | Quantum Drive | 0.7 | 5.0 | 140.0 | 230 |
| 1015 | MISC Reliant Mako | Beacon | C | Quantum Drive | 0.7 | 5.0 | 140.0 | 161 |
| 1016 | MISC Reliant Mako | Colossus | B | Quantum Drive | 0.7 | 5.0 | 140.0 | 241 |
| 1017 | MISC Reliant Mako | VK-00 | A | Quantum Drive | 0.7 | 5.0 | 140.0 | 210 |
| 1018 | MISC Reliant Mako | Vulcan | D | Quantum Drive | 0.7 | 5.0 | 140.0 | 197 |
| 1019 | MISC Reliant Mako | Wayfare | D | Quantum Drive | 0.7 | 5.0 | 140.0 | 170 |
| 1020 | MISC Reliant Mako | Expedition | C | Quantum Drive | 0.7 | 5.0 | 140.0 | 189 |
| 1021 | MISC Reliant Mako | Rush | C | Quantum Drive | 0.7 | 5.0 | 140.0 | 209 |
| 1022 | MISC Reliant Tana | Goliath | C | Quantum Drive | 0.7 | 5.0 | 140.0 | 219 |
| 1023 | MISC Reliant Tana | Siren | B | Quantum Drive | 0.7 | 5.0 | 140.0 | 178 |
| 1024 | MISC Reliant Tana | Voyage | B | Quantum Drive | 0.7 | 5.0 | 140.0 | 208 |
| 1025 | MISC Reliant Tana | Eos | C | Quantum Drive | 0.7 | 5.0 | 140.0 | 199 |
| 1026 | MISC Reliant Tana | Flood | D | Quantum Drive | 0.7 | 5.0 | 140.0 | 188 |
| 1027 | MISC Reliant Tana | LightFire | C | Quantum Drive | 0.7 | 5.0 | 140.0 | 239 |
| 1028 | MISC Reliant Tana | Hyperion | B | Quantum Drive | 0.7 | 5.0 | 140.0 | 219 |
| 1029 | MISC Reliant Tana | Atlas | A | Quantum Drive | 0.7 | 5.0 | 140.0 | 259 |
| 1030 | MISC Reliant Tana | FoxFire | B | Quantum Drive | 0.7 | 5.0 | 140.0 | 263 |
| 1031 | MISC Reliant Tana | Burst | B | Quantum Drive | 0.7 | 5.0 | 140.0 | 230 |
| 1032 | MISC Reliant Tana | Beacon ★ | C | Quantum Drive | 0.7 | 5.0 | 140.0 | 161 |
| 1033 | MISC Reliant Tana | Colossus | B | Quantum Drive | 0.7 | 5.0 | 140.0 | 241 |
| 1034 | MISC Reliant Tana | VK-00 | A | Quantum Drive | 0.7 | 5.0 | 140.0 | 210 |
| 1035 | MISC Reliant Tana | Vulcan | D | Quantum Drive | 0.7 | 5.0 | 140.0 | 197 |
| 1036 | MISC Reliant Tana | Wayfare | D | Quantum Drive | 0.7 | 5.0 | 140.0 | 170 |
| 1037 | MISC Reliant Tana | Expedition | C | Quantum Drive | 0.7 | 5.0 | 140.0 | 189 |
| 1038 | MISC Reliant Tana | Rush | C | Quantum Drive | 0.7 | 5.0 | 140.0 | 209 |
| 1039 | Origin 300i | Goliath | C | Quantum Drive | 0.7 | 5.0 | 140.0 | 219 |
| 1040 | Origin 300i | Siren | B | Quantum Drive | 0.7 | 5.0 | 140.0 | 178 |
| 1041 | Origin 300i | Voyage | B | Quantum Drive | 0.7 | 5.0 | 140.0 | 208 |
| 1042 | Origin 300i | Eos | C | Quantum Drive | 0.7 | 5.0 | 140.0 | 199 |
| 1043 | Origin 300i | Flood | D | Quantum Drive | 0.7 | 5.0 | 140.0 | 188 |
| 1044 | Origin 300i | LightFire | C | Quantum Drive | 0.7 | 5.0 | 140.0 | 239 |
| 1045 | Origin 300i | Hyperion | B | Quantum Drive | 0.7 | 5.0 | 140.0 | 219 |
| 1046 | Origin 300i | Atlas | A | Quantum Drive | 0.7 | 5.0 | 140.0 | 259 |
| 1047 | Origin 300i | FoxFire | B | Quantum Drive | 0.7 | 5.0 | 140.0 | 263 |
| 1048 | Origin 300i | Burst | B | Quantum Drive | 0.7 | 5.0 | 140.0 | 230 |
| 1049 | Origin 300i | Beacon | C | Quantum Drive | 0.7 | 5.0 | 140.0 | 161 |
| 1050 | Origin 300i | Colossus | B | Quantum Drive | 0.7 | 5.0 | 140.0 | 241 |
| 1051 | Origin 300i | VK-00 | A | Quantum Drive | 0.7 | 5.0 | 140.0 | 210 |
| 1052 | Origin 300i | Vulcan | D | Quantum Drive | 0.7 | 5.0 | 140.0 | 197 |
| 1053 | Origin 300i | Wayfare | D | Quantum Drive | 0.7 | 5.0 | 140.0 | 170 |
| 1054 | Origin 300i | Expedition ★ | C | Quantum Drive | 0.7 | 5.0 | 140.0 | 189 |
| 1055 | Origin 300i | Rush | C | Quantum Drive | 0.7 | 5.0 | 140.0 | 209 |
| 1056 | Origin 325a | Goliath | C | Quantum Drive | 0.7 | 5.0 | 140.0 | 219 |
| 1057 | Origin 325a | Siren | B | Quantum Drive | 0.7 | 5.0 | 140.0 | 178 |
| 1058 | Origin 325a | Voyage | B | Quantum Drive | 0.7 | 5.0 | 140.0 | 208 |
| 1059 | Origin 325a | Eos | C | Quantum Drive | 0.7 | 5.0 | 140.0 | 199 |
| 1060 | Origin 325a | Flood | D | Quantum Drive | 0.7 | 5.0 | 140.0 | 188 |
| 1061 | Origin 325a | LightFire | C | Quantum Drive | 0.7 | 5.0 | 140.0 | 239 |
| 1062 | Origin 325a | Hyperion | B | Quantum Drive | 0.7 | 5.0 | 140.0 | 219 |
| 1063 | Origin 325a | Atlas | A | Quantum Drive | 0.7 | 5.0 | 140.0 | 259 |
| 1064 | Origin 325a | FoxFire | B | Quantum Drive | 0.7 | 5.0 | 140.0 | 263 |
| 1065 | Origin 325a | Burst | B | Quantum Drive | 0.7 | 5.0 | 140.0 | 230 |
| 1066 | Origin 325a | Beacon ★ | C | Quantum Drive | 0.7 | 5.0 | 140.0 | 161 |
| 1067 | Origin 325a | Colossus | B | Quantum Drive | 0.7 | 5.0 | 140.0 | 241 |
| 1068 | Origin 325a | VK-00 | A | Quantum Drive | 0.7 | 5.0 | 140.0 | 210 |
| 1069 | Origin 325a | Vulcan | D | Quantum Drive | 0.7 | 5.0 | 140.0 | 197 |
| 1070 | Origin 325a | Wayfare | D | Quantum Drive | 0.7 | 5.0 | 140.0 | 170 |
| 1071 | Origin 325a | Expedition | C | Quantum Drive | 0.7 | 5.0 | 140.0 | 189 |
| 1072 | Origin 325a | Rush | C | Quantum Drive | 0.7 | 5.0 | 140.0 | 209 |
| 1073 | Aegis Avenger Stalker | Goliath | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 219 |
| 1074 | Aegis Avenger Stalker | Siren | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 178 |
| 1075 | Aegis Avenger Stalker | Voyage | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 208 |
| 1076 | Aegis Avenger Stalker | Eos | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 199 |
| 1077 | Aegis Avenger Stalker | Flood | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 188 |
| 1078 | Aegis Avenger Stalker | LightFire | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 239 |
| 1079 | Aegis Avenger Stalker | Hyperion | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 219 |
| 1080 | Aegis Avenger Stalker | Atlas | A | Quantum Drive | 0.6 | 5.0 | 120.0 | 259 |
| 1081 | Aegis Avenger Stalker | FoxFire | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 263 |
| 1082 | Aegis Avenger Stalker | Burst | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 230 |
| 1083 | Aegis Avenger Stalker | Beacon | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 161 |
| 1084 | Aegis Avenger Stalker | Colossus | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 241 |
| 1085 | Aegis Avenger Stalker | VK-00 | A | Quantum Drive | 0.6 | 5.0 | 120.0 | 210 |
| 1086 | Aegis Avenger Stalker | Vulcan | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 197 |
| 1087 | Aegis Avenger Stalker | Wayfare | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 170 |
| 1088 | Aegis Avenger Stalker | Expedition ★ | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 189 |
| 1089 | Aegis Avenger Stalker | Rush | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 209 |
| 1090 | Aegis Avenger Titan | Goliath | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 219 |
| 1091 | Aegis Avenger Titan | Siren | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 178 |
| 1092 | Aegis Avenger Titan | Voyage | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 208 |
| 1093 | Aegis Avenger Titan | Eos | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 199 |
| 1094 | Aegis Avenger Titan | Flood | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 188 |
| 1095 | Aegis Avenger Titan | LightFire | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 239 |
| 1096 | Aegis Avenger Titan | Hyperion | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 219 |
| 1097 | Aegis Avenger Titan | Atlas | A | Quantum Drive | 0.6 | 5.0 | 120.0 | 259 |
| 1098 | Aegis Avenger Titan | FoxFire | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 263 |
| 1099 | Aegis Avenger Titan | Burst | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 230 |
| 1100 | Aegis Avenger Titan | Beacon | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 161 |
| 1101 | Aegis Avenger Titan | Colossus | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 241 |
| 1102 | Aegis Avenger Titan | VK-00 | A | Quantum Drive | 0.6 | 5.0 | 120.0 | 210 |
| 1103 | Aegis Avenger Titan | Vulcan | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 197 |
| 1104 | Aegis Avenger Titan | Wayfare | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 170 |
| 1105 | Aegis Avenger Titan | Expedition ★ | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 189 |
| 1106 | Aegis Avenger Titan | Rush | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 209 |
| 1107 | Aegis Avenger Titan Renegade | Goliath | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 219 |
| 1108 | Aegis Avenger Titan Renegade | Siren | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 178 |
| 1109 | Aegis Avenger Titan Renegade | Voyage | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 208 |
| 1110 | Aegis Avenger Titan Renegade | Eos | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 199 |
| 1111 | Aegis Avenger Titan Renegade | Flood | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 188 |
| 1112 | Aegis Avenger Titan Renegade | LightFire | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 239 |
| 1113 | Aegis Avenger Titan Renegade | Hyperion | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 219 |
| 1114 | Aegis Avenger Titan Renegade | Atlas | A | Quantum Drive | 0.6 | 5.0 | 120.0 | 259 |
| 1115 | Aegis Avenger Titan Renegade | FoxFire | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 263 |
| 1116 | Aegis Avenger Titan Renegade | Burst | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 230 |
| 1117 | Aegis Avenger Titan Renegade | Beacon | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 161 |
| 1118 | Aegis Avenger Titan Renegade | Colossus | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 241 |
| 1119 | Aegis Avenger Titan Renegade | VK-00 | A | Quantum Drive | 0.6 | 5.0 | 120.0 | 210 |
| 1120 | Aegis Avenger Titan Renegade | Vulcan | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 197 |
| 1121 | Aegis Avenger Titan Renegade | Wayfare | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 170 |
| 1122 | Aegis Avenger Titan Renegade | Expedition ★ | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 189 |
| 1123 | Aegis Avenger Titan Renegade | Rush | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 209 |
| 1124 | Aegis Avenger Warlock | Goliath | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 219 |
| 1125 | Aegis Avenger Warlock | Siren | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 178 |
| 1126 | Aegis Avenger Warlock | Voyage | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 208 |
| 1127 | Aegis Avenger Warlock | Eos | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 199 |
| 1128 | Aegis Avenger Warlock | Flood | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 188 |
| 1129 | Aegis Avenger Warlock | LightFire | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 239 |
| 1130 | Aegis Avenger Warlock | Hyperion | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 219 |
| 1131 | Aegis Avenger Warlock | Atlas | A | Quantum Drive | 0.6 | 5.0 | 120.0 | 259 |
| 1132 | Aegis Avenger Warlock | FoxFire | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 263 |
| 1133 | Aegis Avenger Warlock | Burst | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 230 |
| 1134 | Aegis Avenger Warlock | Beacon | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 161 |
| 1135 | Aegis Avenger Warlock | Colossus | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 241 |
| 1136 | Aegis Avenger Warlock | VK-00 | A | Quantum Drive | 0.6 | 5.0 | 120.0 | 210 |
| 1137 | Aegis Avenger Warlock | Vulcan | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 197 |
| 1138 | Aegis Avenger Warlock | Wayfare | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 170 |
| 1139 | Aegis Avenger Warlock | Expedition ★ | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 189 |
| 1140 | Aegis Avenger Warlock | Rush | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 209 |
| 1141 | Aegis Gladius | Goliath | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 219 |
| 1142 | Aegis Gladius | Siren | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 178 |
| 1143 | Aegis Gladius | Voyage | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 208 |
| 1144 | Aegis Gladius | Eos | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 199 |
| 1145 | Aegis Gladius | Flood | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 188 |
| 1146 | Aegis Gladius | LightFire | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 239 |
| 1147 | Aegis Gladius | Hyperion | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 219 |
| 1148 | Aegis Gladius | Atlas | A | Quantum Drive | 0.6 | 5.0 | 120.0 | 259 |
| 1149 | Aegis Gladius | FoxFire | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 263 |
| 1150 | Aegis Gladius | Burst | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 230 |
| 1151 | Aegis Gladius | Beacon ★ | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 161 |
| 1152 | Aegis Gladius | Colossus | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 241 |
| 1153 | Aegis Gladius | VK-00 | A | Quantum Drive | 0.6 | 5.0 | 120.0 | 210 |
| 1154 | Aegis Gladius | Vulcan | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 197 |
| 1155 | Aegis Gladius | Wayfare | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 170 |
| 1156 | Aegis Gladius | Expedition | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 189 |
| 1157 | Aegis Gladius | Rush | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 209 |
| 1158 | Aegis Gladius Valiant | Goliath | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 219 |
| 1159 | Aegis Gladius Valiant | Siren | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 178 |
| 1160 | Aegis Gladius Valiant | Voyage | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 208 |
| 1161 | Aegis Gladius Valiant | Eos | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 199 |
| 1162 | Aegis Gladius Valiant | Flood | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 188 |
| 1163 | Aegis Gladius Valiant | LightFire | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 239 |
| 1164 | Aegis Gladius Valiant | Hyperion | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 219 |
| 1165 | Aegis Gladius Valiant | Atlas | A | Quantum Drive | 0.6 | 5.0 | 120.0 | 259 |
| 1166 | Aegis Gladius Valiant | FoxFire | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 263 |
| 1167 | Aegis Gladius Valiant | Burst | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 230 |
| 1168 | Aegis Gladius Valiant | Beacon ★ | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 161 |
| 1169 | Aegis Gladius Valiant | Colossus | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 241 |
| 1170 | Aegis Gladius Valiant | VK-00 | A | Quantum Drive | 0.6 | 5.0 | 120.0 | 210 |
| 1171 | Aegis Gladius Valiant | Vulcan | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 197 |
| 1172 | Aegis Gladius Valiant | Wayfare | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 170 |
| 1173 | Aegis Gladius Valiant | Expedition | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 189 |
| 1174 | Aegis Gladius Valiant | Rush | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 209 |
| 1175 | Anvil Arrow | Goliath | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 219 |
| 1176 | Anvil Arrow | Siren | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 178 |
| 1177 | Anvil Arrow | Voyage | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 208 |
| 1178 | Anvil Arrow | Eos | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 199 |
| 1179 | Anvil Arrow | Flood | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 188 |
| 1180 | Anvil Arrow | LightFire | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 239 |
| 1181 | Anvil Arrow | Hyperion | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 219 |
| 1182 | Anvil Arrow | Atlas | A | Quantum Drive | 0.6 | 5.0 | 120.0 | 259 |
| 1183 | Anvil Arrow | FoxFire | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 263 |
| 1184 | Anvil Arrow | Burst | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 230 |
| 1185 | Anvil Arrow | Beacon ★ | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 161 |
| 1186 | Anvil Arrow | Colossus | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 241 |
| 1187 | Anvil Arrow | VK-00 | A | Quantum Drive | 0.6 | 5.0 | 120.0 | 210 |
| 1188 | Anvil Arrow | Vulcan | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 197 |
| 1189 | Anvil Arrow | Wayfare | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 170 |
| 1190 | Anvil Arrow | Expedition | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 189 |
| 1191 | Anvil Arrow | Rush | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 209 |
| 1192 | Anvil Hawk | Goliath | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 219 |
| 1193 | Anvil Hawk | Siren | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 178 |
| 1194 | Anvil Hawk | Voyage | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 208 |
| 1195 | Anvil Hawk | Eos | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 199 |
| 1196 | Anvil Hawk | Flood | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 188 |
| 1197 | Anvil Hawk | LightFire | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 239 |
| 1198 | Anvil Hawk | Hyperion | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 219 |
| 1199 | Anvil Hawk | Atlas | A | Quantum Drive | 0.6 | 5.0 | 120.0 | 259 |
| 1200 | Anvil Hawk | FoxFire | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 263 |
| 1201 | Anvil Hawk | Burst | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 230 |
| 1202 | Anvil Hawk | Beacon | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 161 |
| 1203 | Anvil Hawk | Colossus | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 241 |
| 1204 | Anvil Hawk | VK-00 | A | Quantum Drive | 0.6 | 5.0 | 120.0 | 210 |
| 1205 | Anvil Hawk | Vulcan | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 197 |
| 1206 | Anvil Hawk | Wayfare | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 170 |
| 1207 | Anvil Hawk | Expedition | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 189 |
| 1208 | Anvil Hawk | Rush ★ | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 209 |
| 1209 | Aopoa Khartu-al | Goliath | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 219 |
| 1210 | Aopoa Khartu-al | Siren | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 178 |
| 1211 | Aopoa Khartu-al | Voyage | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 208 |
| 1212 | Aopoa Khartu-al | Eos ★ | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 199 |
| 1213 | Aopoa Khartu-al | Flood | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 188 |
| 1214 | Aopoa Khartu-al | LightFire | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 239 |
| 1215 | Aopoa Khartu-al | Hyperion | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 219 |
| 1216 | Aopoa Khartu-al | Atlas | A | Quantum Drive | 0.6 | 5.0 | 120.0 | 259 |
| 1217 | Aopoa Khartu-al | FoxFire | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 263 |
| 1218 | Aopoa Khartu-al | Burst | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 230 |
| 1219 | Aopoa Khartu-al | Beacon | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 161 |
| 1220 | Aopoa Khartu-al | Colossus | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 241 |
| 1221 | Aopoa Khartu-al | VK-00 | A | Quantum Drive | 0.6 | 5.0 | 120.0 | 210 |
| 1222 | Aopoa Khartu-al | Vulcan | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 197 |
| 1223 | Aopoa Khartu-al | Wayfare | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 170 |
| 1224 | Aopoa Khartu-al | Expedition | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 189 |
| 1225 | Aopoa Khartu-al | Rush | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 209 |
| 1226 | C.O. Mustang Alpha | Goliath | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 219 |
| 1227 | C.O. Mustang Alpha | Siren | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 178 |
| 1228 | C.O. Mustang Alpha | Voyage | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 208 |
| 1229 | C.O. Mustang Alpha | Eos | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 199 |
| 1230 | C.O. Mustang Alpha | Flood | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 188 |
| 1231 | C.O. Mustang Alpha | LightFire | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 239 |
| 1232 | C.O. Mustang Alpha | Hyperion | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 219 |
| 1233 | C.O. Mustang Alpha | Atlas | A | Quantum Drive | 0.6 | 5.0 | 120.0 | 259 |
| 1234 | C.O. Mustang Alpha | FoxFire | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 263 |
| 1235 | C.O. Mustang Alpha | Burst | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 230 |
| 1236 | C.O. Mustang Alpha | Beacon | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 161 |
| 1237 | C.O. Mustang Alpha | Colossus | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 241 |
| 1238 | C.O. Mustang Alpha | VK-00 | A | Quantum Drive | 0.6 | 5.0 | 120.0 | 210 |
| 1239 | C.O. Mustang Alpha | Vulcan | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 197 |
| 1240 | C.O. Mustang Alpha | Wayfare | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 170 |
| 1241 | C.O. Mustang Alpha | Expedition | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 189 |
| 1242 | C.O. Mustang Alpha | Rush ★ | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 209 |
| 1243 | C.O. Mustang Delta | Goliath | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 219 |
| 1244 | C.O. Mustang Delta | Siren | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 178 |
| 1245 | C.O. Mustang Delta | Voyage | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 208 |
| 1246 | C.O. Mustang Delta | Eos | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 199 |
| 1247 | C.O. Mustang Delta | Flood | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 188 |
| 1248 | C.O. Mustang Delta | LightFire | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 239 |
| 1249 | C.O. Mustang Delta | Hyperion | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 219 |
| 1250 | C.O. Mustang Delta | Atlas | A | Quantum Drive | 0.6 | 5.0 | 120.0 | 259 |
| 1251 | C.O. Mustang Delta | FoxFire | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 263 |
| 1252 | C.O. Mustang Delta | Burst | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 230 |
| 1253 | C.O. Mustang Delta | Beacon | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 161 |
| 1254 | C.O. Mustang Delta | Colossus | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 241 |
| 1255 | C.O. Mustang Delta | VK-00 | A | Quantum Drive | 0.6 | 5.0 | 120.0 | 210 |
| 1256 | C.O. Mustang Delta | Vulcan | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 197 |
| 1257 | C.O. Mustang Delta | Wayfare | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 170 |
| 1258 | C.O. Mustang Delta | Expedition | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 189 |
| 1259 | C.O. Mustang Delta | Rush ★ | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 209 |
| 1260 | C.O. Mustang Gamma | Goliath | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 219 |
| 1261 | C.O. Mustang Gamma | Siren | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 178 |
| 1262 | C.O. Mustang Gamma | Voyage | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 208 |
| 1263 | C.O. Mustang Gamma | Eos | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 199 |
| 1264 | C.O. Mustang Gamma | Flood | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 188 |
| 1265 | C.O. Mustang Gamma | LightFire | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 239 |
| 1266 | C.O. Mustang Gamma | Hyperion | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 219 |
| 1267 | C.O. Mustang Gamma | Atlas | A | Quantum Drive | 0.6 | 5.0 | 120.0 | 259 |
| 1268 | C.O. Mustang Gamma | FoxFire | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 263 |
| 1269 | C.O. Mustang Gamma | Burst | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 230 |
| 1270 | C.O. Mustang Gamma | Beacon | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 161 |
| 1271 | C.O. Mustang Gamma | Colossus | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 241 |
| 1272 | C.O. Mustang Gamma | VK-00 | A | Quantum Drive | 0.6 | 5.0 | 120.0 | 210 |
| 1273 | C.O. Mustang Gamma | Vulcan | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 197 |
| 1274 | C.O. Mustang Gamma | Wayfare | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 170 |
| 1275 | C.O. Mustang Gamma | Expedition | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 189 |
| 1276 | C.O. Mustang Gamma | Rush ★ | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 209 |
| 1277 | Esperia Blade | Goliath | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 219 |
| 1278 | Esperia Blade | Siren | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 178 |
| 1279 | Esperia Blade | Voyage | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 208 |
| 1280 | Esperia Blade | Eos | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 199 |
| 1281 | Esperia Blade | Flood | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 188 |
| 1282 | Esperia Blade | LightFire | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 239 |
| 1283 | Esperia Blade | Hyperion | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 219 |
| 1284 | Esperia Blade | Atlas | A | Quantum Drive | 0.6 | 5.0 | 120.0 | 259 |
| 1285 | Esperia Blade | FoxFire | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 263 |
| 1286 | Esperia Blade | Burst | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 230 |
| 1287 | Esperia Blade | Beacon | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 161 |
| 1288 | Esperia Blade | Colossus | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 241 |
| 1289 | Esperia Blade | VK-00 | A | Quantum Drive | 0.6 | 5.0 | 120.0 | 210 |
| 1290 | Esperia Blade | Vulcan | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 197 |
| 1291 | Esperia Blade | Wayfare | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 170 |
| 1292 | Esperia Blade | Expedition | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 189 |
| 1293 | Esperia Blade | Rush ★ | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 209 |
| 1294 | Esperia Talon | Goliath | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 219 |
| 1295 | Esperia Talon | Siren | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 178 |
| 1296 | Esperia Talon | Voyage | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 208 |
| 1297 | Esperia Talon | Eos | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 199 |
| 1298 | Esperia Talon | Flood | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 188 |
| 1299 | Esperia Talon | LightFire | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 239 |
| 1300 | Esperia Talon | Hyperion | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 219 |
| 1301 | Esperia Talon | Atlas | A | Quantum Drive | 0.6 | 5.0 | 120.0 | 259 |
| 1302 | Esperia Talon | FoxFire | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 263 |
| 1303 | Esperia Talon | Burst | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 230 |
| 1304 | Esperia Talon | Beacon | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 161 |
| 1305 | Esperia Talon | Colossus | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 241 |
| 1306 | Esperia Talon | VK-00 | A | Quantum Drive | 0.6 | 5.0 | 120.0 | 210 |
| 1307 | Esperia Talon | Vulcan | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 197 |
| 1308 | Esperia Talon | Wayfare | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 170 |
| 1309 | Esperia Talon | Expedition | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 189 |
| 1310 | Esperia Talon | Rush | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 209 |
| 1311 | Esperia Talon Shrike | Goliath | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 219 |
| 1312 | Esperia Talon Shrike | Siren | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 178 |
| 1313 | Esperia Talon Shrike | Voyage | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 208 |
| 1314 | Esperia Talon Shrike | Eos | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 199 |
| 1315 | Esperia Talon Shrike | Flood | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 188 |
| 1316 | Esperia Talon Shrike | LightFire | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 239 |
| 1317 | Esperia Talon Shrike | Hyperion | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 219 |
| 1318 | Esperia Talon Shrike | Atlas | A | Quantum Drive | 0.6 | 5.0 | 120.0 | 259 |
| 1319 | Esperia Talon Shrike | FoxFire | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 263 |
| 1320 | Esperia Talon Shrike | Burst | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 230 |
| 1321 | Esperia Talon Shrike | Beacon | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 161 |
| 1322 | Esperia Talon Shrike | Colossus | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 241 |
| 1323 | Esperia Talon Shrike | VK-00 | A | Quantum Drive | 0.6 | 5.0 | 120.0 | 210 |
| 1324 | Esperia Talon Shrike | Vulcan | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 197 |
| 1325 | Esperia Talon Shrike | Wayfare | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 170 |
| 1326 | Esperia Talon Shrike | Expedition | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 189 |
| 1327 | Esperia Talon Shrike | Rush | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 209 |
| 1328 | Grey's Basher | Goliath | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 219 |
| 1329 | Grey's Basher | Siren | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 178 |
| 1330 | Grey's Basher | Voyage | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 208 |
| 1331 | Grey's Basher | Eos ★ | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 199 |
| 1332 | Grey's Basher | Flood | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 188 |
| 1333 | Grey's Basher | LightFire | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 239 |
| 1334 | Grey's Basher | Hyperion | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 219 |
| 1335 | Grey's Basher | Atlas | A | Quantum Drive | 0.6 | 5.0 | 120.0 | 259 |
| 1336 | Grey's Basher | FoxFire | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 263 |
| 1337 | Grey's Basher | Burst | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 230 |
| 1338 | Grey's Basher | Beacon | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 161 |
| 1339 | Grey's Basher | Colossus | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 241 |
| 1340 | Grey's Basher | VK-00 | A | Quantum Drive | 0.6 | 5.0 | 120.0 | 210 |
| 1341 | Grey's Basher | Vulcan | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 197 |
| 1342 | Grey's Basher | Wayfare | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 170 |
| 1343 | Grey's Basher | Expedition | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 189 |
| 1344 | Grey's Basher | Rush | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 209 |
| 1345 | Kruger L-21 Wolf | Goliath | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 219 |
| 1346 | Kruger L-21 Wolf | Siren | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 178 |
| 1347 | Kruger L-21 Wolf | Voyage | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 208 |
| 1348 | Kruger L-21 Wolf | Eos | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 199 |
| 1349 | Kruger L-21 Wolf | Flood | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 188 |
| 1350 | Kruger L-21 Wolf | LightFire | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 239 |
| 1351 | Kruger L-21 Wolf | Hyperion | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 219 |
| 1352 | Kruger L-21 Wolf | Atlas | A | Quantum Drive | 0.6 | 5.0 | 120.0 | 259 |
| 1353 | Kruger L-21 Wolf | FoxFire ★ | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 263 |
| 1354 | Kruger L-21 Wolf | Burst | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 230 |
| 1355 | Kruger L-21 Wolf | Beacon | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 161 |
| 1356 | Kruger L-21 Wolf | Colossus | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 241 |
| 1357 | Kruger L-21 Wolf | VK-00 | A | Quantum Drive | 0.6 | 5.0 | 120.0 | 210 |
| 1358 | Kruger L-21 Wolf | Vulcan | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 197 |
| 1359 | Kruger L-21 Wolf | Wayfare | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 170 |
| 1360 | Kruger L-21 Wolf | Expedition | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 189 |
| 1361 | Kruger L-21 Wolf | Rush | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 209 |
| 1362 | Kruger L-22 Alpha Wolf | Goliath | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 219 |
| 1363 | Kruger L-22 Alpha Wolf | Siren | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 178 |
| 1364 | Kruger L-22 Alpha Wolf | Voyage | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 208 |
| 1365 | Kruger L-22 Alpha Wolf | Eos | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 199 |
| 1366 | Kruger L-22 Alpha Wolf | Flood | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 188 |
| 1367 | Kruger L-22 Alpha Wolf | LightFire | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 239 |
| 1368 | Kruger L-22 Alpha Wolf | Hyperion | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 219 |
| 1369 | Kruger L-22 Alpha Wolf | Atlas | A | Quantum Drive | 0.6 | 5.0 | 120.0 | 259 |
| 1370 | Kruger L-22 Alpha Wolf | FoxFire | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 263 |
| 1371 | Kruger L-22 Alpha Wolf | Burst | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 230 |
| 1372 | Kruger L-22 Alpha Wolf | Beacon | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 161 |
| 1373 | Kruger L-22 Alpha Wolf | Colossus | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 241 |
| 1374 | Kruger L-22 Alpha Wolf | VK-00 ★ | A | Quantum Drive | 0.6 | 5.0 | 120.0 | 210 |
| 1375 | Kruger L-22 Alpha Wolf | Vulcan | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 197 |
| 1376 | Kruger L-22 Alpha Wolf | Wayfare | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 170 |
| 1377 | Kruger L-22 Alpha Wolf | Expedition | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 189 |
| 1378 | Kruger L-22 Alpha Wolf | Rush | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 209 |
| 1379 | Mirai Razor | Goliath | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 219 |
| 1380 | Mirai Razor | Siren | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 178 |
| 1381 | Mirai Razor | Voyage | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 208 |
| 1382 | Mirai Razor | Eos | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 199 |
| 1383 | Mirai Razor | Flood | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 188 |
| 1384 | Mirai Razor | LightFire ★ | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 239 |
| 1385 | Mirai Razor | Hyperion | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 219 |
| 1386 | Mirai Razor | Atlas | A | Quantum Drive | 0.6 | 5.0 | 120.0 | 259 |
| 1387 | Mirai Razor | FoxFire | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 263 |
| 1388 | Mirai Razor | Burst | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 230 |
| 1389 | Mirai Razor | Beacon | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 161 |
| 1390 | Mirai Razor | Colossus | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 241 |
| 1391 | Mirai Razor | VK-00 | A | Quantum Drive | 0.6 | 5.0 | 120.0 | 210 |
| 1392 | Mirai Razor | Vulcan | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 197 |
| 1393 | Mirai Razor | Wayfare | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 170 |
| 1394 | Mirai Razor | Expedition | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 189 |
| 1395 | Mirai Razor | Rush | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 209 |
| 1396 | Mirai Razor EX | Goliath | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 219 |
| 1397 | Mirai Razor EX | Siren | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 178 |
| 1398 | Mirai Razor EX | Voyage | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 208 |
| 1399 | Mirai Razor EX | Eos | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 199 |
| 1400 | Mirai Razor EX | Flood | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 188 |
| 1401 | Mirai Razor EX | LightFire ★ | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 239 |
| 1402 | Mirai Razor EX | Hyperion | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 219 |
| 1403 | Mirai Razor EX | Atlas | A | Quantum Drive | 0.6 | 5.0 | 120.0 | 259 |
| 1404 | Mirai Razor EX | FoxFire | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 263 |
| 1405 | Mirai Razor EX | Burst | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 230 |
| 1406 | Mirai Razor EX | Beacon | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 161 |
| 1407 | Mirai Razor EX | Colossus | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 241 |
| 1408 | Mirai Razor EX | VK-00 | A | Quantum Drive | 0.6 | 5.0 | 120.0 | 210 |
| 1409 | Mirai Razor EX | Vulcan | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 197 |
| 1410 | Mirai Razor EX | Wayfare | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 170 |
| 1411 | Mirai Razor EX | Expedition | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 189 |
| 1412 | Mirai Razor EX | Rush | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 209 |
| 1413 | Mirai Razor LX | Goliath | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 219 |
| 1414 | Mirai Razor LX | Siren | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 178 |
| 1415 | Mirai Razor LX | Voyage | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 208 |
| 1416 | Mirai Razor LX | Eos | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 199 |
| 1417 | Mirai Razor LX | Flood | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 188 |
| 1418 | Mirai Razor LX | LightFire ★ | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 239 |
| 1419 | Mirai Razor LX | Hyperion | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 219 |
| 1420 | Mirai Razor LX | Atlas | A | Quantum Drive | 0.6 | 5.0 | 120.0 | 259 |
| 1421 | Mirai Razor LX | FoxFire | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 263 |
| 1422 | Mirai Razor LX | Burst | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 230 |
| 1423 | Mirai Razor LX | Beacon | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 161 |
| 1424 | Mirai Razor LX | Colossus | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 241 |
| 1425 | Mirai Razor LX | VK-00 | A | Quantum Drive | 0.6 | 5.0 | 120.0 | 210 |
| 1426 | Mirai Razor LX | Vulcan | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 197 |
| 1427 | Mirai Razor LX | Wayfare | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 170 |
| 1428 | Mirai Razor LX | Expedition | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 189 |
| 1429 | Mirai Razor LX | Rush | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 209 |
| 1430 | Origin 350r | Goliath | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 219 |
| 1431 | Origin 350r | Siren | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 178 |
| 1432 | Origin 350r | Voyage | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 208 |
| 1433 | Origin 350r | Eos ★ | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 199 |
| 1434 | Origin 350r | Flood | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 188 |
| 1435 | Origin 350r | LightFire | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 239 |
| 1436 | Origin 350r | Hyperion | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 219 |
| 1437 | Origin 350r | Atlas | A | Quantum Drive | 0.6 | 5.0 | 120.0 | 259 |
| 1438 | Origin 350r | FoxFire | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 263 |
| 1439 | Origin 350r | Burst | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 230 |
| 1440 | Origin 350r | Beacon | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 161 |
| 1441 | Origin 350r | Colossus | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 241 |
| 1442 | Origin 350r | VK-00 | A | Quantum Drive | 0.6 | 5.0 | 120.0 | 210 |
| 1443 | Origin 350r | Vulcan | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 197 |
| 1444 | Origin 350r | Wayfare | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 170 |
| 1445 | Origin 350r | Expedition | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 189 |
| 1446 | Origin 350r | Rush | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 209 |
| 1447 | Origin 85X Limited | Goliath | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 219 |
| 1448 | Origin 85X Limited | Siren | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 178 |
| 1449 | Origin 85X Limited | Voyage | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 208 |
| 1450 | Origin 85X Limited | Eos | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 199 |
| 1451 | Origin 85X Limited | Flood | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 188 |
| 1452 | Origin 85X Limited | LightFire | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 239 |
| 1453 | Origin 85X Limited | Hyperion | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 219 |
| 1454 | Origin 85X Limited | Atlas | A | Quantum Drive | 0.6 | 5.0 | 120.0 | 259 |
| 1455 | Origin 85X Limited | FoxFire | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 263 |
| 1456 | Origin 85X Limited | Burst | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 230 |
| 1457 | Origin 85X Limited | Beacon ★ | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 161 |
| 1458 | Origin 85X Limited | Colossus | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 241 |
| 1459 | Origin 85X Limited | VK-00 | A | Quantum Drive | 0.6 | 5.0 | 120.0 | 210 |
| 1460 | Origin 85X Limited | Vulcan | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 197 |
| 1461 | Origin 85X Limited | Wayfare | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 170 |
| 1462 | Origin 85X Limited | Expedition | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 189 |
| 1463 | Origin 85X Limited | Rush | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 209 |
| 1464 | Origin M50 Interceptor | Goliath | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 219 |
| 1465 | Origin M50 Interceptor | Siren | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 178 |
| 1466 | Origin M50 Interceptor | Voyage | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 208 |
| 1467 | Origin M50 Interceptor | Eos | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 199 |
| 1468 | Origin M50 Interceptor | Flood | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 188 |
| 1469 | Origin M50 Interceptor | LightFire ★ | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 239 |
| 1470 | Origin M50 Interceptor | Hyperion | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 219 |
| 1471 | Origin M50 Interceptor | Atlas | A | Quantum Drive | 0.6 | 5.0 | 120.0 | 259 |
| 1472 | Origin M50 Interceptor | FoxFire | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 263 |
| 1473 | Origin M50 Interceptor | Burst | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 230 |
| 1474 | Origin M50 Interceptor | Beacon | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 161 |
| 1475 | Origin M50 Interceptor | Colossus | B | Quantum Drive | 0.6 | 5.0 | 120.0 | 241 |
| 1476 | Origin M50 Interceptor | VK-00 | A | Quantum Drive | 0.6 | 5.0 | 120.0 | 210 |
| 1477 | Origin M50 Interceptor | Vulcan | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 197 |
| 1478 | Origin M50 Interceptor | Wayfare | D | Quantum Drive | 0.6 | 5.0 | 120.0 | 170 |
| 1479 | Origin M50 Interceptor | Expedition | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 189 |
| 1480 | Origin M50 Interceptor | Rush | C | Quantum Drive | 0.6 | 5.0 | 120.0 | 209 |

## Quantum drive size 2 (46 ships, 920 combinations)

| # | Ship | Quantum drive | Grade | Class | Tank SCU | mSCU/Gm | Range Gm | Speed Mm/s |
|--|--|--|--|--|--|--|--|--|
| 1 | Origin 600i | Nova | C | Quantum Drive | 9.9 | 18.0 | 550.0 | 211 |
| 2 | Origin 600i | Spicule | A | Quantum Drive | 9.9 | 18.0 | 550.0 | 274 |
| 3 | Origin 600i | Bolt | B | Quantum Drive | 9.9 | 18.0 | 550.0 | 232 |
| 4 | Origin 600i Touring | Nova | C | Quantum Drive | 9.9 | 18.0 | 550.0 | 211 |
| 5 | Origin 600i Touring | Spicule | A | Quantum Drive | 9.9 | 18.0 | 550.0 | 274 |
| 6 | Origin 600i Touring | Bolt | B | Quantum Drive | 9.9 | 18.0 | 550.0 | 232 |
| 7 | RSI Apollo Medivac | Nova | C | Quantum Drive | 9.4 | 18.0 | 522.2 | 211 |
| 8 | RSI Apollo Medivac | Spicule | A | Quantum Drive | 9.4 | 18.0 | 522.2 | 274 |
| 9 | RSI Apollo Medivac | Bolt | B | Quantum Drive | 9.4 | 18.0 | 522.2 | 232 |
| 10 | RSI Apollo Triage | Nova | C | Quantum Drive | 9.4 | 18.0 | 522.2 | 211 |
| 11 | RSI Apollo Triage | Spicule | A | Quantum Drive | 9.4 | 18.0 | 522.2 | 274 |
| 12 | RSI Apollo Triage | Bolt | B | Quantum Drive | 9.4 | 18.0 | 522.2 | 232 |
| 13 | RSI Hermes | Nova | C | Quantum Drive | 9.4 | 18.0 | 522.2 | 211 |
| 14 | RSI Hermes | Spicule | A | Quantum Drive | 9.4 | 18.0 | 522.2 | 274 |
| 15 | RSI Hermes | Bolt | B | Quantum Drive | 9.4 | 18.0 | 522.2 | 232 |
| 16 | Origin 600i | Yaluk | D | Quantum Drive | 9.9 | 20.0 | 495.0 | 248 |
| 17 | Origin 600i | Bolon | C | Quantum Drive | 9.9 | 20.0 | 495.0 | 276 |
| 18 | Origin 600i | Huracan | B | Quantum Drive | 9.9 | 20.0 | 495.0 | 304 |
| 19 | Origin 600i Touring | Yaluk | D | Quantum Drive | 9.9 | 20.0 | 495.0 | 248 |
| 20 | Origin 600i Touring | Bolon | C | Quantum Drive | 9.9 | 20.0 | 495.0 | 276 |
| 21 | Origin 600i Touring | Huracan | B | Quantum Drive | 9.9 | 20.0 | 495.0 | 304 |
| 22 | MISC Starlancer MAX | Nova | C | Quantum Drive | 8.6 | 18.0 | 477.8 | 211 |
| 23 | MISC Starlancer MAX | Spicule | A | Quantum Drive | 8.6 | 18.0 | 477.8 | 274 |
| 24 | MISC Starlancer MAX | Bolt | B | Quantum Drive | 8.6 | 18.0 | 477.8 | 232 |
| 25 | MISC Starlancer TAC | Nova | C | Quantum Drive | 8.6 | 18.0 | 477.8 | 211 |
| 26 | MISC Starlancer TAC | Spicule | A | Quantum Drive | 8.6 | 18.0 | 477.8 | 274 |
| 27 | MISC Starlancer TAC | Bolt | B | Quantum Drive | 8.6 | 18.0 | 477.8 | 232 |
| 28 | Origin 600i | Crossfield | C | Quantum Drive | 9.9 | 21.0 | 471.4 | 203 |
| 29 | Origin 600i | XL-1 | A | Quantum Drive | 9.9 | 21.0 | 471.4 | 264 |
| 30 | Origin 600i | Yeager | B | Quantum Drive | 9.9 | 21.0 | 471.4 | 224 |
| 31 | Origin 600i Touring | Crossfield | C | Quantum Drive | 9.9 | 21.0 | 471.4 | 203 |
| 32 | Origin 600i Touring | XL-1 | A | Quantum Drive | 9.9 | 21.0 | 471.4 | 264 |
| 33 | Origin 600i Touring | Yeager | B | Quantum Drive | 9.9 | 21.0 | 471.4 | 224 |
| 34 | RSI Apollo Medivac | Yaluk | D | Quantum Drive | 9.4 | 20.0 | 470.0 | 248 |
| 35 | RSI Apollo Medivac | Bolon | C | Quantum Drive | 9.4 | 20.0 | 470.0 | 276 |
| 36 | RSI Apollo Medivac | Huracan | B | Quantum Drive | 9.4 | 20.0 | 470.0 | 304 |
| 37 | RSI Apollo Triage | Yaluk | D | Quantum Drive | 9.4 | 20.0 | 470.0 | 248 |
| 38 | RSI Apollo Triage | Bolon | C | Quantum Drive | 9.4 | 20.0 | 470.0 | 276 |
| 39 | RSI Apollo Triage | Huracan | B | Quantum Drive | 9.4 | 20.0 | 470.0 | 304 |
| 40 | RSI Hermes | Yaluk | D | Quantum Drive | 9.4 | 20.0 | 470.0 | 248 |
| 41 | RSI Hermes | Bolon | C | Quantum Drive | 9.4 | 20.0 | 470.0 | 276 |
| 42 | RSI Hermes | Huracan | B | Quantum Drive | 9.4 | 20.0 | 470.0 | 304 |
| 43 | MISC Hull B | Nova | C | Quantum Drive | 8.4 | 18.0 | 466.7 | 211 |
| 44 | MISC Hull B | Spicule | A | Quantum Drive | 8.4 | 18.0 | 466.7 | 274 |
| 45 | MISC Hull B | Bolt | B | Quantum Drive | 8.4 | 18.0 | 466.7 | 232 |
| 46 | Crusader Mercury Star Runner | Nova | C | Quantum Drive | 8.1 | 18.0 | 450.0 | 211 |
| 47 | Crusader Mercury Star Runner | Spicule | A | Quantum Drive | 8.1 | 18.0 | 450.0 | 274 |
| 48 | Crusader Mercury Star Runner | Bolt | B | Quantum Drive | 8.1 | 18.0 | 450.0 | 232 |
| 49 | Drake Corsair | Nova | C | Quantum Drive | 8.1 | 18.0 | 450.0 | 211 |
| 50 | Drake Corsair | Spicule | A | Quantum Drive | 8.1 | 18.0 | 450.0 | 274 |
| 51 | Drake Corsair | Bolt | B | Quantum Drive | 8.1 | 18.0 | 450.0 | 232 |
| 52 | Origin 400i | Nova | C | Quantum Drive | 8.1 | 18.0 | 450.0 | 211 |
| 53 | Origin 400i | Spicule | A | Quantum Drive | 8.1 | 18.0 | 450.0 | 274 |
| 54 | Origin 400i | Bolt | B | Quantum Drive | 8.1 | 18.0 | 450.0 | 232 |
| 55 | Origin 600i | Cascade | D | Quantum Drive | 9.9 | 22.0 | 450.0 | 237 |
| 56 | Origin 600i | SparkFire | C | Quantum Drive | 9.9 | 22.0 | 450.0 | 301 |
| 57 | Origin 600i | Flash | B | Quantum Drive | 9.9 | 22.0 | 450.0 | 290 |
| 58 | Origin 600i | Hemera | A | Quantum Drive | 9.9 | 22.0 | 450.0 | 326 |
| 59 | Origin 600i | Sojourn | B | Quantum Drive | 9.9 | 22.0 | 450.0 | 262 |
| 60 | Origin 600i | SunFire | B | Quantum Drive | 9.9 | 22.0 | 450.0 | 331 |
| 61 | Origin 600i | Aither | B | Quantum Drive | 9.9 | 22.0 | 450.0 | 276 |
| 62 | Origin 600i | Torrent | C | Quantum Drive | 9.9 | 22.0 | 450.0 | 263 |
| 63 | Origin 600i | Khaos | C | Quantum Drive | 9.9 | 22.0 | 450.0 | 251 |
| 64 | Origin 600i | Quest | D | Quantum Drive | 9.9 | 22.0 | 450.0 | 214 |
| 65 | Origin 600i | Odyssey ★ | C | Quantum Drive | 9.9 | 22.0 | 450.0 | 238 |
| 66 | Origin 600i Touring | Cascade | D | Quantum Drive | 9.9 | 22.0 | 450.0 | 237 |
| 67 | Origin 600i Touring | SparkFire | C | Quantum Drive | 9.9 | 22.0 | 450.0 | 301 |
| 68 | Origin 600i Touring | Flash | B | Quantum Drive | 9.9 | 22.0 | 450.0 | 290 |
| 69 | Origin 600i Touring | Hemera | A | Quantum Drive | 9.9 | 22.0 | 450.0 | 326 |
| 70 | Origin 600i Touring | Sojourn | B | Quantum Drive | 9.9 | 22.0 | 450.0 | 262 |
| 71 | Origin 600i Touring | SunFire | B | Quantum Drive | 9.9 | 22.0 | 450.0 | 331 |
| 72 | Origin 600i Touring | Aither | B | Quantum Drive | 9.9 | 22.0 | 450.0 | 276 |
| 73 | Origin 600i Touring | Torrent | C | Quantum Drive | 9.9 | 22.0 | 450.0 | 263 |
| 74 | Origin 600i Touring | Khaos | C | Quantum Drive | 9.9 | 22.0 | 450.0 | 251 |
| 75 | Origin 600i Touring | Quest | D | Quantum Drive | 9.9 | 22.0 | 450.0 | 214 |
| 76 | Origin 600i Touring | Odyssey ★ | C | Quantum Drive | 9.9 | 22.0 | 450.0 | 238 |
| 77 | RSI Apollo Medivac | Crossfield | C | Quantum Drive | 9.4 | 21.0 | 447.6 | 203 |
| 78 | RSI Apollo Medivac | XL-1 | A | Quantum Drive | 9.4 | 21.0 | 447.6 | 264 |
| 79 | RSI Apollo Medivac | Yeager | B | Quantum Drive | 9.4 | 21.0 | 447.6 | 224 |
| 80 | RSI Apollo Triage | Crossfield | C | Quantum Drive | 9.4 | 21.0 | 447.6 | 203 |
| 81 | RSI Apollo Triage | XL-1 | A | Quantum Drive | 9.4 | 21.0 | 447.6 | 264 |
| 82 | RSI Apollo Triage | Yeager | B | Quantum Drive | 9.4 | 21.0 | 447.6 | 224 |
| 83 | RSI Hermes | Crossfield | C | Quantum Drive | 9.4 | 21.0 | 447.6 | 203 |
| 84 | RSI Hermes | XL-1 | A | Quantum Drive | 9.4 | 21.0 | 447.6 | 264 |
| 85 | RSI Hermes | Yeager | B | Quantum Drive | 9.4 | 21.0 | 447.6 | 224 |
| 86 | MISC Starlancer MAX | Yaluk | D | Quantum Drive | 8.6 | 20.0 | 430.0 | 248 |
| 87 | MISC Starlancer MAX | Bolon | C | Quantum Drive | 8.6 | 20.0 | 430.0 | 276 |
| 88 | MISC Starlancer MAX | Huracan | B | Quantum Drive | 8.6 | 20.0 | 430.0 | 304 |
| 89 | MISC Starlancer TAC | Yaluk | D | Quantum Drive | 8.6 | 20.0 | 430.0 | 248 |
| 90 | MISC Starlancer TAC | Bolon | C | Quantum Drive | 8.6 | 20.0 | 430.0 | 276 |
| 91 | MISC Starlancer TAC | Huracan | B | Quantum Drive | 8.6 | 20.0 | 430.0 | 304 |
| 92 | Anvil Asgard | Nova | C | Quantum Drive | 7.7 | 18.0 | 427.8 | 211 |
| 93 | Anvil Asgard | Spicule | A | Quantum Drive | 7.7 | 18.0 | 427.8 | 274 |
| 94 | Anvil Asgard | Bolt | B | Quantum Drive | 7.7 | 18.0 | 427.8 | 232 |
| 95 | Anvil Valkyrie | Nova | C | Quantum Drive | 7.7 | 18.0 | 427.8 | 211 |
| 96 | Anvil Valkyrie | Spicule | A | Quantum Drive | 7.7 | 18.0 | 427.8 | 274 |
| 97 | Anvil Valkyrie | Bolt | B | Quantum Drive | 7.7 | 18.0 | 427.8 | 232 |
| 98 | RSI Constellation Mk IV Taurus | Nova | C | Quantum Drive | 7.7 | 18.0 | 427.8 | 211 |
| 99 | RSI Constellation Mk IV Taurus | Spicule | A | Quantum Drive | 7.7 | 18.0 | 427.8 | 274 |
| 100 | RSI Constellation Mk IV Taurus | Bolt | B | Quantum Drive | 7.7 | 18.0 | 427.8 | 232 |
| 101 | RSI Apollo Medivac | Cascade | D | Quantum Drive | 9.4 | 22.0 | 427.3 | 237 |
| 102 | RSI Apollo Medivac | SparkFire | C | Quantum Drive | 9.4 | 22.0 | 427.3 | 301 |
| 103 | RSI Apollo Medivac | Flash | B | Quantum Drive | 9.4 | 22.0 | 427.3 | 290 |
| 104 | RSI Apollo Medivac | Hemera | A | Quantum Drive | 9.4 | 22.0 | 427.3 | 326 |
| 105 | RSI Apollo Medivac | Sojourn | B | Quantum Drive | 9.4 | 22.0 | 427.3 | 262 |
| 106 | RSI Apollo Medivac | SunFire | B | Quantum Drive | 9.4 | 22.0 | 427.3 | 331 |
| 107 | RSI Apollo Medivac | Aither | B | Quantum Drive | 9.4 | 22.0 | 427.3 | 276 |
| 108 | RSI Apollo Medivac | Torrent | C | Quantum Drive | 9.4 | 22.0 | 427.3 | 263 |
| 109 | RSI Apollo Medivac | Khaos | C | Quantum Drive | 9.4 | 22.0 | 427.3 | 251 |
| 110 | RSI Apollo Medivac | Quest | D | Quantum Drive | 9.4 | 22.0 | 427.3 | 214 |
| 111 | RSI Apollo Medivac | Odyssey ★ | C | Quantum Drive | 9.4 | 22.0 | 427.3 | 238 |
| 112 | RSI Apollo Triage | Cascade | D | Quantum Drive | 9.4 | 22.0 | 427.3 | 237 |
| 113 | RSI Apollo Triage | SparkFire | C | Quantum Drive | 9.4 | 22.0 | 427.3 | 301 |
| 114 | RSI Apollo Triage | Flash | B | Quantum Drive | 9.4 | 22.0 | 427.3 | 290 |
| 115 | RSI Apollo Triage | Hemera | A | Quantum Drive | 9.4 | 22.0 | 427.3 | 326 |
| 116 | RSI Apollo Triage | Sojourn | B | Quantum Drive | 9.4 | 22.0 | 427.3 | 262 |
| 117 | RSI Apollo Triage | SunFire | B | Quantum Drive | 9.4 | 22.0 | 427.3 | 331 |
| 118 | RSI Apollo Triage | Aither | B | Quantum Drive | 9.4 | 22.0 | 427.3 | 276 |
| 119 | RSI Apollo Triage | Torrent | C | Quantum Drive | 9.4 | 22.0 | 427.3 | 263 |
| 120 | RSI Apollo Triage | Khaos | C | Quantum Drive | 9.4 | 22.0 | 427.3 | 251 |
| 121 | RSI Apollo Triage | Quest | D | Quantum Drive | 9.4 | 22.0 | 427.3 | 214 |
| 122 | RSI Apollo Triage | Odyssey ★ | C | Quantum Drive | 9.4 | 22.0 | 427.3 | 238 |
| 123 | RSI Hermes | Cascade | D | Quantum Drive | 9.4 | 22.0 | 427.3 | 237 |
| 124 | RSI Hermes | SparkFire | C | Quantum Drive | 9.4 | 22.0 | 427.3 | 301 |
| 125 | RSI Hermes | Flash | B | Quantum Drive | 9.4 | 22.0 | 427.3 | 290 |
| 126 | RSI Hermes | Hemera | A | Quantum Drive | 9.4 | 22.0 | 427.3 | 326 |
| 127 | RSI Hermes | Sojourn | B | Quantum Drive | 9.4 | 22.0 | 427.3 | 262 |
| 128 | RSI Hermes | SunFire | B | Quantum Drive | 9.4 | 22.0 | 427.3 | 331 |
| 129 | RSI Hermes | Aither | B | Quantum Drive | 9.4 | 22.0 | 427.3 | 276 |
| 130 | RSI Hermes | Torrent | C | Quantum Drive | 9.4 | 22.0 | 427.3 | 263 |
| 131 | RSI Hermes | Khaos | C | Quantum Drive | 9.4 | 22.0 | 427.3 | 251 |
| 132 | RSI Hermes | Quest | D | Quantum Drive | 9.4 | 22.0 | 427.3 | 214 |
| 133 | RSI Hermes | Odyssey ★ | C | Quantum Drive | 9.4 | 22.0 | 427.3 | 238 |
| 134 | MISC Hull B | Yaluk | D | Quantum Drive | 8.4 | 20.0 | 420.0 | 248 |
| 135 | MISC Hull B | Bolon | C | Quantum Drive | 8.4 | 20.0 | 420.0 | 276 |
| 136 | MISC Hull B | Huracan | B | Quantum Drive | 8.4 | 20.0 | 420.0 | 304 |
| 137 | Esperia Prowler Utility | Nova ★ | C | Quantum Drive | 7.5 | 18.0 | 416.7 | 211 |
| 138 | Esperia Prowler Utility | Spicule | A | Quantum Drive | 7.5 | 18.0 | 416.7 | 274 |
| 139 | Esperia Prowler Utility | Bolt | B | Quantum Drive | 7.5 | 18.0 | 416.7 | 232 |
| 140 | MISC Starlancer MAX | Crossfield | C | Quantum Drive | 8.6 | 21.0 | 409.5 | 203 |
| 141 | MISC Starlancer MAX | XL-1 | A | Quantum Drive | 8.6 | 21.0 | 409.5 | 264 |
| 142 | MISC Starlancer MAX | Yeager | B | Quantum Drive | 8.6 | 21.0 | 409.5 | 224 |
| 143 | MISC Starlancer TAC | Crossfield | C | Quantum Drive | 8.6 | 21.0 | 409.5 | 203 |
| 144 | MISC Starlancer TAC | XL-1 | A | Quantum Drive | 8.6 | 21.0 | 409.5 | 264 |
| 145 | MISC Starlancer TAC | Yeager | B | Quantum Drive | 8.6 | 21.0 | 409.5 | 224 |
| 146 | Crusader Mercury Star Runner | Yaluk | D | Quantum Drive | 8.1 | 20.0 | 405.0 | 248 |
| 147 | Crusader Mercury Star Runner | Bolon ★ | C | Quantum Drive | 8.1 | 20.0 | 405.0 | 276 |
| 148 | Crusader Mercury Star Runner | Huracan | B | Quantum Drive | 8.1 | 20.0 | 405.0 | 304 |
| 149 | Drake Corsair | Yaluk | D | Quantum Drive | 8.1 | 20.0 | 405.0 | 248 |
| 150 | Drake Corsair | Bolon | C | Quantum Drive | 8.1 | 20.0 | 405.0 | 276 |
| 151 | Drake Corsair | Huracan | B | Quantum Drive | 8.1 | 20.0 | 405.0 | 304 |
| 152 | Origin 400i | Yaluk | D | Quantum Drive | 8.1 | 20.0 | 405.0 | 248 |
| 153 | Origin 400i | Bolon | C | Quantum Drive | 8.1 | 20.0 | 405.0 | 276 |
| 154 | Origin 400i | Huracan | B | Quantum Drive | 8.1 | 20.0 | 405.0 | 304 |
| 155 | Argo RAFT | Nova | C | Quantum Drive | 7.2 | 18.0 | 400.0 | 211 |
| 156 | Argo RAFT | Spicule | A | Quantum Drive | 7.2 | 18.0 | 400.0 | 274 |
| 157 | Argo RAFT | Bolt | B | Quantum Drive | 7.2 | 18.0 | 400.0 | 232 |
| 158 | Drake Cutlass Steel | Nova | C | Quantum Drive | 7.2 | 18.0 | 400.0 | 211 |
| 159 | Drake Cutlass Steel | Spicule | A | Quantum Drive | 7.2 | 18.0 | 400.0 | 274 |
| 160 | Drake Cutlass Steel | Bolt | B | Quantum Drive | 7.2 | 18.0 | 400.0 | 232 |
| 161 | MISC Hull B | Crossfield | C | Quantum Drive | 8.4 | 21.0 | 400.0 | 203 |
| 162 | MISC Hull B | XL-1 | A | Quantum Drive | 8.4 | 21.0 | 400.0 | 264 |
| 163 | MISC Hull B | Yeager | B | Quantum Drive | 8.4 | 21.0 | 400.0 | 224 |
| 164 | MISC Starlancer MAX | Cascade | D | Quantum Drive | 8.6 | 22.0 | 390.9 | 237 |
| 165 | MISC Starlancer MAX | SparkFire ★ | C | Quantum Drive | 8.6 | 22.0 | 390.9 | 301 |
| 166 | MISC Starlancer MAX | Flash | B | Quantum Drive | 8.6 | 22.0 | 390.9 | 290 |
| 167 | MISC Starlancer MAX | Hemera | A | Quantum Drive | 8.6 | 22.0 | 390.9 | 326 |
| 168 | MISC Starlancer MAX | Sojourn | B | Quantum Drive | 8.6 | 22.0 | 390.9 | 262 |
| 169 | MISC Starlancer MAX | SunFire | B | Quantum Drive | 8.6 | 22.0 | 390.9 | 331 |
| 170 | MISC Starlancer MAX | Aither | B | Quantum Drive | 8.6 | 22.0 | 390.9 | 276 |
| 171 | MISC Starlancer MAX | Torrent | C | Quantum Drive | 8.6 | 22.0 | 390.9 | 263 |
| 172 | MISC Starlancer MAX | Khaos | C | Quantum Drive | 8.6 | 22.0 | 390.9 | 251 |
| 173 | MISC Starlancer MAX | Quest | D | Quantum Drive | 8.6 | 22.0 | 390.9 | 214 |
| 174 | MISC Starlancer MAX | Odyssey | C | Quantum Drive | 8.6 | 22.0 | 390.9 | 238 |
| 175 | MISC Starlancer TAC | Cascade | D | Quantum Drive | 8.6 | 22.0 | 390.9 | 237 |
| 176 | MISC Starlancer TAC | SparkFire ★ | C | Quantum Drive | 8.6 | 22.0 | 390.9 | 301 |
| 177 | MISC Starlancer TAC | Flash | B | Quantum Drive | 8.6 | 22.0 | 390.9 | 290 |
| 178 | MISC Starlancer TAC | Hemera | A | Quantum Drive | 8.6 | 22.0 | 390.9 | 326 |
| 179 | MISC Starlancer TAC | Sojourn | B | Quantum Drive | 8.6 | 22.0 | 390.9 | 262 |
| 180 | MISC Starlancer TAC | SunFire | B | Quantum Drive | 8.6 | 22.0 | 390.9 | 331 |
| 181 | MISC Starlancer TAC | Aither | B | Quantum Drive | 8.6 | 22.0 | 390.9 | 276 |
| 182 | MISC Starlancer TAC | Torrent | C | Quantum Drive | 8.6 | 22.0 | 390.9 | 263 |
| 183 | MISC Starlancer TAC | Khaos | C | Quantum Drive | 8.6 | 22.0 | 390.9 | 251 |
| 184 | MISC Starlancer TAC | Quest | D | Quantum Drive | 8.6 | 22.0 | 390.9 | 214 |
| 185 | MISC Starlancer TAC | Odyssey | C | Quantum Drive | 8.6 | 22.0 | 390.9 | 238 |
| 186 | Aegis Retaliator | Nova | C | Quantum Drive | 7 | 18.0 | 388.9 | 211 |
| 187 | Aegis Retaliator | Spicule | A | Quantum Drive | 7 | 18.0 | 388.9 | 274 |
| 188 | Aegis Retaliator | Bolt | B | Quantum Drive | 7 | 18.0 | 388.9 | 232 |
| 189 | Anvil Paladin | Nova | C | Quantum Drive | 7 | 18.0 | 388.9 | 211 |
| 190 | Anvil Paladin | Spicule | A | Quantum Drive | 7 | 18.0 | 388.9 | 274 |
| 191 | Anvil Paladin | Bolt | B | Quantum Drive | 7 | 18.0 | 388.9 | 232 |
| 192 | RSI Constellation Mk IV Phoenix | Nova | C | Quantum Drive | 7 | 18.0 | 388.9 | 211 |
| 193 | RSI Constellation Mk IV Phoenix | Spicule | A | Quantum Drive | 7 | 18.0 | 388.9 | 274 |
| 194 | RSI Constellation Mk IV Phoenix | Bolt | B | Quantum Drive | 7 | 18.0 | 388.9 | 232 |
| 195 | Crusader Mercury Star Runner | Crossfield | C | Quantum Drive | 8.1 | 21.0 | 385.7 | 203 |
| 196 | Crusader Mercury Star Runner | XL-1 | A | Quantum Drive | 8.1 | 21.0 | 385.7 | 264 |
| 197 | Crusader Mercury Star Runner | Yeager | B | Quantum Drive | 8.1 | 21.0 | 385.7 | 224 |
| 198 | Drake Corsair | Crossfield | C | Quantum Drive | 8.1 | 21.0 | 385.7 | 203 |
| 199 | Drake Corsair | XL-1 | A | Quantum Drive | 8.1 | 21.0 | 385.7 | 264 |
| 200 | Drake Corsair | Yeager | B | Quantum Drive | 8.1 | 21.0 | 385.7 | 224 |
| 201 | Origin 400i | Crossfield | C | Quantum Drive | 8.1 | 21.0 | 385.7 | 203 |
| 202 | Origin 400i | XL-1 | A | Quantum Drive | 8.1 | 21.0 | 385.7 | 264 |
| 203 | Origin 400i | Yeager | B | Quantum Drive | 8.1 | 21.0 | 385.7 | 224 |
| 204 | Anvil Asgard | Yaluk | D | Quantum Drive | 7.7 | 20.0 | 385.0 | 248 |
| 205 | Anvil Asgard | Bolon | C | Quantum Drive | 7.7 | 20.0 | 385.0 | 276 |
| 206 | Anvil Asgard | Huracan | B | Quantum Drive | 7.7 | 20.0 | 385.0 | 304 |
| 207 | Anvil Valkyrie | Yaluk | D | Quantum Drive | 7.7 | 20.0 | 385.0 | 248 |
| 208 | Anvil Valkyrie | Bolon | C | Quantum Drive | 7.7 | 20.0 | 385.0 | 276 |
| 209 | Anvil Valkyrie | Huracan | B | Quantum Drive | 7.7 | 20.0 | 385.0 | 304 |
| 210 | RSI Constellation Mk IV Taurus | Yaluk | D | Quantum Drive | 7.7 | 20.0 | 385.0 | 248 |
| 211 | RSI Constellation Mk IV Taurus | Bolon ★ | C | Quantum Drive | 7.7 | 20.0 | 385.0 | 276 |
| 212 | RSI Constellation Mk IV Taurus | Huracan | B | Quantum Drive | 7.7 | 20.0 | 385.0 | 304 |
| 213 | MISC Hull B | Cascade | D | Quantum Drive | 8.4 | 22.0 | 381.8 | 237 |
| 214 | MISC Hull B | SparkFire ★ | C | Quantum Drive | 8.4 | 22.0 | 381.8 | 301 |
| 215 | MISC Hull B | Flash | B | Quantum Drive | 8.4 | 22.0 | 381.8 | 290 |
| 216 | MISC Hull B | Hemera | A | Quantum Drive | 8.4 | 22.0 | 381.8 | 326 |
| 217 | MISC Hull B | Sojourn | B | Quantum Drive | 8.4 | 22.0 | 381.8 | 262 |
| 218 | MISC Hull B | SunFire | B | Quantum Drive | 8.4 | 22.0 | 381.8 | 331 |
| 219 | MISC Hull B | Aither | B | Quantum Drive | 8.4 | 22.0 | 381.8 | 276 |
| 220 | MISC Hull B | Torrent | C | Quantum Drive | 8.4 | 22.0 | 381.8 | 263 |
| 221 | MISC Hull B | Khaos | C | Quantum Drive | 8.4 | 22.0 | 381.8 | 251 |
| 222 | MISC Hull B | Quest | D | Quantum Drive | 8.4 | 22.0 | 381.8 | 214 |
| 223 | MISC Hull B | Odyssey | C | Quantum Drive | 8.4 | 22.0 | 381.8 | 238 |
| 224 | Esperia Prowler Utility | Yaluk | D | Quantum Drive | 7.5 | 20.0 | 375.0 | 248 |
| 225 | Esperia Prowler Utility | Bolon | C | Quantum Drive | 7.5 | 20.0 | 375.0 | 276 |
| 226 | Esperia Prowler Utility | Huracan | B | Quantum Drive | 7.5 | 20.0 | 375.0 | 304 |
| 227 | MISC Freelancer DUR | Nova | C | Quantum Drive | 6.7 | 18.0 | 372.2 | 211 |
| 228 | MISC Freelancer DUR | Spicule | A | Quantum Drive | 6.7 | 18.0 | 372.2 | 274 |
| 229 | MISC Freelancer DUR | Bolt | B | Quantum Drive | 6.7 | 18.0 | 372.2 | 232 |
| 230 | RSI Zeus Mk II ES | Nova | C | Quantum Drive | 6.7 | 18.0 | 372.2 | 211 |
| 231 | RSI Zeus Mk II ES | Spicule | A | Quantum Drive | 6.7 | 18.0 | 372.2 | 274 |
| 232 | RSI Zeus Mk II ES | Bolt | B | Quantum Drive | 6.7 | 18.0 | 372.2 | 232 |
| 233 | Crusader Mercury Star Runner | Cascade | D | Quantum Drive | 8.1 | 22.0 | 368.2 | 237 |
| 234 | Crusader Mercury Star Runner | SparkFire | C | Quantum Drive | 8.1 | 22.0 | 368.2 | 301 |
| 235 | Crusader Mercury Star Runner | Flash | B | Quantum Drive | 8.1 | 22.0 | 368.2 | 290 |
| 236 | Crusader Mercury Star Runner | Hemera | A | Quantum Drive | 8.1 | 22.0 | 368.2 | 326 |
| 237 | Crusader Mercury Star Runner | Sojourn | B | Quantum Drive | 8.1 | 22.0 | 368.2 | 262 |
| 238 | Crusader Mercury Star Runner | SunFire | B | Quantum Drive | 8.1 | 22.0 | 368.2 | 331 |
| 239 | Crusader Mercury Star Runner | Aither | B | Quantum Drive | 8.1 | 22.0 | 368.2 | 276 |
| 240 | Crusader Mercury Star Runner | Torrent | C | Quantum Drive | 8.1 | 22.0 | 368.2 | 263 |
| 241 | Crusader Mercury Star Runner | Khaos | C | Quantum Drive | 8.1 | 22.0 | 368.2 | 251 |
| 242 | Crusader Mercury Star Runner | Quest | D | Quantum Drive | 8.1 | 22.0 | 368.2 | 214 |
| 243 | Crusader Mercury Star Runner | Odyssey | C | Quantum Drive | 8.1 | 22.0 | 368.2 | 238 |
| 244 | Drake Corsair | Cascade | D | Quantum Drive | 8.1 | 22.0 | 368.2 | 237 |
| 245 | Drake Corsair | SparkFire | C | Quantum Drive | 8.1 | 22.0 | 368.2 | 301 |
| 246 | Drake Corsair | Flash | B | Quantum Drive | 8.1 | 22.0 | 368.2 | 290 |
| 247 | Drake Corsair | Hemera | A | Quantum Drive | 8.1 | 22.0 | 368.2 | 326 |
| 248 | Drake Corsair | Sojourn | B | Quantum Drive | 8.1 | 22.0 | 368.2 | 262 |
| 249 | Drake Corsair | SunFire | B | Quantum Drive | 8.1 | 22.0 | 368.2 | 331 |
| 250 | Drake Corsair | Aither | B | Quantum Drive | 8.1 | 22.0 | 368.2 | 276 |
| 251 | Drake Corsair | Torrent ★ | C | Quantum Drive | 8.1 | 22.0 | 368.2 | 263 |
| 252 | Drake Corsair | Khaos | C | Quantum Drive | 8.1 | 22.0 | 368.2 | 251 |
| 253 | Drake Corsair | Quest | D | Quantum Drive | 8.1 | 22.0 | 368.2 | 214 |
| 254 | Drake Corsair | Odyssey | C | Quantum Drive | 8.1 | 22.0 | 368.2 | 238 |
| 255 | Origin 400i | Cascade | D | Quantum Drive | 8.1 | 22.0 | 368.2 | 237 |
| 256 | Origin 400i | SparkFire | C | Quantum Drive | 8.1 | 22.0 | 368.2 | 301 |
| 257 | Origin 400i | Flash | B | Quantum Drive | 8.1 | 22.0 | 368.2 | 290 |
| 258 | Origin 400i | Hemera | A | Quantum Drive | 8.1 | 22.0 | 368.2 | 326 |
| 259 | Origin 400i | Sojourn | B | Quantum Drive | 8.1 | 22.0 | 368.2 | 262 |
| 260 | Origin 400i | SunFire | B | Quantum Drive | 8.1 | 22.0 | 368.2 | 331 |
| 261 | Origin 400i | Aither | B | Quantum Drive | 8.1 | 22.0 | 368.2 | 276 |
| 262 | Origin 400i | Torrent ★ | C | Quantum Drive | 8.1 | 22.0 | 368.2 | 263 |
| 263 | Origin 400i | Khaos | C | Quantum Drive | 8.1 | 22.0 | 368.2 | 251 |
| 264 | Origin 400i | Quest | D | Quantum Drive | 8.1 | 22.0 | 368.2 | 214 |
| 265 | Origin 400i | Odyssey | C | Quantum Drive | 8.1 | 22.0 | 368.2 | 238 |
| 266 | Anvil Asgard | Crossfield | C | Quantum Drive | 7.7 | 21.0 | 366.7 | 203 |
| 267 | Anvil Asgard | XL-1 | A | Quantum Drive | 7.7 | 21.0 | 366.7 | 264 |
| 268 | Anvil Asgard | Yeager | B | Quantum Drive | 7.7 | 21.0 | 366.7 | 224 |
| 269 | Anvil Valkyrie | Crossfield | C | Quantum Drive | 7.7 | 21.0 | 366.7 | 203 |
| 270 | Anvil Valkyrie | XL-1 | A | Quantum Drive | 7.7 | 21.0 | 366.7 | 264 |
| 271 | Anvil Valkyrie | Yeager | B | Quantum Drive | 7.7 | 21.0 | 366.7 | 224 |
| 272 | RSI Constellation Mk IV Taurus | Crossfield | C | Quantum Drive | 7.7 | 21.0 | 366.7 | 203 |
| 273 | RSI Constellation Mk IV Taurus | XL-1 | A | Quantum Drive | 7.7 | 21.0 | 366.7 | 264 |
| 274 | RSI Constellation Mk IV Taurus | Yeager | B | Quantum Drive | 7.7 | 21.0 | 366.7 | 224 |
| 275 | Argo RAFT | Yaluk | D | Quantum Drive | 7.2 | 20.0 | 360.0 | 248 |
| 276 | Argo RAFT | Bolon ★ | C | Quantum Drive | 7.2 | 20.0 | 360.0 | 276 |
| 277 | Argo RAFT | Huracan | B | Quantum Drive | 7.2 | 20.0 | 360.0 | 304 |
| 278 | Drake Cutlass Steel | Yaluk | D | Quantum Drive | 7.2 | 20.0 | 360.0 | 248 |
| 279 | Drake Cutlass Steel | Bolon | C | Quantum Drive | 7.2 | 20.0 | 360.0 | 276 |
| 280 | Drake Cutlass Steel | Huracan | B | Quantum Drive | 7.2 | 20.0 | 360.0 | 304 |
| 281 | Esperia Prowler Utility | Crossfield | C | Quantum Drive | 7.5 | 21.0 | 357.1 | 203 |
| 282 | Esperia Prowler Utility | XL-1 | A | Quantum Drive | 7.5 | 21.0 | 357.1 | 264 |
| 283 | Esperia Prowler Utility | Yeager | B | Quantum Drive | 7.5 | 21.0 | 357.1 | 224 |
| 284 | Argo MOLE | Nova | C | Quantum Drive | 6.4 | 18.0 | 355.6 | 211 |
| 285 | Argo MOLE | Spicule | A | Quantum Drive | 6.4 | 18.0 | 355.6 | 274 |
| 286 | Argo MOLE | Bolt | B | Quantum Drive | 6.4 | 18.0 | 355.6 | 232 |
| 287 | Argo MOTH | Nova | C | Quantum Drive | 6.4 | 18.0 | 355.6 | 211 |
| 288 | Argo MOTH | Spicule | A | Quantum Drive | 6.4 | 18.0 | 355.6 | 274 |
| 289 | Argo MOTH | Bolt | B | Quantum Drive | 6.4 | 18.0 | 355.6 | 232 |
| 290 | Argo SRV | Nova | C | Quantum Drive | 6.4 | 18.0 | 355.6 | 211 |
| 291 | Argo SRV | Spicule | A | Quantum Drive | 6.4 | 18.0 | 355.6 | 274 |
| 292 | Argo SRV | Bolt | B | Quantum Drive | 6.4 | 18.0 | 355.6 | 232 |
| 293 | MISC Freelancer MAX | Nova | C | Quantum Drive | 6.4 | 18.0 | 355.6 | 211 |
| 294 | MISC Freelancer MAX | Spicule | A | Quantum Drive | 6.4 | 18.0 | 355.6 | 274 |
| 295 | MISC Freelancer MAX | Bolt | B | Quantum Drive | 6.4 | 18.0 | 355.6 | 232 |
| 296 | RSI Zeus Mk II CL | Nova | C | Quantum Drive | 6.4 | 18.0 | 355.6 | 211 |
| 297 | RSI Zeus Mk II CL | Spicule | A | Quantum Drive | 6.4 | 18.0 | 355.6 | 274 |
| 298 | RSI Zeus Mk II CL | Bolt | B | Quantum Drive | 6.4 | 18.0 | 355.6 | 232 |
| 299 | Aegis Redeemer | Nova | C | Quantum Drive | 6.3 | 18.0 | 350.0 | 211 |
| 300 | Aegis Redeemer | Spicule | A | Quantum Drive | 6.3 | 18.0 | 350.0 | 274 |
| 301 | Aegis Redeemer | Bolt | B | Quantum Drive | 6.3 | 18.0 | 350.0 | 232 |
| 302 | Aegis Retaliator | Yaluk | D | Quantum Drive | 7 | 20.0 | 350.0 | 248 |
| 303 | Aegis Retaliator | Bolon | C | Quantum Drive | 7 | 20.0 | 350.0 | 276 |
| 304 | Aegis Retaliator | Huracan | B | Quantum Drive | 7 | 20.0 | 350.0 | 304 |
| 305 | Anvil Asgard | Cascade | D | Quantum Drive | 7.7 | 22.0 | 350.0 | 237 |
| 306 | Anvil Asgard | SparkFire | C | Quantum Drive | 7.7 | 22.0 | 350.0 | 301 |
| 307 | Anvil Asgard | Flash | B | Quantum Drive | 7.7 | 22.0 | 350.0 | 290 |
| 308 | Anvil Asgard | Hemera | A | Quantum Drive | 7.7 | 22.0 | 350.0 | 326 |
| 309 | Anvil Asgard | Sojourn | B | Quantum Drive | 7.7 | 22.0 | 350.0 | 262 |
| 310 | Anvil Asgard | SunFire | B | Quantum Drive | 7.7 | 22.0 | 350.0 | 331 |
| 311 | Anvil Asgard | Aither | B | Quantum Drive | 7.7 | 22.0 | 350.0 | 276 |
| 312 | Anvil Asgard | Torrent | C | Quantum Drive | 7.7 | 22.0 | 350.0 | 263 |
| 313 | Anvil Asgard | Khaos | C | Quantum Drive | 7.7 | 22.0 | 350.0 | 251 |
| 314 | Anvil Asgard | Quest | D | Quantum Drive | 7.7 | 22.0 | 350.0 | 214 |
| 315 | Anvil Asgard | Odyssey ★ | C | Quantum Drive | 7.7 | 22.0 | 350.0 | 238 |
| 316 | Anvil Paladin | Yaluk | D | Quantum Drive | 7 | 20.0 | 350.0 | 248 |
| 317 | Anvil Paladin | Bolon | C | Quantum Drive | 7 | 20.0 | 350.0 | 276 |
| 318 | Anvil Paladin | Huracan | B | Quantum Drive | 7 | 20.0 | 350.0 | 304 |
| 319 | Anvil Valkyrie | Cascade | D | Quantum Drive | 7.7 | 22.0 | 350.0 | 237 |
| 320 | Anvil Valkyrie | SparkFire | C | Quantum Drive | 7.7 | 22.0 | 350.0 | 301 |
| 321 | Anvil Valkyrie | Flash | B | Quantum Drive | 7.7 | 22.0 | 350.0 | 290 |
| 322 | Anvil Valkyrie | Hemera | A | Quantum Drive | 7.7 | 22.0 | 350.0 | 326 |
| 323 | Anvil Valkyrie | Sojourn | B | Quantum Drive | 7.7 | 22.0 | 350.0 | 262 |
| 324 | Anvil Valkyrie | SunFire | B | Quantum Drive | 7.7 | 22.0 | 350.0 | 331 |
| 325 | Anvil Valkyrie | Aither | B | Quantum Drive | 7.7 | 22.0 | 350.0 | 276 |
| 326 | Anvil Valkyrie | Torrent | C | Quantum Drive | 7.7 | 22.0 | 350.0 | 263 |
| 327 | Anvil Valkyrie | Khaos | C | Quantum Drive | 7.7 | 22.0 | 350.0 | 251 |
| 328 | Anvil Valkyrie | Quest | D | Quantum Drive | 7.7 | 22.0 | 350.0 | 214 |
| 329 | Anvil Valkyrie | Odyssey ★ | C | Quantum Drive | 7.7 | 22.0 | 350.0 | 238 |
| 330 | RSI Constellation Mk IV Phoenix | Yaluk | D | Quantum Drive | 7 | 20.0 | 350.0 | 248 |
| 331 | RSI Constellation Mk IV Phoenix | Bolon ★ | C | Quantum Drive | 7 | 20.0 | 350.0 | 276 |
| 332 | RSI Constellation Mk IV Phoenix | Huracan | B | Quantum Drive | 7 | 20.0 | 350.0 | 304 |
| 333 | RSI Constellation Mk IV Taurus | Cascade | D | Quantum Drive | 7.7 | 22.0 | 350.0 | 237 |
| 334 | RSI Constellation Mk IV Taurus | SparkFire | C | Quantum Drive | 7.7 | 22.0 | 350.0 | 301 |
| 335 | RSI Constellation Mk IV Taurus | Flash | B | Quantum Drive | 7.7 | 22.0 | 350.0 | 290 |
| 336 | RSI Constellation Mk IV Taurus | Hemera | A | Quantum Drive | 7.7 | 22.0 | 350.0 | 326 |
| 337 | RSI Constellation Mk IV Taurus | Sojourn | B | Quantum Drive | 7.7 | 22.0 | 350.0 | 262 |
| 338 | RSI Constellation Mk IV Taurus | SunFire | B | Quantum Drive | 7.7 | 22.0 | 350.0 | 331 |
| 339 | RSI Constellation Mk IV Taurus | Aither | B | Quantum Drive | 7.7 | 22.0 | 350.0 | 276 |
| 340 | RSI Constellation Mk IV Taurus | Torrent | C | Quantum Drive | 7.7 | 22.0 | 350.0 | 263 |
| 341 | RSI Constellation Mk IV Taurus | Khaos | C | Quantum Drive | 7.7 | 22.0 | 350.0 | 251 |
| 342 | RSI Constellation Mk IV Taurus | Quest | D | Quantum Drive | 7.7 | 22.0 | 350.0 | 214 |
| 343 | RSI Constellation Mk IV Taurus | Odyssey | C | Quantum Drive | 7.7 | 22.0 | 350.0 | 238 |
| 344 | Argo RAFT | Crossfield | C | Quantum Drive | 7.2 | 21.0 | 342.9 | 203 |
| 345 | Argo RAFT | XL-1 | A | Quantum Drive | 7.2 | 21.0 | 342.9 | 264 |
| 346 | Argo RAFT | Yeager | B | Quantum Drive | 7.2 | 21.0 | 342.9 | 224 |
| 347 | Drake Cutlass Steel | Crossfield ★ | C | Quantum Drive | 7.2 | 21.0 | 342.9 | 203 |
| 348 | Drake Cutlass Steel | XL-1 | A | Quantum Drive | 7.2 | 21.0 | 342.9 | 264 |
| 349 | Drake Cutlass Steel | Yeager | B | Quantum Drive | 7.2 | 21.0 | 342.9 | 224 |
| 350 | Esperia Prowler Utility | Cascade | D | Quantum Drive | 7.5 | 22.0 | 340.9 | 237 |
| 351 | Esperia Prowler Utility | SparkFire | C | Quantum Drive | 7.5 | 22.0 | 340.9 | 301 |
| 352 | Esperia Prowler Utility | Flash | B | Quantum Drive | 7.5 | 22.0 | 340.9 | 290 |
| 353 | Esperia Prowler Utility | Hemera | A | Quantum Drive | 7.5 | 22.0 | 340.9 | 326 |
| 354 | Esperia Prowler Utility | Sojourn | B | Quantum Drive | 7.5 | 22.0 | 340.9 | 262 |
| 355 | Esperia Prowler Utility | SunFire | B | Quantum Drive | 7.5 | 22.0 | 340.9 | 331 |
| 356 | Esperia Prowler Utility | Aither | B | Quantum Drive | 7.5 | 22.0 | 340.9 | 276 |
| 357 | Esperia Prowler Utility | Torrent | C | Quantum Drive | 7.5 | 22.0 | 340.9 | 263 |
| 358 | Esperia Prowler Utility | Khaos | C | Quantum Drive | 7.5 | 22.0 | 340.9 | 251 |
| 359 | Esperia Prowler Utility | Quest | D | Quantum Drive | 7.5 | 22.0 | 340.9 | 214 |
| 360 | Esperia Prowler Utility | Odyssey | C | Quantum Drive | 7.5 | 22.0 | 340.9 | 238 |
| 361 | MISC Freelancer DUR | Yaluk | D | Quantum Drive | 6.7 | 20.0 | 335.0 | 248 |
| 362 | MISC Freelancer DUR | Bolon | C | Quantum Drive | 6.7 | 20.0 | 335.0 | 276 |
| 363 | MISC Freelancer DUR | Huracan | B | Quantum Drive | 6.7 | 20.0 | 335.0 | 304 |
| 364 | RSI Zeus Mk II ES | Yaluk | D | Quantum Drive | 6.7 | 20.0 | 335.0 | 248 |
| 365 | RSI Zeus Mk II ES | Bolon | C | Quantum Drive | 6.7 | 20.0 | 335.0 | 276 |
| 366 | RSI Zeus Mk II ES | Huracan | B | Quantum Drive | 6.7 | 20.0 | 335.0 | 304 |
| 367 | Aegis Retaliator | Crossfield ★ | C | Quantum Drive | 7 | 21.0 | 333.3 | 203 |
| 368 | Aegis Retaliator | XL-1 | A | Quantum Drive | 7 | 21.0 | 333.3 | 264 |
| 369 | Aegis Retaliator | Yeager | B | Quantum Drive | 7 | 21.0 | 333.3 | 224 |
| 370 | Anvil Paladin | Crossfield | C | Quantum Drive | 7 | 21.0 | 333.3 | 203 |
| 371 | Anvil Paladin | XL-1 | A | Quantum Drive | 7 | 21.0 | 333.3 | 264 |
| 372 | Anvil Paladin | Yeager | B | Quantum Drive | 7 | 21.0 | 333.3 | 224 |
| 373 | RSI Constellation Mk IV Phoenix | Crossfield | C | Quantum Drive | 7 | 21.0 | 333.3 | 203 |
| 374 | RSI Constellation Mk IV Phoenix | XL-1 | A | Quantum Drive | 7 | 21.0 | 333.3 | 264 |
| 375 | RSI Constellation Mk IV Phoenix | Yeager | B | Quantum Drive | 7 | 21.0 | 333.3 | 224 |
| 376 | Crusader A1 Spirit | Nova | C | Quantum Drive | 5.9 | 18.0 | 327.8 | 211 |
| 377 | Crusader A1 Spirit | Spicule | A | Quantum Drive | 5.9 | 18.0 | 327.8 | 274 |
| 378 | Crusader A1 Spirit | Bolt | B | Quantum Drive | 5.9 | 18.0 | 327.8 | 232 |
| 379 | Crusader Ares Star Fighter Inferno | Nova | C | Quantum Drive | 5.9 | 18.0 | 327.8 | 211 |
| 380 | Crusader Ares Star Fighter Inferno | Spicule | A | Quantum Drive | 5.9 | 18.0 | 327.8 | 274 |
| 381 | Crusader Ares Star Fighter Inferno | Bolt | B | Quantum Drive | 5.9 | 18.0 | 327.8 | 232 |
| 382 | Crusader Ares Star Fighter Ion | Nova | C | Quantum Drive | 5.9 | 18.0 | 327.8 | 211 |
| 383 | Crusader Ares Star Fighter Ion | Spicule | A | Quantum Drive | 5.9 | 18.0 | 327.8 | 274 |
| 384 | Crusader Ares Star Fighter Ion | Bolt | B | Quantum Drive | 5.9 | 18.0 | 327.8 | 232 |
| 385 | Crusader C1 Spirit | Nova | C | Quantum Drive | 5.9 | 18.0 | 327.8 | 211 |
| 386 | Crusader C1 Spirit | Spicule | A | Quantum Drive | 5.9 | 18.0 | 327.8 | 274 |
| 387 | Crusader C1 Spirit | Bolt | B | Quantum Drive | 5.9 | 18.0 | 327.8 | 232 |
| 388 | MISC Freelancer | Nova | C | Quantum Drive | 5.9 | 18.0 | 327.8 | 211 |
| 389 | MISC Freelancer | Spicule | A | Quantum Drive | 5.9 | 18.0 | 327.8 | 274 |
| 390 | MISC Freelancer | Bolt | B | Quantum Drive | 5.9 | 18.0 | 327.8 | 232 |
| 391 | MISC Freelancer MIS | Nova | C | Quantum Drive | 5.9 | 18.0 | 327.8 | 211 |
| 392 | MISC Freelancer MIS | Spicule | A | Quantum Drive | 5.9 | 18.0 | 327.8 | 274 |
| 393 | MISC Freelancer MIS | Bolt | B | Quantum Drive | 5.9 | 18.0 | 327.8 | 232 |
| 394 | Argo RAFT | Cascade | D | Quantum Drive | 7.2 | 22.0 | 327.3 | 237 |
| 395 | Argo RAFT | SparkFire | C | Quantum Drive | 7.2 | 22.0 | 327.3 | 301 |
| 396 | Argo RAFT | Flash | B | Quantum Drive | 7.2 | 22.0 | 327.3 | 290 |
| 397 | Argo RAFT | Hemera | A | Quantum Drive | 7.2 | 22.0 | 327.3 | 326 |
| 398 | Argo RAFT | Sojourn | B | Quantum Drive | 7.2 | 22.0 | 327.3 | 262 |
| 399 | Argo RAFT | SunFire | B | Quantum Drive | 7.2 | 22.0 | 327.3 | 331 |
| 400 | Argo RAFT | Aither | B | Quantum Drive | 7.2 | 22.0 | 327.3 | 276 |
| 401 | Argo RAFT | Torrent | C | Quantum Drive | 7.2 | 22.0 | 327.3 | 263 |
| 402 | Argo RAFT | Khaos | C | Quantum Drive | 7.2 | 22.0 | 327.3 | 251 |
| 403 | Argo RAFT | Quest | D | Quantum Drive | 7.2 | 22.0 | 327.3 | 214 |
| 404 | Argo RAFT | Odyssey | C | Quantum Drive | 7.2 | 22.0 | 327.3 | 238 |
| 405 | Drake Cutlass Steel | Cascade | D | Quantum Drive | 7.2 | 22.0 | 327.3 | 237 |
| 406 | Drake Cutlass Steel | SparkFire | C | Quantum Drive | 7.2 | 22.0 | 327.3 | 301 |
| 407 | Drake Cutlass Steel | Flash | B | Quantum Drive | 7.2 | 22.0 | 327.3 | 290 |
| 408 | Drake Cutlass Steel | Hemera | A | Quantum Drive | 7.2 | 22.0 | 327.3 | 326 |
| 409 | Drake Cutlass Steel | Sojourn | B | Quantum Drive | 7.2 | 22.0 | 327.3 | 262 |
| 410 | Drake Cutlass Steel | SunFire | B | Quantum Drive | 7.2 | 22.0 | 327.3 | 331 |
| 411 | Drake Cutlass Steel | Aither | B | Quantum Drive | 7.2 | 22.0 | 327.3 | 276 |
| 412 | Drake Cutlass Steel | Torrent | C | Quantum Drive | 7.2 | 22.0 | 327.3 | 263 |
| 413 | Drake Cutlass Steel | Khaos | C | Quantum Drive | 7.2 | 22.0 | 327.3 | 251 |
| 414 | Drake Cutlass Steel | Quest | D | Quantum Drive | 7.2 | 22.0 | 327.3 | 214 |
| 415 | Drake Cutlass Steel | Odyssey | C | Quantum Drive | 7.2 | 22.0 | 327.3 | 238 |
| 416 | Argo MOLE | Yaluk | D | Quantum Drive | 6.4 | 20.0 | 320.0 | 248 |
| 417 | Argo MOLE | Bolon | C | Quantum Drive | 6.4 | 20.0 | 320.0 | 276 |
| 418 | Argo MOLE | Huracan ★ | B | Quantum Drive | 6.4 | 20.0 | 320.0 | 304 |
| 419 | Argo MOTH | Yaluk | D | Quantum Drive | 6.4 | 20.0 | 320.0 | 248 |
| 420 | Argo MOTH | Bolon | C | Quantum Drive | 6.4 | 20.0 | 320.0 | 276 |
| 421 | Argo MOTH | Huracan ★ | B | Quantum Drive | 6.4 | 20.0 | 320.0 | 304 |
| 422 | Argo SRV | Yaluk | D | Quantum Drive | 6.4 | 20.0 | 320.0 | 248 |
| 423 | Argo SRV | Bolon | C | Quantum Drive | 6.4 | 20.0 | 320.0 | 276 |
| 424 | Argo SRV | Huracan ★ | B | Quantum Drive | 6.4 | 20.0 | 320.0 | 304 |
| 425 | MISC Freelancer MAX | Yaluk | D | Quantum Drive | 6.4 | 20.0 | 320.0 | 248 |
| 426 | MISC Freelancer MAX | Bolon | C | Quantum Drive | 6.4 | 20.0 | 320.0 | 276 |
| 427 | MISC Freelancer MAX | Huracan | B | Quantum Drive | 6.4 | 20.0 | 320.0 | 304 |
| 428 | RSI Zeus Mk II CL | Yaluk | D | Quantum Drive | 6.4 | 20.0 | 320.0 | 248 |
| 429 | RSI Zeus Mk II CL | Bolon | C | Quantum Drive | 6.4 | 20.0 | 320.0 | 276 |
| 430 | RSI Zeus Mk II CL | Huracan | B | Quantum Drive | 6.4 | 20.0 | 320.0 | 304 |
| 431 | MISC Freelancer DUR | Crossfield | C | Quantum Drive | 6.7 | 21.0 | 319.0 | 203 |
| 432 | MISC Freelancer DUR | XL-1 | A | Quantum Drive | 6.7 | 21.0 | 319.0 | 264 |
| 433 | MISC Freelancer DUR | Yeager | B | Quantum Drive | 6.7 | 21.0 | 319.0 | 224 |
| 434 | RSI Zeus Mk II ES | Crossfield | C | Quantum Drive | 6.7 | 21.0 | 319.0 | 203 |
| 435 | RSI Zeus Mk II ES | XL-1 | A | Quantum Drive | 6.7 | 21.0 | 319.0 | 264 |
| 436 | RSI Zeus Mk II ES | Yeager | B | Quantum Drive | 6.7 | 21.0 | 319.0 | 224 |
| 437 | Aegis Retaliator | Cascade | D | Quantum Drive | 7 | 22.0 | 318.2 | 237 |
| 438 | Aegis Retaliator | SparkFire | C | Quantum Drive | 7 | 22.0 | 318.2 | 301 |
| 439 | Aegis Retaliator | Flash | B | Quantum Drive | 7 | 22.0 | 318.2 | 290 |
| 440 | Aegis Retaliator | Hemera | A | Quantum Drive | 7 | 22.0 | 318.2 | 326 |
| 441 | Aegis Retaliator | Sojourn | B | Quantum Drive | 7 | 22.0 | 318.2 | 262 |
| 442 | Aegis Retaliator | SunFire | B | Quantum Drive | 7 | 22.0 | 318.2 | 331 |
| 443 | Aegis Retaliator | Aither | B | Quantum Drive | 7 | 22.0 | 318.2 | 276 |
| 444 | Aegis Retaliator | Torrent | C | Quantum Drive | 7 | 22.0 | 318.2 | 263 |
| 445 | Aegis Retaliator | Khaos | C | Quantum Drive | 7 | 22.0 | 318.2 | 251 |
| 446 | Aegis Retaliator | Quest | D | Quantum Drive | 7 | 22.0 | 318.2 | 214 |
| 447 | Aegis Retaliator | Odyssey | C | Quantum Drive | 7 | 22.0 | 318.2 | 238 |
| 448 | Anvil Paladin | Cascade | D | Quantum Drive | 7 | 22.0 | 318.2 | 237 |
| 449 | Anvil Paladin | SparkFire ★ | C | Quantum Drive | 7 | 22.0 | 318.2 | 301 |
| 450 | Anvil Paladin | Flash | B | Quantum Drive | 7 | 22.0 | 318.2 | 290 |
| 451 | Anvil Paladin | Hemera | A | Quantum Drive | 7 | 22.0 | 318.2 | 326 |
| 452 | Anvil Paladin | Sojourn | B | Quantum Drive | 7 | 22.0 | 318.2 | 262 |
| 453 | Anvil Paladin | SunFire | B | Quantum Drive | 7 | 22.0 | 318.2 | 331 |
| 454 | Anvil Paladin | Aither | B | Quantum Drive | 7 | 22.0 | 318.2 | 276 |
| 455 | Anvil Paladin | Torrent | C | Quantum Drive | 7 | 22.0 | 318.2 | 263 |
| 456 | Anvil Paladin | Khaos | C | Quantum Drive | 7 | 22.0 | 318.2 | 251 |
| 457 | Anvil Paladin | Quest | D | Quantum Drive | 7 | 22.0 | 318.2 | 214 |
| 458 | Anvil Paladin | Odyssey | C | Quantum Drive | 7 | 22.0 | 318.2 | 238 |
| 459 | RSI Constellation Mk IV Phoenix | Cascade | D | Quantum Drive | 7 | 22.0 | 318.2 | 237 |
| 460 | RSI Constellation Mk IV Phoenix | SparkFire | C | Quantum Drive | 7 | 22.0 | 318.2 | 301 |
| 461 | RSI Constellation Mk IV Phoenix | Flash | B | Quantum Drive | 7 | 22.0 | 318.2 | 290 |
| 462 | RSI Constellation Mk IV Phoenix | Hemera | A | Quantum Drive | 7 | 22.0 | 318.2 | 326 |
| 463 | RSI Constellation Mk IV Phoenix | Sojourn | B | Quantum Drive | 7 | 22.0 | 318.2 | 262 |
| 464 | RSI Constellation Mk IV Phoenix | SunFire | B | Quantum Drive | 7 | 22.0 | 318.2 | 331 |
| 465 | RSI Constellation Mk IV Phoenix | Aither | B | Quantum Drive | 7 | 22.0 | 318.2 | 276 |
| 466 | RSI Constellation Mk IV Phoenix | Torrent | C | Quantum Drive | 7 | 22.0 | 318.2 | 263 |
| 467 | RSI Constellation Mk IV Phoenix | Khaos | C | Quantum Drive | 7 | 22.0 | 318.2 | 251 |
| 468 | RSI Constellation Mk IV Phoenix | Quest | D | Quantum Drive | 7 | 22.0 | 318.2 | 214 |
| 469 | RSI Constellation Mk IV Phoenix | Odyssey | C | Quantum Drive | 7 | 22.0 | 318.2 | 238 |
| 470 | Aegis Redeemer | Yaluk | D | Quantum Drive | 6.3 | 20.0 | 315.0 | 248 |
| 471 | Aegis Redeemer | Bolon | C | Quantum Drive | 6.3 | 20.0 | 315.0 | 276 |
| 472 | Aegis Redeemer | Huracan | B | Quantum Drive | 6.3 | 20.0 | 315.0 | 304 |
| 473 | Aegis Vanguard Harbinger | Nova | C | Quantum Drive | 5.5 | 18.0 | 305.6 | 211 |
| 474 | Aegis Vanguard Harbinger | Spicule | A | Quantum Drive | 5.5 | 18.0 | 305.6 | 274 |
| 475 | Aegis Vanguard Harbinger | Bolt | B | Quantum Drive | 5.5 | 18.0 | 305.6 | 232 |
| 476 | Aegis Vanguard Sentinel | Nova ★ | C | Quantum Drive | 5.5 | 18.0 | 305.6 | 211 |
| 477 | Aegis Vanguard Sentinel | Spicule | A | Quantum Drive | 5.5 | 18.0 | 305.6 | 274 |
| 478 | Aegis Vanguard Sentinel | Bolt | B | Quantum Drive | 5.5 | 18.0 | 305.6 | 232 |
| 479 | Aegis Vanguard Warden | Nova | C | Quantum Drive | 5.5 | 18.0 | 305.6 | 211 |
| 480 | Aegis Vanguard Warden | Spicule | A | Quantum Drive | 5.5 | 18.0 | 305.6 | 274 |
| 481 | Aegis Vanguard Warden | Bolt | B | Quantum Drive | 5.5 | 18.0 | 305.6 | 232 |
| 482 | Argo MOLE | Crossfield | C | Quantum Drive | 6.4 | 21.0 | 304.8 | 203 |
| 483 | Argo MOLE | XL-1 | A | Quantum Drive | 6.4 | 21.0 | 304.8 | 264 |
| 484 | Argo MOLE | Yeager | B | Quantum Drive | 6.4 | 21.0 | 304.8 | 224 |
| 485 | Argo MOTH | Crossfield | C | Quantum Drive | 6.4 | 21.0 | 304.8 | 203 |
| 486 | Argo MOTH | XL-1 | A | Quantum Drive | 6.4 | 21.0 | 304.8 | 264 |
| 487 | Argo MOTH | Yeager | B | Quantum Drive | 6.4 | 21.0 | 304.8 | 224 |
| 488 | Argo SRV | Crossfield | C | Quantum Drive | 6.4 | 21.0 | 304.8 | 203 |
| 489 | Argo SRV | XL-1 | A | Quantum Drive | 6.4 | 21.0 | 304.8 | 264 |
| 490 | Argo SRV | Yeager | B | Quantum Drive | 6.4 | 21.0 | 304.8 | 224 |
| 491 | MISC Freelancer MAX | Crossfield | C | Quantum Drive | 6.4 | 21.0 | 304.8 | 203 |
| 492 | MISC Freelancer MAX | XL-1 | A | Quantum Drive | 6.4 | 21.0 | 304.8 | 264 |
| 493 | MISC Freelancer MAX | Yeager | B | Quantum Drive | 6.4 | 21.0 | 304.8 | 224 |
| 494 | RSI Zeus Mk II CL | Crossfield | C | Quantum Drive | 6.4 | 21.0 | 304.8 | 203 |
| 495 | RSI Zeus Mk II CL | XL-1 | A | Quantum Drive | 6.4 | 21.0 | 304.8 | 264 |
| 496 | RSI Zeus Mk II CL | Yeager | B | Quantum Drive | 6.4 | 21.0 | 304.8 | 224 |
| 497 | MISC Freelancer DUR | Cascade | D | Quantum Drive | 6.7 | 22.0 | 304.5 | 237 |
| 498 | MISC Freelancer DUR | SparkFire | C | Quantum Drive | 6.7 | 22.0 | 304.5 | 301 |
| 499 | MISC Freelancer DUR | Flash | B | Quantum Drive | 6.7 | 22.0 | 304.5 | 290 |
| 500 | MISC Freelancer DUR | Hemera | A | Quantum Drive | 6.7 | 22.0 | 304.5 | 326 |
| 501 | MISC Freelancer DUR | Sojourn | B | Quantum Drive | 6.7 | 22.0 | 304.5 | 262 |
| 502 | MISC Freelancer DUR | SunFire | B | Quantum Drive | 6.7 | 22.0 | 304.5 | 331 |
| 503 | MISC Freelancer DUR | Aither | B | Quantum Drive | 6.7 | 22.0 | 304.5 | 276 |
| 504 | MISC Freelancer DUR | Torrent | C | Quantum Drive | 6.7 | 22.0 | 304.5 | 263 |
| 505 | MISC Freelancer DUR | Khaos | C | Quantum Drive | 6.7 | 22.0 | 304.5 | 251 |
| 506 | MISC Freelancer DUR | Quest | D | Quantum Drive | 6.7 | 22.0 | 304.5 | 214 |
| 507 | MISC Freelancer DUR | Odyssey ★ | C | Quantum Drive | 6.7 | 22.0 | 304.5 | 238 |
| 508 | RSI Zeus Mk II ES | Cascade | D | Quantum Drive | 6.7 | 22.0 | 304.5 | 237 |
| 509 | RSI Zeus Mk II ES | SparkFire | C | Quantum Drive | 6.7 | 22.0 | 304.5 | 301 |
| 510 | RSI Zeus Mk II ES | Flash | B | Quantum Drive | 6.7 | 22.0 | 304.5 | 290 |
| 511 | RSI Zeus Mk II ES | Hemera | A | Quantum Drive | 6.7 | 22.0 | 304.5 | 326 |
| 512 | RSI Zeus Mk II ES | Sojourn | B | Quantum Drive | 6.7 | 22.0 | 304.5 | 262 |
| 513 | RSI Zeus Mk II ES | SunFire | B | Quantum Drive | 6.7 | 22.0 | 304.5 | 331 |
| 514 | RSI Zeus Mk II ES | Aither | B | Quantum Drive | 6.7 | 22.0 | 304.5 | 276 |
| 515 | RSI Zeus Mk II ES | Torrent | C | Quantum Drive | 6.7 | 22.0 | 304.5 | 263 |
| 516 | RSI Zeus Mk II ES | Khaos ★ | C | Quantum Drive | 6.7 | 22.0 | 304.5 | 251 |
| 517 | RSI Zeus Mk II ES | Quest | D | Quantum Drive | 6.7 | 22.0 | 304.5 | 214 |
| 518 | RSI Zeus Mk II ES | Odyssey | C | Quantum Drive | 6.7 | 22.0 | 304.5 | 238 |
| 519 | Aegis Redeemer | Crossfield ★ | C | Quantum Drive | 6.3 | 21.0 | 300.0 | 203 |
| 520 | Aegis Redeemer | XL-1 | A | Quantum Drive | 6.3 | 21.0 | 300.0 | 264 |
| 521 | Aegis Redeemer | Yeager | B | Quantum Drive | 6.3 | 21.0 | 300.0 | 224 |
| 522 | Crusader A1 Spirit | Yaluk | D | Quantum Drive | 5.9 | 20.0 | 295.0 | 248 |
| 523 | Crusader A1 Spirit | Bolon | C | Quantum Drive | 5.9 | 20.0 | 295.0 | 276 |
| 524 | Crusader A1 Spirit | Huracan | B | Quantum Drive | 5.9 | 20.0 | 295.0 | 304 |
| 525 | Crusader Ares Star Fighter Inferno | Yaluk | D | Quantum Drive | 5.9 | 20.0 | 295.0 | 248 |
| 526 | Crusader Ares Star Fighter Inferno | Bolon | C | Quantum Drive | 5.9 | 20.0 | 295.0 | 276 |
| 527 | Crusader Ares Star Fighter Inferno | Huracan | B | Quantum Drive | 5.9 | 20.0 | 295.0 | 304 |
| 528 | Crusader Ares Star Fighter Ion | Yaluk | D | Quantum Drive | 5.9 | 20.0 | 295.0 | 248 |
| 529 | Crusader Ares Star Fighter Ion | Bolon | C | Quantum Drive | 5.9 | 20.0 | 295.0 | 276 |
| 530 | Crusader Ares Star Fighter Ion | Huracan | B | Quantum Drive | 5.9 | 20.0 | 295.0 | 304 |
| 531 | Crusader C1 Spirit | Yaluk | D | Quantum Drive | 5.9 | 20.0 | 295.0 | 248 |
| 532 | Crusader C1 Spirit | Bolon | C | Quantum Drive | 5.9 | 20.0 | 295.0 | 276 |
| 533 | Crusader C1 Spirit | Huracan | B | Quantum Drive | 5.9 | 20.0 | 295.0 | 304 |
| 534 | MISC Freelancer | Yaluk | D | Quantum Drive | 5.9 | 20.0 | 295.0 | 248 |
| 535 | MISC Freelancer | Bolon | C | Quantum Drive | 5.9 | 20.0 | 295.0 | 276 |
| 536 | MISC Freelancer | Huracan | B | Quantum Drive | 5.9 | 20.0 | 295.0 | 304 |
| 537 | MISC Freelancer MIS | Yaluk | D | Quantum Drive | 5.9 | 20.0 | 295.0 | 248 |
| 538 | MISC Freelancer MIS | Bolon | C | Quantum Drive | 5.9 | 20.0 | 295.0 | 276 |
| 539 | MISC Freelancer MIS | Huracan | B | Quantum Drive | 5.9 | 20.0 | 295.0 | 304 |
| 540 | Argo MOLE | Cascade | D | Quantum Drive | 6.4 | 22.0 | 290.9 | 237 |
| 541 | Argo MOLE | SparkFire | C | Quantum Drive | 6.4 | 22.0 | 290.9 | 301 |
| 542 | Argo MOLE | Flash | B | Quantum Drive | 6.4 | 22.0 | 290.9 | 290 |
| 543 | Argo MOLE | Hemera | A | Quantum Drive | 6.4 | 22.0 | 290.9 | 326 |
| 544 | Argo MOLE | Sojourn | B | Quantum Drive | 6.4 | 22.0 | 290.9 | 262 |
| 545 | Argo MOLE | SunFire | B | Quantum Drive | 6.4 | 22.0 | 290.9 | 331 |
| 546 | Argo MOLE | Aither | B | Quantum Drive | 6.4 | 22.0 | 290.9 | 276 |
| 547 | Argo MOLE | Torrent | C | Quantum Drive | 6.4 | 22.0 | 290.9 | 263 |
| 548 | Argo MOLE | Khaos | C | Quantum Drive | 6.4 | 22.0 | 290.9 | 251 |
| 549 | Argo MOLE | Quest | D | Quantum Drive | 6.4 | 22.0 | 290.9 | 214 |
| 550 | Argo MOLE | Odyssey | C | Quantum Drive | 6.4 | 22.0 | 290.9 | 238 |
| 551 | Argo MOTH | Cascade | D | Quantum Drive | 6.4 | 22.0 | 290.9 | 237 |
| 552 | Argo MOTH | SparkFire | C | Quantum Drive | 6.4 | 22.0 | 290.9 | 301 |
| 553 | Argo MOTH | Flash | B | Quantum Drive | 6.4 | 22.0 | 290.9 | 290 |
| 554 | Argo MOTH | Hemera | A | Quantum Drive | 6.4 | 22.0 | 290.9 | 326 |
| 555 | Argo MOTH | Sojourn | B | Quantum Drive | 6.4 | 22.0 | 290.9 | 262 |
| 556 | Argo MOTH | SunFire | B | Quantum Drive | 6.4 | 22.0 | 290.9 | 331 |
| 557 | Argo MOTH | Aither | B | Quantum Drive | 6.4 | 22.0 | 290.9 | 276 |
| 558 | Argo MOTH | Torrent | C | Quantum Drive | 6.4 | 22.0 | 290.9 | 263 |
| 559 | Argo MOTH | Khaos | C | Quantum Drive | 6.4 | 22.0 | 290.9 | 251 |
| 560 | Argo MOTH | Quest | D | Quantum Drive | 6.4 | 22.0 | 290.9 | 214 |
| 561 | Argo MOTH | Odyssey | C | Quantum Drive | 6.4 | 22.0 | 290.9 | 238 |
| 562 | Argo SRV | Cascade | D | Quantum Drive | 6.4 | 22.0 | 290.9 | 237 |
| 563 | Argo SRV | SparkFire | C | Quantum Drive | 6.4 | 22.0 | 290.9 | 301 |
| 564 | Argo SRV | Flash | B | Quantum Drive | 6.4 | 22.0 | 290.9 | 290 |
| 565 | Argo SRV | Hemera | A | Quantum Drive | 6.4 | 22.0 | 290.9 | 326 |
| 566 | Argo SRV | Sojourn | B | Quantum Drive | 6.4 | 22.0 | 290.9 | 262 |
| 567 | Argo SRV | SunFire | B | Quantum Drive | 6.4 | 22.0 | 290.9 | 331 |
| 568 | Argo SRV | Aither | B | Quantum Drive | 6.4 | 22.0 | 290.9 | 276 |
| 569 | Argo SRV | Torrent | C | Quantum Drive | 6.4 | 22.0 | 290.9 | 263 |
| 570 | Argo SRV | Khaos | C | Quantum Drive | 6.4 | 22.0 | 290.9 | 251 |
| 571 | Argo SRV | Quest | D | Quantum Drive | 6.4 | 22.0 | 290.9 | 214 |
| 572 | Argo SRV | Odyssey | C | Quantum Drive | 6.4 | 22.0 | 290.9 | 238 |
| 573 | MISC Freelancer MAX | Cascade | D | Quantum Drive | 6.4 | 22.0 | 290.9 | 237 |
| 574 | MISC Freelancer MAX | SparkFire | C | Quantum Drive | 6.4 | 22.0 | 290.9 | 301 |
| 575 | MISC Freelancer MAX | Flash | B | Quantum Drive | 6.4 | 22.0 | 290.9 | 290 |
| 576 | MISC Freelancer MAX | Hemera | A | Quantum Drive | 6.4 | 22.0 | 290.9 | 326 |
| 577 | MISC Freelancer MAX | Sojourn | B | Quantum Drive | 6.4 | 22.0 | 290.9 | 262 |
| 578 | MISC Freelancer MAX | SunFire | B | Quantum Drive | 6.4 | 22.0 | 290.9 | 331 |
| 579 | MISC Freelancer MAX | Aither | B | Quantum Drive | 6.4 | 22.0 | 290.9 | 276 |
| 580 | MISC Freelancer MAX | Torrent | C | Quantum Drive | 6.4 | 22.0 | 290.9 | 263 |
| 581 | MISC Freelancer MAX | Khaos | C | Quantum Drive | 6.4 | 22.0 | 290.9 | 251 |
| 582 | MISC Freelancer MAX | Quest | D | Quantum Drive | 6.4 | 22.0 | 290.9 | 214 |
| 583 | MISC Freelancer MAX | Odyssey ★ | C | Quantum Drive | 6.4 | 22.0 | 290.9 | 238 |
| 584 | RSI Zeus Mk II CL | Cascade | D | Quantum Drive | 6.4 | 22.0 | 290.9 | 237 |
| 585 | RSI Zeus Mk II CL | SparkFire | C | Quantum Drive | 6.4 | 22.0 | 290.9 | 301 |
| 586 | RSI Zeus Mk II CL | Flash | B | Quantum Drive | 6.4 | 22.0 | 290.9 | 290 |
| 587 | RSI Zeus Mk II CL | Hemera | A | Quantum Drive | 6.4 | 22.0 | 290.9 | 326 |
| 588 | RSI Zeus Mk II CL | Sojourn | B | Quantum Drive | 6.4 | 22.0 | 290.9 | 262 |
| 589 | RSI Zeus Mk II CL | SunFire | B | Quantum Drive | 6.4 | 22.0 | 290.9 | 331 |
| 590 | RSI Zeus Mk II CL | Aither | B | Quantum Drive | 6.4 | 22.0 | 290.9 | 276 |
| 591 | RSI Zeus Mk II CL | Torrent | C | Quantum Drive | 6.4 | 22.0 | 290.9 | 263 |
| 592 | RSI Zeus Mk II CL | Khaos ★ | C | Quantum Drive | 6.4 | 22.0 | 290.9 | 251 |
| 593 | RSI Zeus Mk II CL | Quest | D | Quantum Drive | 6.4 | 22.0 | 290.9 | 214 |
| 594 | RSI Zeus Mk II CL | Odyssey | C | Quantum Drive | 6.4 | 22.0 | 290.9 | 238 |
| 595 | Aegis Redeemer | Cascade | D | Quantum Drive | 6.3 | 22.0 | 286.4 | 237 |
| 596 | Aegis Redeemer | SparkFire | C | Quantum Drive | 6.3 | 22.0 | 286.4 | 301 |
| 597 | Aegis Redeemer | Flash | B | Quantum Drive | 6.3 | 22.0 | 286.4 | 290 |
| 598 | Aegis Redeemer | Hemera | A | Quantum Drive | 6.3 | 22.0 | 286.4 | 326 |
| 599 | Aegis Redeemer | Sojourn | B | Quantum Drive | 6.3 | 22.0 | 286.4 | 262 |
| 600 | Aegis Redeemer | SunFire | B | Quantum Drive | 6.3 | 22.0 | 286.4 | 331 |
| 601 | Aegis Redeemer | Aither | B | Quantum Drive | 6.3 | 22.0 | 286.4 | 276 |
| 602 | Aegis Redeemer | Torrent | C | Quantum Drive | 6.3 | 22.0 | 286.4 | 263 |
| 603 | Aegis Redeemer | Khaos | C | Quantum Drive | 6.3 | 22.0 | 286.4 | 251 |
| 604 | Aegis Redeemer | Quest | D | Quantum Drive | 6.3 | 22.0 | 286.4 | 214 |
| 605 | Aegis Redeemer | Odyssey | C | Quantum Drive | 6.3 | 22.0 | 286.4 | 238 |
| 606 | Aegis Vanguard Hoplite | Nova | C | Quantum Drive | 5.1 | 18.0 | 283.3 | 211 |
| 607 | Aegis Vanguard Hoplite | Spicule | A | Quantum Drive | 5.1 | 18.0 | 283.3 | 274 |
| 608 | Aegis Vanguard Hoplite | Bolt | B | Quantum Drive | 5.1 | 18.0 | 283.3 | 232 |
| 609 | Crusader A1 Spirit | Crossfield | C | Quantum Drive | 5.9 | 21.0 | 281.0 | 203 |
| 610 | Crusader A1 Spirit | XL-1 | A | Quantum Drive | 5.9 | 21.0 | 281.0 | 264 |
| 611 | Crusader A1 Spirit | Yeager ★ | B | Quantum Drive | 5.9 | 21.0 | 281.0 | 224 |
| 612 | Crusader Ares Star Fighter Inferno | Crossfield ★ | C | Quantum Drive | 5.9 | 21.0 | 281.0 | 203 |
| 613 | Crusader Ares Star Fighter Inferno | XL-1 | A | Quantum Drive | 5.9 | 21.0 | 281.0 | 264 |
| 614 | Crusader Ares Star Fighter Inferno | Yeager | B | Quantum Drive | 5.9 | 21.0 | 281.0 | 224 |
| 615 | Crusader Ares Star Fighter Ion | Crossfield ★ | C | Quantum Drive | 5.9 | 21.0 | 281.0 | 203 |
| 616 | Crusader Ares Star Fighter Ion | XL-1 | A | Quantum Drive | 5.9 | 21.0 | 281.0 | 264 |
| 617 | Crusader Ares Star Fighter Ion | Yeager | B | Quantum Drive | 5.9 | 21.0 | 281.0 | 224 |
| 618 | Crusader C1 Spirit | Crossfield | C | Quantum Drive | 5.9 | 21.0 | 281.0 | 203 |
| 619 | Crusader C1 Spirit | XL-1 | A | Quantum Drive | 5.9 | 21.0 | 281.0 | 264 |
| 620 | Crusader C1 Spirit | Yeager ★ | B | Quantum Drive | 5.9 | 21.0 | 281.0 | 224 |
| 621 | MISC Freelancer | Crossfield | C | Quantum Drive | 5.9 | 21.0 | 281.0 | 203 |
| 622 | MISC Freelancer | XL-1 | A | Quantum Drive | 5.9 | 21.0 | 281.0 | 264 |
| 623 | MISC Freelancer | Yeager | B | Quantum Drive | 5.9 | 21.0 | 281.0 | 224 |
| 624 | MISC Freelancer MIS | Crossfield ★ | C | Quantum Drive | 5.9 | 21.0 | 281.0 | 203 |
| 625 | MISC Freelancer MIS | XL-1 | A | Quantum Drive | 5.9 | 21.0 | 281.0 | 264 |
| 626 | MISC Freelancer MIS | Yeager | B | Quantum Drive | 5.9 | 21.0 | 281.0 | 224 |
| 627 | Aegis Vanguard Harbinger | Yaluk | D | Quantum Drive | 5.5 | 20.0 | 275.0 | 248 |
| 628 | Aegis Vanguard Harbinger | Bolon | C | Quantum Drive | 5.5 | 20.0 | 275.0 | 276 |
| 629 | Aegis Vanguard Harbinger | Huracan | B | Quantum Drive | 5.5 | 20.0 | 275.0 | 304 |
| 630 | Aegis Vanguard Sentinel | Yaluk | D | Quantum Drive | 5.5 | 20.0 | 275.0 | 248 |
| 631 | Aegis Vanguard Sentinel | Bolon | C | Quantum Drive | 5.5 | 20.0 | 275.0 | 276 |
| 632 | Aegis Vanguard Sentinel | Huracan | B | Quantum Drive | 5.5 | 20.0 | 275.0 | 304 |
| 633 | Aegis Vanguard Warden | Yaluk | D | Quantum Drive | 5.5 | 20.0 | 275.0 | 248 |
| 634 | Aegis Vanguard Warden | Bolon | C | Quantum Drive | 5.5 | 20.0 | 275.0 | 276 |
| 635 | Aegis Vanguard Warden | Huracan | B | Quantum Drive | 5.5 | 20.0 | 275.0 | 304 |
| 636 | Crusader A1 Spirit | Cascade | D | Quantum Drive | 5.9 | 22.0 | 268.2 | 237 |
| 637 | Crusader A1 Spirit | SparkFire | C | Quantum Drive | 5.9 | 22.0 | 268.2 | 301 |
| 638 | Crusader A1 Spirit | Flash | B | Quantum Drive | 5.9 | 22.0 | 268.2 | 290 |
| 639 | Crusader A1 Spirit | Hemera | A | Quantum Drive | 5.9 | 22.0 | 268.2 | 326 |
| 640 | Crusader A1 Spirit | Sojourn | B | Quantum Drive | 5.9 | 22.0 | 268.2 | 262 |
| 641 | Crusader A1 Spirit | SunFire | B | Quantum Drive | 5.9 | 22.0 | 268.2 | 331 |
| 642 | Crusader A1 Spirit | Aither | B | Quantum Drive | 5.9 | 22.0 | 268.2 | 276 |
| 643 | Crusader A1 Spirit | Torrent | C | Quantum Drive | 5.9 | 22.0 | 268.2 | 263 |
| 644 | Crusader A1 Spirit | Khaos | C | Quantum Drive | 5.9 | 22.0 | 268.2 | 251 |
| 645 | Crusader A1 Spirit | Quest | D | Quantum Drive | 5.9 | 22.0 | 268.2 | 214 |
| 646 | Crusader A1 Spirit | Odyssey | C | Quantum Drive | 5.9 | 22.0 | 268.2 | 238 |
| 647 | Crusader Ares Star Fighter Inferno | Cascade | D | Quantum Drive | 5.9 | 22.0 | 268.2 | 237 |
| 648 | Crusader Ares Star Fighter Inferno | SparkFire | C | Quantum Drive | 5.9 | 22.0 | 268.2 | 301 |
| 649 | Crusader Ares Star Fighter Inferno | Flash | B | Quantum Drive | 5.9 | 22.0 | 268.2 | 290 |
| 650 | Crusader Ares Star Fighter Inferno | Hemera | A | Quantum Drive | 5.9 | 22.0 | 268.2 | 326 |
| 651 | Crusader Ares Star Fighter Inferno | Sojourn | B | Quantum Drive | 5.9 | 22.0 | 268.2 | 262 |
| 652 | Crusader Ares Star Fighter Inferno | SunFire | B | Quantum Drive | 5.9 | 22.0 | 268.2 | 331 |
| 653 | Crusader Ares Star Fighter Inferno | Aither | B | Quantum Drive | 5.9 | 22.0 | 268.2 | 276 |
| 654 | Crusader Ares Star Fighter Inferno | Torrent | C | Quantum Drive | 5.9 | 22.0 | 268.2 | 263 |
| 655 | Crusader Ares Star Fighter Inferno | Khaos | C | Quantum Drive | 5.9 | 22.0 | 268.2 | 251 |
| 656 | Crusader Ares Star Fighter Inferno | Quest | D | Quantum Drive | 5.9 | 22.0 | 268.2 | 214 |
| 657 | Crusader Ares Star Fighter Inferno | Odyssey | C | Quantum Drive | 5.9 | 22.0 | 268.2 | 238 |
| 658 | Crusader Ares Star Fighter Ion | Cascade | D | Quantum Drive | 5.9 | 22.0 | 268.2 | 237 |
| 659 | Crusader Ares Star Fighter Ion | SparkFire | C | Quantum Drive | 5.9 | 22.0 | 268.2 | 301 |
| 660 | Crusader Ares Star Fighter Ion | Flash | B | Quantum Drive | 5.9 | 22.0 | 268.2 | 290 |
| 661 | Crusader Ares Star Fighter Ion | Hemera | A | Quantum Drive | 5.9 | 22.0 | 268.2 | 326 |
| 662 | Crusader Ares Star Fighter Ion | Sojourn | B | Quantum Drive | 5.9 | 22.0 | 268.2 | 262 |
| 663 | Crusader Ares Star Fighter Ion | SunFire | B | Quantum Drive | 5.9 | 22.0 | 268.2 | 331 |
| 664 | Crusader Ares Star Fighter Ion | Aither | B | Quantum Drive | 5.9 | 22.0 | 268.2 | 276 |
| 665 | Crusader Ares Star Fighter Ion | Torrent | C | Quantum Drive | 5.9 | 22.0 | 268.2 | 263 |
| 666 | Crusader Ares Star Fighter Ion | Khaos | C | Quantum Drive | 5.9 | 22.0 | 268.2 | 251 |
| 667 | Crusader Ares Star Fighter Ion | Quest | D | Quantum Drive | 5.9 | 22.0 | 268.2 | 214 |
| 668 | Crusader Ares Star Fighter Ion | Odyssey | C | Quantum Drive | 5.9 | 22.0 | 268.2 | 238 |
| 669 | Crusader C1 Spirit | Cascade | D | Quantum Drive | 5.9 | 22.0 | 268.2 | 237 |
| 670 | Crusader C1 Spirit | SparkFire | C | Quantum Drive | 5.9 | 22.0 | 268.2 | 301 |
| 671 | Crusader C1 Spirit | Flash | B | Quantum Drive | 5.9 | 22.0 | 268.2 | 290 |
| 672 | Crusader C1 Spirit | Hemera | A | Quantum Drive | 5.9 | 22.0 | 268.2 | 326 |
| 673 | Crusader C1 Spirit | Sojourn | B | Quantum Drive | 5.9 | 22.0 | 268.2 | 262 |
| 674 | Crusader C1 Spirit | SunFire | B | Quantum Drive | 5.9 | 22.0 | 268.2 | 331 |
| 675 | Crusader C1 Spirit | Aither | B | Quantum Drive | 5.9 | 22.0 | 268.2 | 276 |
| 676 | Crusader C1 Spirit | Torrent | C | Quantum Drive | 5.9 | 22.0 | 268.2 | 263 |
| 677 | Crusader C1 Spirit | Khaos | C | Quantum Drive | 5.9 | 22.0 | 268.2 | 251 |
| 678 | Crusader C1 Spirit | Quest | D | Quantum Drive | 5.9 | 22.0 | 268.2 | 214 |
| 679 | Crusader C1 Spirit | Odyssey | C | Quantum Drive | 5.9 | 22.0 | 268.2 | 238 |
| 680 | MISC Freelancer | Cascade | D | Quantum Drive | 5.9 | 22.0 | 268.2 | 237 |
| 681 | MISC Freelancer | SparkFire | C | Quantum Drive | 5.9 | 22.0 | 268.2 | 301 |
| 682 | MISC Freelancer | Flash | B | Quantum Drive | 5.9 | 22.0 | 268.2 | 290 |
| 683 | MISC Freelancer | Hemera | A | Quantum Drive | 5.9 | 22.0 | 268.2 | 326 |
| 684 | MISC Freelancer | Sojourn | B | Quantum Drive | 5.9 | 22.0 | 268.2 | 262 |
| 685 | MISC Freelancer | SunFire | B | Quantum Drive | 5.9 | 22.0 | 268.2 | 331 |
| 686 | MISC Freelancer | Aither | B | Quantum Drive | 5.9 | 22.0 | 268.2 | 276 |
| 687 | MISC Freelancer | Torrent | C | Quantum Drive | 5.9 | 22.0 | 268.2 | 263 |
| 688 | MISC Freelancer | Khaos | C | Quantum Drive | 5.9 | 22.0 | 268.2 | 251 |
| 689 | MISC Freelancer | Quest | D | Quantum Drive | 5.9 | 22.0 | 268.2 | 214 |
| 690 | MISC Freelancer | Odyssey ★ | C | Quantum Drive | 5.9 | 22.0 | 268.2 | 238 |
| 691 | MISC Freelancer MIS | Cascade | D | Quantum Drive | 5.9 | 22.0 | 268.2 | 237 |
| 692 | MISC Freelancer MIS | SparkFire | C | Quantum Drive | 5.9 | 22.0 | 268.2 | 301 |
| 693 | MISC Freelancer MIS | Flash | B | Quantum Drive | 5.9 | 22.0 | 268.2 | 290 |
| 694 | MISC Freelancer MIS | Hemera | A | Quantum Drive | 5.9 | 22.0 | 268.2 | 326 |
| 695 | MISC Freelancer MIS | Sojourn | B | Quantum Drive | 5.9 | 22.0 | 268.2 | 262 |
| 696 | MISC Freelancer MIS | SunFire | B | Quantum Drive | 5.9 | 22.0 | 268.2 | 331 |
| 697 | MISC Freelancer MIS | Aither | B | Quantum Drive | 5.9 | 22.0 | 268.2 | 276 |
| 698 | MISC Freelancer MIS | Torrent | C | Quantum Drive | 5.9 | 22.0 | 268.2 | 263 |
| 699 | MISC Freelancer MIS | Khaos | C | Quantum Drive | 5.9 | 22.0 | 268.2 | 251 |
| 700 | MISC Freelancer MIS | Quest | D | Quantum Drive | 5.9 | 22.0 | 268.2 | 214 |
| 701 | MISC Freelancer MIS | Odyssey | C | Quantum Drive | 5.9 | 22.0 | 268.2 | 238 |
| 702 | Aegis Vanguard Harbinger | Crossfield | C | Quantum Drive | 5.5 | 21.0 | 261.9 | 203 |
| 703 | Aegis Vanguard Harbinger | XL-1 | A | Quantum Drive | 5.5 | 21.0 | 261.9 | 264 |
| 704 | Aegis Vanguard Harbinger | Yeager ★ | B | Quantum Drive | 5.5 | 21.0 | 261.9 | 224 |
| 705 | Aegis Vanguard Sentinel | Crossfield | C | Quantum Drive | 5.5 | 21.0 | 261.9 | 203 |
| 706 | Aegis Vanguard Sentinel | XL-1 | A | Quantum Drive | 5.5 | 21.0 | 261.9 | 264 |
| 707 | Aegis Vanguard Sentinel | Yeager | B | Quantum Drive | 5.5 | 21.0 | 261.9 | 224 |
| 708 | Aegis Vanguard Warden | Crossfield ★ | C | Quantum Drive | 5.5 | 21.0 | 261.9 | 203 |
| 709 | Aegis Vanguard Warden | XL-1 | A | Quantum Drive | 5.5 | 21.0 | 261.9 | 264 |
| 710 | Aegis Vanguard Warden | Yeager | B | Quantum Drive | 5.5 | 21.0 | 261.9 | 224 |
| 711 | Drake Cutlass Black | Nova | C | Quantum Drive | 4.6 | 18.0 | 255.6 | 211 |
| 712 | Drake Cutlass Black | Spicule | A | Quantum Drive | 4.6 | 18.0 | 255.6 | 274 |
| 713 | Drake Cutlass Black | Bolt | B | Quantum Drive | 4.6 | 18.0 | 255.6 | 232 |
| 714 | Drake Cutlass Blue | Nova | C | Quantum Drive | 4.6 | 18.0 | 255.6 | 211 |
| 715 | Drake Cutlass Blue | Spicule | A | Quantum Drive | 4.6 | 18.0 | 255.6 | 274 |
| 716 | Drake Cutlass Blue | Bolt | B | Quantum Drive | 4.6 | 18.0 | 255.6 | 232 |
| 717 | Drake Cutlass Red | Nova | C | Quantum Drive | 4.6 | 18.0 | 255.6 | 211 |
| 718 | Drake Cutlass Red | Spicule | A | Quantum Drive | 4.6 | 18.0 | 255.6 | 274 |
| 719 | Drake Cutlass Red | Bolt | B | Quantum Drive | 4.6 | 18.0 | 255.6 | 232 |
| 720 | Esperia Stinger | Nova | C | Quantum Drive | 4.6 | 18.0 | 255.6 | 211 |
| 721 | Esperia Stinger | Spicule | A | Quantum Drive | 4.6 | 18.0 | 255.6 | 274 |
| 722 | Esperia Stinger | Bolt | B | Quantum Drive | 4.6 | 18.0 | 255.6 | 232 |
| 723 | Mirai Guardian | Nova | C | Quantum Drive | 4.6 | 18.0 | 255.6 | 211 |
| 724 | Mirai Guardian | Spicule | A | Quantum Drive | 4.6 | 18.0 | 255.6 | 274 |
| 725 | Mirai Guardian | Bolt | B | Quantum Drive | 4.6 | 18.0 | 255.6 | 232 |
| 726 | Mirai Guardian MX | Nova | C | Quantum Drive | 4.6 | 18.0 | 255.6 | 211 |
| 727 | Mirai Guardian MX | Spicule | A | Quantum Drive | 4.6 | 18.0 | 255.6 | 274 |
| 728 | Mirai Guardian MX | Bolt | B | Quantum Drive | 4.6 | 18.0 | 255.6 | 232 |
| 729 | Origin M80 | Nova | C | Quantum Drive | 4.6 | 18.0 | 255.6 | 211 |
| 730 | Origin M80 | Spicule | A | Quantum Drive | 4.6 | 18.0 | 255.6 | 274 |
| 731 | Origin M80 | Bolt | B | Quantum Drive | 4.6 | 18.0 | 255.6 | 232 |
| 732 | Aegis Vanguard Hoplite | Yaluk | D | Quantum Drive | 5.1 | 20.0 | 255.0 | 248 |
| 733 | Aegis Vanguard Hoplite | Bolon | C | Quantum Drive | 5.1 | 20.0 | 255.0 | 276 |
| 734 | Aegis Vanguard Hoplite | Huracan | B | Quantum Drive | 5.1 | 20.0 | 255.0 | 304 |
| 735 | Aegis Vanguard Harbinger | Cascade | D | Quantum Drive | 5.5 | 22.0 | 250.0 | 237 |
| 736 | Aegis Vanguard Harbinger | SparkFire | C | Quantum Drive | 5.5 | 22.0 | 250.0 | 301 |
| 737 | Aegis Vanguard Harbinger | Flash | B | Quantum Drive | 5.5 | 22.0 | 250.0 | 290 |
| 738 | Aegis Vanguard Harbinger | Hemera | A | Quantum Drive | 5.5 | 22.0 | 250.0 | 326 |
| 739 | Aegis Vanguard Harbinger | Sojourn | B | Quantum Drive | 5.5 | 22.0 | 250.0 | 262 |
| 740 | Aegis Vanguard Harbinger | SunFire | B | Quantum Drive | 5.5 | 22.0 | 250.0 | 331 |
| 741 | Aegis Vanguard Harbinger | Aither | B | Quantum Drive | 5.5 | 22.0 | 250.0 | 276 |
| 742 | Aegis Vanguard Harbinger | Torrent | C | Quantum Drive | 5.5 | 22.0 | 250.0 | 263 |
| 743 | Aegis Vanguard Harbinger | Khaos | C | Quantum Drive | 5.5 | 22.0 | 250.0 | 251 |
| 744 | Aegis Vanguard Harbinger | Quest | D | Quantum Drive | 5.5 | 22.0 | 250.0 | 214 |
| 745 | Aegis Vanguard Harbinger | Odyssey | C | Quantum Drive | 5.5 | 22.0 | 250.0 | 238 |
| 746 | Aegis Vanguard Sentinel | Cascade | D | Quantum Drive | 5.5 | 22.0 | 250.0 | 237 |
| 747 | Aegis Vanguard Sentinel | SparkFire | C | Quantum Drive | 5.5 | 22.0 | 250.0 | 301 |
| 748 | Aegis Vanguard Sentinel | Flash | B | Quantum Drive | 5.5 | 22.0 | 250.0 | 290 |
| 749 | Aegis Vanguard Sentinel | Hemera | A | Quantum Drive | 5.5 | 22.0 | 250.0 | 326 |
| 750 | Aegis Vanguard Sentinel | Sojourn | B | Quantum Drive | 5.5 | 22.0 | 250.0 | 262 |
| 751 | Aegis Vanguard Sentinel | SunFire | B | Quantum Drive | 5.5 | 22.0 | 250.0 | 331 |
| 752 | Aegis Vanguard Sentinel | Aither | B | Quantum Drive | 5.5 | 22.0 | 250.0 | 276 |
| 753 | Aegis Vanguard Sentinel | Torrent | C | Quantum Drive | 5.5 | 22.0 | 250.0 | 263 |
| 754 | Aegis Vanguard Sentinel | Khaos | C | Quantum Drive | 5.5 | 22.0 | 250.0 | 251 |
| 755 | Aegis Vanguard Sentinel | Quest | D | Quantum Drive | 5.5 | 22.0 | 250.0 | 214 |
| 756 | Aegis Vanguard Sentinel | Odyssey | C | Quantum Drive | 5.5 | 22.0 | 250.0 | 238 |
| 757 | Aegis Vanguard Warden | Cascade | D | Quantum Drive | 5.5 | 22.0 | 250.0 | 237 |
| 758 | Aegis Vanguard Warden | SparkFire | C | Quantum Drive | 5.5 | 22.0 | 250.0 | 301 |
| 759 | Aegis Vanguard Warden | Flash | B | Quantum Drive | 5.5 | 22.0 | 250.0 | 290 |
| 760 | Aegis Vanguard Warden | Hemera | A | Quantum Drive | 5.5 | 22.0 | 250.0 | 326 |
| 761 | Aegis Vanguard Warden | Sojourn | B | Quantum Drive | 5.5 | 22.0 | 250.0 | 262 |
| 762 | Aegis Vanguard Warden | SunFire | B | Quantum Drive | 5.5 | 22.0 | 250.0 | 331 |
| 763 | Aegis Vanguard Warden | Aither | B | Quantum Drive | 5.5 | 22.0 | 250.0 | 276 |
| 764 | Aegis Vanguard Warden | Torrent | C | Quantum Drive | 5.5 | 22.0 | 250.0 | 263 |
| 765 | Aegis Vanguard Warden | Khaos | C | Quantum Drive | 5.5 | 22.0 | 250.0 | 251 |
| 766 | Aegis Vanguard Warden | Quest | D | Quantum Drive | 5.5 | 22.0 | 250.0 | 214 |
| 767 | Aegis Vanguard Warden | Odyssey | C | Quantum Drive | 5.5 | 22.0 | 250.0 | 238 |
| 768 | Aegis Vanguard Hoplite | Crossfield ★ | C | Quantum Drive | 5.1 | 21.0 | 242.9 | 203 |
| 769 | Aegis Vanguard Hoplite | XL-1 | A | Quantum Drive | 5.1 | 21.0 | 242.9 | 264 |
| 770 | Aegis Vanguard Hoplite | Yeager | B | Quantum Drive | 5.1 | 21.0 | 242.9 | 224 |
| 771 | Aegis Vanguard Hoplite | Cascade | D | Quantum Drive | 5.1 | 22.0 | 231.8 | 237 |
| 772 | Aegis Vanguard Hoplite | SparkFire | C | Quantum Drive | 5.1 | 22.0 | 231.8 | 301 |
| 773 | Aegis Vanguard Hoplite | Flash | B | Quantum Drive | 5.1 | 22.0 | 231.8 | 290 |
| 774 | Aegis Vanguard Hoplite | Hemera | A | Quantum Drive | 5.1 | 22.0 | 231.8 | 326 |
| 775 | Aegis Vanguard Hoplite | Sojourn | B | Quantum Drive | 5.1 | 22.0 | 231.8 | 262 |
| 776 | Aegis Vanguard Hoplite | SunFire | B | Quantum Drive | 5.1 | 22.0 | 231.8 | 331 |
| 777 | Aegis Vanguard Hoplite | Aither | B | Quantum Drive | 5.1 | 22.0 | 231.8 | 276 |
| 778 | Aegis Vanguard Hoplite | Torrent | C | Quantum Drive | 5.1 | 22.0 | 231.8 | 263 |
| 779 | Aegis Vanguard Hoplite | Khaos | C | Quantum Drive | 5.1 | 22.0 | 231.8 | 251 |
| 780 | Aegis Vanguard Hoplite | Quest | D | Quantum Drive | 5.1 | 22.0 | 231.8 | 214 |
| 781 | Aegis Vanguard Hoplite | Odyssey | C | Quantum Drive | 5.1 | 22.0 | 231.8 | 238 |
| 782 | Drake Cutlass Black | Yaluk | D | Quantum Drive | 4.6 | 20.0 | 230.0 | 248 |
| 783 | Drake Cutlass Black | Bolon | C | Quantum Drive | 4.6 | 20.0 | 230.0 | 276 |
| 784 | Drake Cutlass Black | Huracan | B | Quantum Drive | 4.6 | 20.0 | 230.0 | 304 |
| 785 | Drake Cutlass Blue | Yaluk | D | Quantum Drive | 4.6 | 20.0 | 230.0 | 248 |
| 786 | Drake Cutlass Blue | Bolon ★ | C | Quantum Drive | 4.6 | 20.0 | 230.0 | 276 |
| 787 | Drake Cutlass Blue | Huracan | B | Quantum Drive | 4.6 | 20.0 | 230.0 | 304 |
| 788 | Drake Cutlass Red | Yaluk | D | Quantum Drive | 4.6 | 20.0 | 230.0 | 248 |
| 789 | Drake Cutlass Red | Bolon ★ | C | Quantum Drive | 4.6 | 20.0 | 230.0 | 276 |
| 790 | Drake Cutlass Red | Huracan | B | Quantum Drive | 4.6 | 20.0 | 230.0 | 304 |
| 791 | Esperia Stinger | Yaluk | D | Quantum Drive | 4.6 | 20.0 | 230.0 | 248 |
| 792 | Esperia Stinger | Bolon ★ | C | Quantum Drive | 4.6 | 20.0 | 230.0 | 276 |
| 793 | Esperia Stinger | Huracan | B | Quantum Drive | 4.6 | 20.0 | 230.0 | 304 |
| 794 | Mirai Guardian | Yaluk | D | Quantum Drive | 4.6 | 20.0 | 230.0 | 248 |
| 795 | Mirai Guardian | Bolon | C | Quantum Drive | 4.6 | 20.0 | 230.0 | 276 |
| 796 | Mirai Guardian | Huracan | B | Quantum Drive | 4.6 | 20.0 | 230.0 | 304 |
| 797 | Mirai Guardian MX | Yaluk | D | Quantum Drive | 4.6 | 20.0 | 230.0 | 248 |
| 798 | Mirai Guardian MX | Bolon | C | Quantum Drive | 4.6 | 20.0 | 230.0 | 276 |
| 799 | Mirai Guardian MX | Huracan | B | Quantum Drive | 4.6 | 20.0 | 230.0 | 304 |
| 800 | Origin M80 | Yaluk | D | Quantum Drive | 4.6 | 20.0 | 230.0 | 248 |
| 801 | Origin M80 | Bolon | C | Quantum Drive | 4.6 | 20.0 | 230.0 | 276 |
| 802 | Origin M80 | Huracan | B | Quantum Drive | 4.6 | 20.0 | 230.0 | 304 |
| 803 | Grey's Shiv | Nova | C | Quantum Drive | 4.1 | 18.0 | 227.8 | 211 |
| 804 | Grey's Shiv | Spicule | A | Quantum Drive | 4.1 | 18.0 | 227.8 | 274 |
| 805 | Grey's Shiv | Bolt | B | Quantum Drive | 4.1 | 18.0 | 227.8 | 232 |
| 806 | Drake Cutlass Black | Crossfield | C | Quantum Drive | 4.6 | 21.0 | 219.0 | 203 |
| 807 | Drake Cutlass Black | XL-1 | A | Quantum Drive | 4.6 | 21.0 | 219.0 | 264 |
| 808 | Drake Cutlass Black | Yeager | B | Quantum Drive | 4.6 | 21.0 | 219.0 | 224 |
| 809 | Drake Cutlass Blue | Crossfield | C | Quantum Drive | 4.6 | 21.0 | 219.0 | 203 |
| 810 | Drake Cutlass Blue | XL-1 | A | Quantum Drive | 4.6 | 21.0 | 219.0 | 264 |
| 811 | Drake Cutlass Blue | Yeager | B | Quantum Drive | 4.6 | 21.0 | 219.0 | 224 |
| 812 | Drake Cutlass Red | Crossfield | C | Quantum Drive | 4.6 | 21.0 | 219.0 | 203 |
| 813 | Drake Cutlass Red | XL-1 | A | Quantum Drive | 4.6 | 21.0 | 219.0 | 264 |
| 814 | Drake Cutlass Red | Yeager | B | Quantum Drive | 4.6 | 21.0 | 219.0 | 224 |
| 815 | Esperia Stinger | Crossfield | C | Quantum Drive | 4.6 | 21.0 | 219.0 | 203 |
| 816 | Esperia Stinger | XL-1 | A | Quantum Drive | 4.6 | 21.0 | 219.0 | 264 |
| 817 | Esperia Stinger | Yeager | B | Quantum Drive | 4.6 | 21.0 | 219.0 | 224 |
| 818 | Mirai Guardian | Crossfield ★ | C | Quantum Drive | 4.6 | 21.0 | 219.0 | 203 |
| 819 | Mirai Guardian | XL-1 | A | Quantum Drive | 4.6 | 21.0 | 219.0 | 264 |
| 820 | Mirai Guardian | Yeager | B | Quantum Drive | 4.6 | 21.0 | 219.0 | 224 |
| 821 | Mirai Guardian MX | Crossfield ★ | C | Quantum Drive | 4.6 | 21.0 | 219.0 | 203 |
| 822 | Mirai Guardian MX | XL-1 | A | Quantum Drive | 4.6 | 21.0 | 219.0 | 264 |
| 823 | Mirai Guardian MX | Yeager | B | Quantum Drive | 4.6 | 21.0 | 219.0 | 224 |
| 824 | Origin M80 | Crossfield | C | Quantum Drive | 4.6 | 21.0 | 219.0 | 203 |
| 825 | Origin M80 | XL-1 | A | Quantum Drive | 4.6 | 21.0 | 219.0 | 264 |
| 826 | Origin M80 | Yeager | B | Quantum Drive | 4.6 | 21.0 | 219.0 | 224 |
| 827 | Drake Cutlass Black | Cascade | D | Quantum Drive | 4.6 | 22.0 | 209.1 | 237 |
| 828 | Drake Cutlass Black | SparkFire | C | Quantum Drive | 4.6 | 22.0 | 209.1 | 301 |
| 829 | Drake Cutlass Black | Flash | B | Quantum Drive | 4.6 | 22.0 | 209.1 | 290 |
| 830 | Drake Cutlass Black | Hemera | A | Quantum Drive | 4.6 | 22.0 | 209.1 | 326 |
| 831 | Drake Cutlass Black | Sojourn | B | Quantum Drive | 4.6 | 22.0 | 209.1 | 262 |
| 832 | Drake Cutlass Black | SunFire | B | Quantum Drive | 4.6 | 22.0 | 209.1 | 331 |
| 833 | Drake Cutlass Black | Aither | B | Quantum Drive | 4.6 | 22.0 | 209.1 | 276 |
| 834 | Drake Cutlass Black | Torrent | C | Quantum Drive | 4.6 | 22.0 | 209.1 | 263 |
| 835 | Drake Cutlass Black | Khaos | C | Quantum Drive | 4.6 | 22.0 | 209.1 | 251 |
| 836 | Drake Cutlass Black | Quest | D | Quantum Drive | 4.6 | 22.0 | 209.1 | 214 |
| 837 | Drake Cutlass Black | Odyssey ★ | C | Quantum Drive | 4.6 | 22.0 | 209.1 | 238 |
| 838 | Drake Cutlass Blue | Cascade | D | Quantum Drive | 4.6 | 22.0 | 209.1 | 237 |
| 839 | Drake Cutlass Blue | SparkFire | C | Quantum Drive | 4.6 | 22.0 | 209.1 | 301 |
| 840 | Drake Cutlass Blue | Flash | B | Quantum Drive | 4.6 | 22.0 | 209.1 | 290 |
| 841 | Drake Cutlass Blue | Hemera | A | Quantum Drive | 4.6 | 22.0 | 209.1 | 326 |
| 842 | Drake Cutlass Blue | Sojourn | B | Quantum Drive | 4.6 | 22.0 | 209.1 | 262 |
| 843 | Drake Cutlass Blue | SunFire | B | Quantum Drive | 4.6 | 22.0 | 209.1 | 331 |
| 844 | Drake Cutlass Blue | Aither | B | Quantum Drive | 4.6 | 22.0 | 209.1 | 276 |
| 845 | Drake Cutlass Blue | Torrent | C | Quantum Drive | 4.6 | 22.0 | 209.1 | 263 |
| 846 | Drake Cutlass Blue | Khaos | C | Quantum Drive | 4.6 | 22.0 | 209.1 | 251 |
| 847 | Drake Cutlass Blue | Quest | D | Quantum Drive | 4.6 | 22.0 | 209.1 | 214 |
| 848 | Drake Cutlass Blue | Odyssey | C | Quantum Drive | 4.6 | 22.0 | 209.1 | 238 |
| 849 | Drake Cutlass Red | Cascade | D | Quantum Drive | 4.6 | 22.0 | 209.1 | 237 |
| 850 | Drake Cutlass Red | SparkFire | C | Quantum Drive | 4.6 | 22.0 | 209.1 | 301 |
| 851 | Drake Cutlass Red | Flash | B | Quantum Drive | 4.6 | 22.0 | 209.1 | 290 |
| 852 | Drake Cutlass Red | Hemera | A | Quantum Drive | 4.6 | 22.0 | 209.1 | 326 |
| 853 | Drake Cutlass Red | Sojourn | B | Quantum Drive | 4.6 | 22.0 | 209.1 | 262 |
| 854 | Drake Cutlass Red | SunFire | B | Quantum Drive | 4.6 | 22.0 | 209.1 | 331 |
| 855 | Drake Cutlass Red | Aither | B | Quantum Drive | 4.6 | 22.0 | 209.1 | 276 |
| 856 | Drake Cutlass Red | Torrent | C | Quantum Drive | 4.6 | 22.0 | 209.1 | 263 |
| 857 | Drake Cutlass Red | Khaos | C | Quantum Drive | 4.6 | 22.0 | 209.1 | 251 |
| 858 | Drake Cutlass Red | Quest | D | Quantum Drive | 4.6 | 22.0 | 209.1 | 214 |
| 859 | Drake Cutlass Red | Odyssey | C | Quantum Drive | 4.6 | 22.0 | 209.1 | 238 |
| 860 | Esperia Stinger | Cascade | D | Quantum Drive | 4.6 | 22.0 | 209.1 | 237 |
| 861 | Esperia Stinger | SparkFire | C | Quantum Drive | 4.6 | 22.0 | 209.1 | 301 |
| 862 | Esperia Stinger | Flash | B | Quantum Drive | 4.6 | 22.0 | 209.1 | 290 |
| 863 | Esperia Stinger | Hemera | A | Quantum Drive | 4.6 | 22.0 | 209.1 | 326 |
| 864 | Esperia Stinger | Sojourn | B | Quantum Drive | 4.6 | 22.0 | 209.1 | 262 |
| 865 | Esperia Stinger | SunFire | B | Quantum Drive | 4.6 | 22.0 | 209.1 | 331 |
| 866 | Esperia Stinger | Aither | B | Quantum Drive | 4.6 | 22.0 | 209.1 | 276 |
| 867 | Esperia Stinger | Torrent | C | Quantum Drive | 4.6 | 22.0 | 209.1 | 263 |
| 868 | Esperia Stinger | Khaos | C | Quantum Drive | 4.6 | 22.0 | 209.1 | 251 |
| 869 | Esperia Stinger | Quest | D | Quantum Drive | 4.6 | 22.0 | 209.1 | 214 |
| 870 | Esperia Stinger | Odyssey | C | Quantum Drive | 4.6 | 22.0 | 209.1 | 238 |
| 871 | Mirai Guardian | Cascade | D | Quantum Drive | 4.6 | 22.0 | 209.1 | 237 |
| 872 | Mirai Guardian | SparkFire | C | Quantum Drive | 4.6 | 22.0 | 209.1 | 301 |
| 873 | Mirai Guardian | Flash | B | Quantum Drive | 4.6 | 22.0 | 209.1 | 290 |
| 874 | Mirai Guardian | Hemera | A | Quantum Drive | 4.6 | 22.0 | 209.1 | 326 |
| 875 | Mirai Guardian | Sojourn | B | Quantum Drive | 4.6 | 22.0 | 209.1 | 262 |
| 876 | Mirai Guardian | SunFire | B | Quantum Drive | 4.6 | 22.0 | 209.1 | 331 |
| 877 | Mirai Guardian | Aither | B | Quantum Drive | 4.6 | 22.0 | 209.1 | 276 |
| 878 | Mirai Guardian | Torrent | C | Quantum Drive | 4.6 | 22.0 | 209.1 | 263 |
| 879 | Mirai Guardian | Khaos | C | Quantum Drive | 4.6 | 22.0 | 209.1 | 251 |
| 880 | Mirai Guardian | Quest | D | Quantum Drive | 4.6 | 22.0 | 209.1 | 214 |
| 881 | Mirai Guardian | Odyssey | C | Quantum Drive | 4.6 | 22.0 | 209.1 | 238 |
| 882 | Mirai Guardian MX | Cascade | D | Quantum Drive | 4.6 | 22.0 | 209.1 | 237 |
| 883 | Mirai Guardian MX | SparkFire | C | Quantum Drive | 4.6 | 22.0 | 209.1 | 301 |
| 884 | Mirai Guardian MX | Flash | B | Quantum Drive | 4.6 | 22.0 | 209.1 | 290 |
| 885 | Mirai Guardian MX | Hemera | A | Quantum Drive | 4.6 | 22.0 | 209.1 | 326 |
| 886 | Mirai Guardian MX | Sojourn | B | Quantum Drive | 4.6 | 22.0 | 209.1 | 262 |
| 887 | Mirai Guardian MX | SunFire | B | Quantum Drive | 4.6 | 22.0 | 209.1 | 331 |
| 888 | Mirai Guardian MX | Aither | B | Quantum Drive | 4.6 | 22.0 | 209.1 | 276 |
| 889 | Mirai Guardian MX | Torrent | C | Quantum Drive | 4.6 | 22.0 | 209.1 | 263 |
| 890 | Mirai Guardian MX | Khaos | C | Quantum Drive | 4.6 | 22.0 | 209.1 | 251 |
| 891 | Mirai Guardian MX | Quest | D | Quantum Drive | 4.6 | 22.0 | 209.1 | 214 |
| 892 | Mirai Guardian MX | Odyssey | C | Quantum Drive | 4.6 | 22.0 | 209.1 | 238 |
| 893 | Origin M80 | Cascade | D | Quantum Drive | 4.6 | 22.0 | 209.1 | 237 |
| 894 | Origin M80 | SparkFire | C | Quantum Drive | 4.6 | 22.0 | 209.1 | 301 |
| 895 | Origin M80 | Flash | B | Quantum Drive | 4.6 | 22.0 | 209.1 | 290 |
| 896 | Origin M80 | Hemera | A | Quantum Drive | 4.6 | 22.0 | 209.1 | 326 |
| 897 | Origin M80 | Sojourn | B | Quantum Drive | 4.6 | 22.0 | 209.1 | 262 |
| 898 | Origin M80 | SunFire | B | Quantum Drive | 4.6 | 22.0 | 209.1 | 331 |
| 899 | Origin M80 | Aither | B | Quantum Drive | 4.6 | 22.0 | 209.1 | 276 |
| 900 | Origin M80 | Torrent ★ | C | Quantum Drive | 4.6 | 22.0 | 209.1 | 263 |
| 901 | Origin M80 | Khaos | C | Quantum Drive | 4.6 | 22.0 | 209.1 | 251 |
| 902 | Origin M80 | Quest | D | Quantum Drive | 4.6 | 22.0 | 209.1 | 214 |
| 903 | Origin M80 | Odyssey | C | Quantum Drive | 4.6 | 22.0 | 209.1 | 238 |
| 904 | Grey's Shiv | Yaluk | D | Quantum Drive | 4.1 | 20.0 | 205.0 | 248 |
| 905 | Grey's Shiv | Bolon | C | Quantum Drive | 4.1 | 20.0 | 205.0 | 276 |
| 906 | Grey's Shiv | Huracan | B | Quantum Drive | 4.1 | 20.0 | 205.0 | 304 |
| 907 | Grey's Shiv | Crossfield | C | Quantum Drive | 4.1 | 21.0 | 195.2 | 203 |
| 908 | Grey's Shiv | XL-1 | A | Quantum Drive | 4.1 | 21.0 | 195.2 | 264 |
| 909 | Grey's Shiv | Yeager | B | Quantum Drive | 4.1 | 21.0 | 195.2 | 224 |
| 910 | Grey's Shiv | Cascade | D | Quantum Drive | 4.1 | 22.0 | 186.4 | 237 |
| 911 | Grey's Shiv | SparkFire | C | Quantum Drive | 4.1 | 22.0 | 186.4 | 301 |
| 912 | Grey's Shiv | Flash | B | Quantum Drive | 4.1 | 22.0 | 186.4 | 290 |
| 913 | Grey's Shiv | Hemera | A | Quantum Drive | 4.1 | 22.0 | 186.4 | 326 |
| 914 | Grey's Shiv | Sojourn | B | Quantum Drive | 4.1 | 22.0 | 186.4 | 262 |
| 915 | Grey's Shiv | SunFire | B | Quantum Drive | 4.1 | 22.0 | 186.4 | 331 |
| 916 | Grey's Shiv | Aither | B | Quantum Drive | 4.1 | 22.0 | 186.4 | 276 |
| 917 | Grey's Shiv | Torrent | C | Quantum Drive | 4.1 | 22.0 | 186.4 | 263 |
| 918 | Grey's Shiv | Khaos | C | Quantum Drive | 4.1 | 22.0 | 186.4 | 251 |
| 919 | Grey's Shiv | Quest | D | Quantum Drive | 4.1 | 22.0 | 186.4 | 214 |
| 920 | Grey's Shiv | Odyssey ★ | C | Quantum Drive | 4.1 | 22.0 | 186.4 | 238 |

## Quantum drive size 3 (12 ships, 180 combinations)

| # | Ship | Quantum drive | Grade | Class | Tank SCU | mSCU/Gm | Range Gm | Speed Mm/s |
|--|--|--|--|--|--|--|--|--|
| 1 | Aegis Reclaimer | Agni | B | Quantum Drive | 21.8 | 36.0 | 605.6 | 586 |
| 2 | Aegis Reclaimer | Vesta | D | Quantum Drive | 21.8 | 36.0 | 605.6 | 479 |
| 3 | Aegis Reclaimer | Kama ★ | C | Quantum Drive | 21.8 | 36.0 | 605.6 | 532 |
| 4 | Anvil Carrack | Agni | B | Quantum Drive | 20.9 | 36.0 | 580.6 | 586 |
| 5 | Anvil Carrack | Vesta | D | Quantum Drive | 20.9 | 36.0 | 580.6 | 479 |
| 6 | Anvil Carrack | Kama ★ | C | Quantum Drive | 20.9 | 36.0 | 580.6 | 532 |
| 7 | Crusader A2 Hercules Starlifter | Agni | B | Quantum Drive | 20.9 | 36.0 | 580.6 | 586 |
| 8 | Crusader A2 Hercules Starlifter | Vesta | D | Quantum Drive | 20.9 | 36.0 | 580.6 | 479 |
| 9 | Crusader A2 Hercules Starlifter | Kama | C | Quantum Drive | 20.9 | 36.0 | 580.6 | 532 |
| 10 | Crusader C2 Hercules Starlifter | Agni | B | Quantum Drive | 20.9 | 36.0 | 580.6 | 586 |
| 11 | Crusader C2 Hercules Starlifter | Vesta | D | Quantum Drive | 20.9 | 36.0 | 580.6 | 479 |
| 12 | Crusader C2 Hercules Starlifter | Kama ★ | C | Quantum Drive | 20.9 | 36.0 | 580.6 | 532 |
| 13 | Crusader M2 Hercules Starlifter | Agni | B | Quantum Drive | 20.9 | 36.0 | 580.6 | 586 |
| 14 | Crusader M2 Hercules Starlifter | Vesta | D | Quantum Drive | 20.9 | 36.0 | 580.6 | 479 |
| 15 | Crusader M2 Hercules Starlifter | Kama | C | Quantum Drive | 20.9 | 36.0 | 580.6 | 532 |
| 16 | Drake Ironclad | Agni | B | Quantum Drive | 20.9 | 36.0 | 580.6 | 586 |
| 17 | Drake Ironclad | Vesta | D | Quantum Drive | 20.9 | 36.0 | 580.6 | 479 |
| 18 | Drake Ironclad | Kama ★ | C | Quantum Drive | 20.9 | 36.0 | 580.6 | 532 |
| 19 | Drake Ironclad Assault | Agni | B | Quantum Drive | 20.9 | 36.0 | 580.6 | 586 |
| 20 | Drake Ironclad Assault | Vesta | D | Quantum Drive | 20.9 | 36.0 | 580.6 | 479 |
| 21 | Drake Ironclad Assault | Kama ★ | C | Quantum Drive | 20.9 | 36.0 | 580.6 | 532 |
| 22 | Aegis Reclaimer | Pontes | C | Quantum Drive | 21.8 | 37.99999999999999 | 573.7 | 392 |
| 23 | Aegis Reclaimer | TS-2 | A | Quantum Drive | 21.8 | 37.99999999999999 | 573.7 | 510 |
| 24 | Aegis Reclaimer | Balandin | B | Quantum Drive | 21.8 | 37.99999999999999 | 573.7 | 431 |
| 25 | Aegis Reclaimer | Ranger | B | Quantum Drive | 21.8 | 39.0 | 559.0 | 506 |
| 26 | Aegis Reclaimer | Drifter | D | Quantum Drive | 21.8 | 39.0 | 559.0 | 414 |
| 27 | Aegis Reclaimer | Metis | C | Quantum Drive | 21.8 | 39.0 | 559.0 | 484 |
| 28 | Aegis Reclaimer | Wanderer | C | Quantum Drive | 21.8 | 39.0 | 559.0 | 460 |
| 29 | Aegis Reclaimer | Erebos | A | Quantum Drive | 21.8 | 39.0 | 559.0 | 629 |
| 30 | Aegis Reclaimer | Echo | D | Quantum Drive | 21.8 | 39.0 | 559.0 | 457 |
| 31 | Aegis Reclaimer | Fissure | C | Quantum Drive | 21.8 | 39.0 | 559.0 | 508 |
| 32 | Aegis Reclaimer | Tyche | B | Quantum Drive | 21.8 | 39.0 | 559.0 | 532 |
| 33 | Aegis Reclaimer | Impulse | B | Quantum Drive | 21.8 | 39.0 | 559.0 | 559 |
| 34 | Anvil Carrack | Pontes | C | Quantum Drive | 20.9 | 37.99999999999999 | 550.0 | 392 |
| 35 | Anvil Carrack | TS-2 | A | Quantum Drive | 20.9 | 37.99999999999999 | 550.0 | 510 |
| 36 | Anvil Carrack | Balandin | B | Quantum Drive | 20.9 | 37.99999999999999 | 550.0 | 431 |
| 37 | Crusader A2 Hercules Starlifter | Pontes ★ | C | Quantum Drive | 20.9 | 37.99999999999999 | 550.0 | 392 |
| 38 | Crusader A2 Hercules Starlifter | TS-2 | A | Quantum Drive | 20.9 | 37.99999999999999 | 550.0 | 510 |
| 39 | Crusader A2 Hercules Starlifter | Balandin | B | Quantum Drive | 20.9 | 37.99999999999999 | 550.0 | 431 |
| 40 | Crusader C2 Hercules Starlifter | Pontes | C | Quantum Drive | 20.9 | 37.99999999999999 | 550.0 | 392 |
| 41 | Crusader C2 Hercules Starlifter | TS-2 | A | Quantum Drive | 20.9 | 37.99999999999999 | 550.0 | 510 |
| 42 | Crusader C2 Hercules Starlifter | Balandin | B | Quantum Drive | 20.9 | 37.99999999999999 | 550.0 | 431 |
| 43 | Crusader M2 Hercules Starlifter | Pontes ★ | C | Quantum Drive | 20.9 | 37.99999999999999 | 550.0 | 392 |
| 44 | Crusader M2 Hercules Starlifter | TS-2 | A | Quantum Drive | 20.9 | 37.99999999999999 | 550.0 | 510 |
| 45 | Crusader M2 Hercules Starlifter | Balandin | B | Quantum Drive | 20.9 | 37.99999999999999 | 550.0 | 431 |
| 46 | Drake Ironclad | Pontes | C | Quantum Drive | 20.9 | 37.99999999999999 | 550.0 | 392 |
| 47 | Drake Ironclad | TS-2 | A | Quantum Drive | 20.9 | 37.99999999999999 | 550.0 | 510 |
| 48 | Drake Ironclad | Balandin | B | Quantum Drive | 20.9 | 37.99999999999999 | 550.0 | 431 |
| 49 | Drake Ironclad Assault | Pontes | C | Quantum Drive | 20.9 | 37.99999999999999 | 550.0 | 392 |
| 50 | Drake Ironclad Assault | TS-2 | A | Quantum Drive | 20.9 | 37.99999999999999 | 550.0 | 510 |
| 51 | Drake Ironclad Assault | Balandin | B | Quantum Drive | 20.9 | 37.99999999999999 | 550.0 | 431 |
| 52 | RSI Perseus | Agni | B | Quantum Drive | 19.8 | 36.0 | 550.0 | 586 |
| 53 | RSI Perseus | Vesta | D | Quantum Drive | 19.8 | 36.0 | 550.0 | 479 |
| 54 | RSI Perseus | Kama | C | Quantum Drive | 19.8 | 36.0 | 550.0 | 532 |
| 55 | Anvil Carrack | Ranger | B | Quantum Drive | 20.9 | 39.0 | 535.9 | 506 |
| 56 | Anvil Carrack | Drifter | D | Quantum Drive | 20.9 | 39.0 | 535.9 | 414 |
| 57 | Anvil Carrack | Metis | C | Quantum Drive | 20.9 | 39.0 | 535.9 | 484 |
| 58 | Anvil Carrack | Wanderer | C | Quantum Drive | 20.9 | 39.0 | 535.9 | 460 |
| 59 | Anvil Carrack | Erebos | A | Quantum Drive | 20.9 | 39.0 | 535.9 | 629 |
| 60 | Anvil Carrack | Echo | D | Quantum Drive | 20.9 | 39.0 | 535.9 | 457 |
| 61 | Anvil Carrack | Fissure | C | Quantum Drive | 20.9 | 39.0 | 535.9 | 508 |
| 62 | Anvil Carrack | Tyche | B | Quantum Drive | 20.9 | 39.0 | 535.9 | 532 |
| 63 | Anvil Carrack | Impulse | B | Quantum Drive | 20.9 | 39.0 | 535.9 | 559 |
| 64 | Crusader A2 Hercules Starlifter | Ranger | B | Quantum Drive | 20.9 | 39.0 | 535.9 | 506 |
| 65 | Crusader A2 Hercules Starlifter | Drifter | D | Quantum Drive | 20.9 | 39.0 | 535.9 | 414 |
| 66 | Crusader A2 Hercules Starlifter | Metis | C | Quantum Drive | 20.9 | 39.0 | 535.9 | 484 |
| 67 | Crusader A2 Hercules Starlifter | Wanderer | C | Quantum Drive | 20.9 | 39.0 | 535.9 | 460 |
| 68 | Crusader A2 Hercules Starlifter | Erebos | A | Quantum Drive | 20.9 | 39.0 | 535.9 | 629 |
| 69 | Crusader A2 Hercules Starlifter | Echo | D | Quantum Drive | 20.9 | 39.0 | 535.9 | 457 |
| 70 | Crusader A2 Hercules Starlifter | Fissure | C | Quantum Drive | 20.9 | 39.0 | 535.9 | 508 |
| 71 | Crusader A2 Hercules Starlifter | Tyche | B | Quantum Drive | 20.9 | 39.0 | 535.9 | 532 |
| 72 | Crusader A2 Hercules Starlifter | Impulse | B | Quantum Drive | 20.9 | 39.0 | 535.9 | 559 |
| 73 | Crusader C2 Hercules Starlifter | Ranger | B | Quantum Drive | 20.9 | 39.0 | 535.9 | 506 |
| 74 | Crusader C2 Hercules Starlifter | Drifter | D | Quantum Drive | 20.9 | 39.0 | 535.9 | 414 |
| 75 | Crusader C2 Hercules Starlifter | Metis | C | Quantum Drive | 20.9 | 39.0 | 535.9 | 484 |
| 76 | Crusader C2 Hercules Starlifter | Wanderer | C | Quantum Drive | 20.9 | 39.0 | 535.9 | 460 |
| 77 | Crusader C2 Hercules Starlifter | Erebos | A | Quantum Drive | 20.9 | 39.0 | 535.9 | 629 |
| 78 | Crusader C2 Hercules Starlifter | Echo | D | Quantum Drive | 20.9 | 39.0 | 535.9 | 457 |
| 79 | Crusader C2 Hercules Starlifter | Fissure | C | Quantum Drive | 20.9 | 39.0 | 535.9 | 508 |
| 80 | Crusader C2 Hercules Starlifter | Tyche | B | Quantum Drive | 20.9 | 39.0 | 535.9 | 532 |
| 81 | Crusader C2 Hercules Starlifter | Impulse | B | Quantum Drive | 20.9 | 39.0 | 535.9 | 559 |
| 82 | Crusader M2 Hercules Starlifter | Ranger | B | Quantum Drive | 20.9 | 39.0 | 535.9 | 506 |
| 83 | Crusader M2 Hercules Starlifter | Drifter | D | Quantum Drive | 20.9 | 39.0 | 535.9 | 414 |
| 84 | Crusader M2 Hercules Starlifter | Metis | C | Quantum Drive | 20.9 | 39.0 | 535.9 | 484 |
| 85 | Crusader M2 Hercules Starlifter | Wanderer | C | Quantum Drive | 20.9 | 39.0 | 535.9 | 460 |
| 86 | Crusader M2 Hercules Starlifter | Erebos | A | Quantum Drive | 20.9 | 39.0 | 535.9 | 629 |
| 87 | Crusader M2 Hercules Starlifter | Echo | D | Quantum Drive | 20.9 | 39.0 | 535.9 | 457 |
| 88 | Crusader M2 Hercules Starlifter | Fissure | C | Quantum Drive | 20.9 | 39.0 | 535.9 | 508 |
| 89 | Crusader M2 Hercules Starlifter | Tyche | B | Quantum Drive | 20.9 | 39.0 | 535.9 | 532 |
| 90 | Crusader M2 Hercules Starlifter | Impulse | B | Quantum Drive | 20.9 | 39.0 | 535.9 | 559 |
| 91 | Drake Ironclad | Ranger | B | Quantum Drive | 20.9 | 39.0 | 535.9 | 506 |
| 92 | Drake Ironclad | Drifter | D | Quantum Drive | 20.9 | 39.0 | 535.9 | 414 |
| 93 | Drake Ironclad | Metis | C | Quantum Drive | 20.9 | 39.0 | 535.9 | 484 |
| 94 | Drake Ironclad | Wanderer | C | Quantum Drive | 20.9 | 39.0 | 535.9 | 460 |
| 95 | Drake Ironclad | Erebos | A | Quantum Drive | 20.9 | 39.0 | 535.9 | 629 |
| 96 | Drake Ironclad | Echo | D | Quantum Drive | 20.9 | 39.0 | 535.9 | 457 |
| 97 | Drake Ironclad | Fissure | C | Quantum Drive | 20.9 | 39.0 | 535.9 | 508 |
| 98 | Drake Ironclad | Tyche | B | Quantum Drive | 20.9 | 39.0 | 535.9 | 532 |
| 99 | Drake Ironclad | Impulse | B | Quantum Drive | 20.9 | 39.0 | 535.9 | 559 |
| 100 | Drake Ironclad Assault | Ranger | B | Quantum Drive | 20.9 | 39.0 | 535.9 | 506 |
| 101 | Drake Ironclad Assault | Drifter | D | Quantum Drive | 20.9 | 39.0 | 535.9 | 414 |
| 102 | Drake Ironclad Assault | Metis | C | Quantum Drive | 20.9 | 39.0 | 535.9 | 484 |
| 103 | Drake Ironclad Assault | Wanderer | C | Quantum Drive | 20.9 | 39.0 | 535.9 | 460 |
| 104 | Drake Ironclad Assault | Erebos | A | Quantum Drive | 20.9 | 39.0 | 535.9 | 629 |
| 105 | Drake Ironclad Assault | Echo | D | Quantum Drive | 20.9 | 39.0 | 535.9 | 457 |
| 106 | Drake Ironclad Assault | Fissure | C | Quantum Drive | 20.9 | 39.0 | 535.9 | 508 |
| 107 | Drake Ironclad Assault | Tyche | B | Quantum Drive | 20.9 | 39.0 | 535.9 | 532 |
| 108 | Drake Ironclad Assault | Impulse | B | Quantum Drive | 20.9 | 39.0 | 535.9 | 559 |
| 109 | Aegis Tiburon | Agni | B | Quantum Drive | 19 | 36.0 | 527.8 | 586 |
| 110 | Aegis Tiburon | Vesta | D | Quantum Drive | 19 | 36.0 | 527.8 | 479 |
| 111 | Aegis Tiburon | Kama | C | Quantum Drive | 19 | 36.0 | 527.8 | 532 |
| 112 | MISC Starfarer | Agni | B | Quantum Drive | 19 | 36.0 | 527.8 | 586 |
| 113 | MISC Starfarer | Vesta | D | Quantum Drive | 19 | 36.0 | 527.8 | 479 |
| 114 | MISC Starfarer | Kama ★ | C | Quantum Drive | 19 | 36.0 | 527.8 | 532 |
| 115 | MISC Starfarer Gemini | Agni | B | Quantum Drive | 19 | 36.0 | 527.8 | 586 |
| 116 | MISC Starfarer Gemini | Vesta | D | Quantum Drive | 19 | 36.0 | 527.8 | 479 |
| 117 | MISC Starfarer Gemini | Kama | C | Quantum Drive | 19 | 36.0 | 527.8 | 532 |
| 118 | Drake Caterpillar | Agni | B | Quantum Drive | 18.8 | 36.0 | 522.2 | 586 |
| 119 | Drake Caterpillar | Vesta | D | Quantum Drive | 18.8 | 36.0 | 522.2 | 479 |
| 120 | Drake Caterpillar | Kama | C | Quantum Drive | 18.8 | 36.0 | 522.2 | 532 |
| 121 | RSI Perseus | Pontes ★ | C | Quantum Drive | 19.8 | 37.99999999999999 | 521.1 | 392 |
| 122 | RSI Perseus | TS-2 | A | Quantum Drive | 19.8 | 37.99999999999999 | 521.1 | 510 |
| 123 | RSI Perseus | Balandin | B | Quantum Drive | 19.8 | 37.99999999999999 | 521.1 | 431 |
| 124 | RSI Perseus | Ranger | B | Quantum Drive | 19.8 | 39.0 | 507.7 | 506 |
| 125 | RSI Perseus | Drifter | D | Quantum Drive | 19.8 | 39.0 | 507.7 | 414 |
| 126 | RSI Perseus | Metis | C | Quantum Drive | 19.8 | 39.0 | 507.7 | 484 |
| 127 | RSI Perseus | Wanderer | C | Quantum Drive | 19.8 | 39.0 | 507.7 | 460 |
| 128 | RSI Perseus | Erebos | A | Quantum Drive | 19.8 | 39.0 | 507.7 | 629 |
| 129 | RSI Perseus | Echo | D | Quantum Drive | 19.8 | 39.0 | 507.7 | 457 |
| 130 | RSI Perseus | Fissure | C | Quantum Drive | 19.8 | 39.0 | 507.7 | 508 |
| 131 | RSI Perseus | Tyche | B | Quantum Drive | 19.8 | 39.0 | 507.7 | 532 |
| 132 | RSI Perseus | Impulse | B | Quantum Drive | 19.8 | 39.0 | 507.7 | 559 |
| 133 | Aegis Tiburon | Pontes ★ | C | Quantum Drive | 19 | 37.99999999999999 | 500.0 | 392 |
| 134 | Aegis Tiburon | TS-2 | A | Quantum Drive | 19 | 37.99999999999999 | 500.0 | 510 |
| 135 | Aegis Tiburon | Balandin | B | Quantum Drive | 19 | 37.99999999999999 | 500.0 | 431 |
| 136 | MISC Starfarer | Pontes | C | Quantum Drive | 19 | 37.99999999999999 | 500.0 | 392 |
| 137 | MISC Starfarer | TS-2 | A | Quantum Drive | 19 | 37.99999999999999 | 500.0 | 510 |
| 138 | MISC Starfarer | Balandin | B | Quantum Drive | 19 | 37.99999999999999 | 500.0 | 431 |
| 139 | MISC Starfarer Gemini | Pontes ★ | C | Quantum Drive | 19 | 37.99999999999999 | 500.0 | 392 |
| 140 | MISC Starfarer Gemini | TS-2 | A | Quantum Drive | 19 | 37.99999999999999 | 500.0 | 510 |
| 141 | MISC Starfarer Gemini | Balandin | B | Quantum Drive | 19 | 37.99999999999999 | 500.0 | 431 |
| 142 | Drake Caterpillar | Pontes ★ | C | Quantum Drive | 18.8 | 37.99999999999999 | 494.7 | 392 |
| 143 | Drake Caterpillar | TS-2 | A | Quantum Drive | 18.8 | 37.99999999999999 | 494.7 | 510 |
| 144 | Drake Caterpillar | Balandin | B | Quantum Drive | 18.8 | 37.99999999999999 | 494.7 | 431 |
| 145 | Aegis Tiburon | Ranger | B | Quantum Drive | 19 | 39.0 | 487.2 | 506 |
| 146 | Aegis Tiburon | Drifter | D | Quantum Drive | 19 | 39.0 | 487.2 | 414 |
| 147 | Aegis Tiburon | Metis | C | Quantum Drive | 19 | 39.0 | 487.2 | 484 |
| 148 | Aegis Tiburon | Wanderer | C | Quantum Drive | 19 | 39.0 | 487.2 | 460 |
| 149 | Aegis Tiburon | Erebos | A | Quantum Drive | 19 | 39.0 | 487.2 | 629 |
| 150 | Aegis Tiburon | Echo | D | Quantum Drive | 19 | 39.0 | 487.2 | 457 |
| 151 | Aegis Tiburon | Fissure | C | Quantum Drive | 19 | 39.0 | 487.2 | 508 |
| 152 | Aegis Tiburon | Tyche | B | Quantum Drive | 19 | 39.0 | 487.2 | 532 |
| 153 | Aegis Tiburon | Impulse | B | Quantum Drive | 19 | 39.0 | 487.2 | 559 |
| 154 | MISC Starfarer | Ranger | B | Quantum Drive | 19 | 39.0 | 487.2 | 506 |
| 155 | MISC Starfarer | Drifter | D | Quantum Drive | 19 | 39.0 | 487.2 | 414 |
| 156 | MISC Starfarer | Metis | C | Quantum Drive | 19 | 39.0 | 487.2 | 484 |
| 157 | MISC Starfarer | Wanderer | C | Quantum Drive | 19 | 39.0 | 487.2 | 460 |
| 158 | MISC Starfarer | Erebos | A | Quantum Drive | 19 | 39.0 | 487.2 | 629 |
| 159 | MISC Starfarer | Echo | D | Quantum Drive | 19 | 39.0 | 487.2 | 457 |
| 160 | MISC Starfarer | Fissure | C | Quantum Drive | 19 | 39.0 | 487.2 | 508 |
| 161 | MISC Starfarer | Tyche | B | Quantum Drive | 19 | 39.0 | 487.2 | 532 |
| 162 | MISC Starfarer | Impulse | B | Quantum Drive | 19 | 39.0 | 487.2 | 559 |
| 163 | MISC Starfarer Gemini | Ranger | B | Quantum Drive | 19 | 39.0 | 487.2 | 506 |
| 164 | MISC Starfarer Gemini | Drifter | D | Quantum Drive | 19 | 39.0 | 487.2 | 414 |
| 165 | MISC Starfarer Gemini | Metis | C | Quantum Drive | 19 | 39.0 | 487.2 | 484 |
| 166 | MISC Starfarer Gemini | Wanderer | C | Quantum Drive | 19 | 39.0 | 487.2 | 460 |
| 167 | MISC Starfarer Gemini | Erebos | A | Quantum Drive | 19 | 39.0 | 487.2 | 629 |
| 168 | MISC Starfarer Gemini | Echo | D | Quantum Drive | 19 | 39.0 | 487.2 | 457 |
| 169 | MISC Starfarer Gemini | Fissure | C | Quantum Drive | 19 | 39.0 | 487.2 | 508 |
| 170 | MISC Starfarer Gemini | Tyche | B | Quantum Drive | 19 | 39.0 | 487.2 | 532 |
| 171 | MISC Starfarer Gemini | Impulse | B | Quantum Drive | 19 | 39.0 | 487.2 | 559 |
| 172 | Drake Caterpillar | Ranger | B | Quantum Drive | 18.8 | 39.0 | 482.1 | 506 |
| 173 | Drake Caterpillar | Drifter | D | Quantum Drive | 18.8 | 39.0 | 482.1 | 414 |
| 174 | Drake Caterpillar | Metis | C | Quantum Drive | 18.8 | 39.0 | 482.1 | 484 |
| 175 | Drake Caterpillar | Wanderer | C | Quantum Drive | 18.8 | 39.0 | 482.1 | 460 |
| 176 | Drake Caterpillar | Erebos | A | Quantum Drive | 18.8 | 39.0 | 482.1 | 629 |
| 177 | Drake Caterpillar | Echo | D | Quantum Drive | 18.8 | 39.0 | 482.1 | 457 |
| 178 | Drake Caterpillar | Fissure | C | Quantum Drive | 18.8 | 39.0 | 482.1 | 508 |
| 179 | Drake Caterpillar | Tyche | B | Quantum Drive | 18.8 | 39.0 | 482.1 | 532 |
| 180 | Drake Caterpillar | Impulse | B | Quantum Drive | 18.8 | 39.0 | 482.1 | 559 |

## Quantum drive size 4 (1 ships, 2 combinations)

| # | Ship | Quantum drive | Grade | Class | Tank SCU | mSCU/Gm | Range Gm | Speed Mm/s |
|--|--|--|--|--|--|--|--|--|
| 1 | Origin 890 Jump | Frontline | A | Quantum Drive | 33.1 | 53.0 | 624.5 | 974 |
| 2 | Origin 890 Jump | Allegro ★ | A | Quantum Drive | 33.1 | 54.99999999999999 | 601.8 | 1263 |
