# Star Citizen 4.10.3-LIVE – Quantum range per ship × quantum drive

Formula: **range (Gm) = QT tank (SCU) × 1,000 / QuantumFuel consumption (mSCU/Gm)**, using the `ItemResourceDeltaConsumption` QuantumFuel value in the Travelling state. Only drives of matching size are combined. Ships require a cached UEX purchase price, except for the Gatac Railen. Size and tank come from the stock loadout. ★ = stock drive.

Sources: local ship and drive records from the Star Citizen Wiki API or `database.json`; the API resource network and database imports provide the QuantumFuel consumption rate. Placeholder drives and the Mauler drive are excluded.

When neither source provides the raw QuantumFuel value, `quantum_fuel_requirement` is converted to mSCU/Gm as a compatibility fallback.


## Quantum drive size 1 (69 ships, 1380 combinations)

| # | Ship | Quantum drive | Grade | Class | Tank SCU | mSCU/Gm | Range Gm | Speed Mm/s |
|--|--|--|--|--|--|--|--|--|
| 1 | Anvil Terrapin | Spectre | A | Quantum Drive | 1.6 | 4 | 400.0 | 218 |
| 2 | Anvil Terrapin | Zephyr | B | Quantum Drive | 1.6 | 4 | 400.0 | 184 |
| 3 | Anvil Terrapin | Drift | C | Quantum Drive | 1.6 | 4 | 400.0 | 167 |
| 4 | Anvil Terrapin Medic | Spectre | A | Quantum Drive | 1.4 | 4 | 350.0 | 218 |
| 5 | Anvil Terrapin Medic | Zephyr | B | Quantum Drive | 1.4 | 4 | 350.0 | 184 |
| 6 | Anvil Terrapin Medic | Drift | C | Quantum Drive | 1.4 | 4 | 350.0 | 167 |
| 7 | Anvil Terrapin | Eos ★ | C | Quantum Drive | 1.6 | 5 | 320.0 | 199 |
| 8 | Anvil Terrapin | Voyage | B | Quantum Drive | 1.6 | 5 | 320.0 | 208 |
| 9 | Anvil Terrapin | Expedition | C | Quantum Drive | 1.6 | 5 | 320.0 | 189 |
| 10 | Anvil Terrapin | Burst | B | Quantum Drive | 1.6 | 5 | 320.0 | 230 |
| 11 | Anvil Terrapin | Rush | C | Quantum Drive | 1.6 | 5 | 320.0 | 209 |
| 12 | Anvil Terrapin | Flood | D | Quantum Drive | 1.6 | 5 | 320.0 | 188 |
| 13 | Anvil Terrapin | Atlas | A | Quantum Drive | 1.6 | 5 | 320.0 | 259 |
| 14 | Anvil Terrapin | Siren | B | Quantum Drive | 1.6 | 5 | 320.0 | 178 |
| 15 | Anvil Terrapin | VK-00 | A | Quantum Drive | 1.6 | 5 | 320.0 | 210 |
| 16 | Anvil Terrapin | Hyperion | B | Quantum Drive | 1.6 | 5 | 320.0 | 219 |
| 17 | Anvil Terrapin | Beacon | C | Quantum Drive | 1.6 | 5 | 320.0 | 161 |
| 18 | Anvil Terrapin | FoxFire | B | Quantum Drive | 1.6 | 5 | 320.0 | 263 |
| 19 | Anvil Terrapin | Colossus | B | Quantum Drive | 1.6 | 5 | 320.0 | 241 |
| 20 | Anvil Terrapin | Vulcan | D | Quantum Drive | 1.6 | 5 | 320.0 | 197 |
| 21 | Anvil Terrapin | LightFire | C | Quantum Drive | 1.6 | 5 | 320.0 | 239 |
| 22 | Anvil Terrapin | Wayfare | D | Quantum Drive | 1.6 | 5 | 320.0 | 170 |
| 23 | Anvil Terrapin | Goliath | C | Quantum Drive | 1.6 | 5 | 320.0 | 219 |
| 24 | MISC Hull A | Spectre | A | Quantum Drive | 1.2 | 4 | 300.0 | 218 |
| 25 | MISC Hull A | Zephyr | B | Quantum Drive | 1.2 | 4 | 300.0 | 184 |
| 26 | MISC Hull A | Drift | C | Quantum Drive | 1.2 | 4 | 300.0 | 167 |
| 27 | Anvil Terrapin Medic | Eos ★ | C | Quantum Drive | 1.4 | 5 | 280.0 | 199 |
| 28 | Anvil Terrapin Medic | Voyage | B | Quantum Drive | 1.4 | 5 | 280.0 | 208 |
| 29 | Anvil Terrapin Medic | Expedition | C | Quantum Drive | 1.4 | 5 | 280.0 | 189 |
| 30 | Anvil Terrapin Medic | Burst | B | Quantum Drive | 1.4 | 5 | 280.0 | 230 |
| 31 | Anvil Terrapin Medic | Rush | C | Quantum Drive | 1.4 | 5 | 280.0 | 209 |
| 32 | Anvil Terrapin Medic | Flood | D | Quantum Drive | 1.4 | 5 | 280.0 | 188 |
| 33 | Anvil Terrapin Medic | Atlas | A | Quantum Drive | 1.4 | 5 | 280.0 | 259 |
| 34 | Anvil Terrapin Medic | Siren | B | Quantum Drive | 1.4 | 5 | 280.0 | 178 |
| 35 | Anvil Terrapin Medic | VK-00 | A | Quantum Drive | 1.4 | 5 | 280.0 | 210 |
| 36 | Anvil Terrapin Medic | Hyperion | B | Quantum Drive | 1.4 | 5 | 280.0 | 219 |
| 37 | Anvil Terrapin Medic | Beacon | C | Quantum Drive | 1.4 | 5 | 280.0 | 161 |
| 38 | Anvil Terrapin Medic | FoxFire | B | Quantum Drive | 1.4 | 5 | 280.0 | 263 |
| 39 | Anvil Terrapin Medic | Colossus | B | Quantum Drive | 1.4 | 5 | 280.0 | 241 |
| 40 | Anvil Terrapin Medic | Vulcan | D | Quantum Drive | 1.4 | 5 | 280.0 | 197 |
| 41 | Anvil Terrapin Medic | LightFire | C | Quantum Drive | 1.4 | 5 | 280.0 | 239 |
| 42 | Anvil Terrapin Medic | Wayfare | D | Quantum Drive | 1.4 | 5 | 280.0 | 170 |
| 43 | Anvil Terrapin Medic | Goliath | C | Quantum Drive | 1.4 | 5 | 280.0 | 219 |
| 44 | Anvil Gladiator | Spectre | A | Quantum Drive | 1.1 | 4 | 275.0 | 218 |
| 45 | Anvil Gladiator | Zephyr | B | Quantum Drive | 1.1 | 4 | 275.0 | 184 |
| 46 | Anvil Gladiator | Drift | C | Quantum Drive | 1.1 | 4 | 275.0 | 167 |
| 47 | Banu Defender | Spectre | A | Quantum Drive | 1.1 | 4 | 275.0 | 218 |
| 48 | Banu Defender | Zephyr | B | Quantum Drive | 1.1 | 4 | 275.0 | 184 |
| 49 | Banu Defender | Drift | C | Quantum Drive | 1.1 | 4 | 275.0 | 167 |
| 50 | Drake Golem OX | Spectre | A | Quantum Drive | 1.1 | 4 | 275.0 | 218 |
| 51 | Drake Golem OX | Zephyr | B | Quantum Drive | 1.1 | 4 | 275.0 | 184 |
| 52 | Drake Golem OX | Drift | C | Quantum Drive | 1.1 | 4 | 275.0 | 167 |
| 53 | C.O. Nomad | Spectre | A | Quantum Drive | 1.0 | 4 | 250.0 | 218 |
| 54 | C.O. Nomad | Zephyr | B | Quantum Drive | 1.0 | 4 | 250.0 | 184 |
| 55 | C.O. Nomad | Drift | C | Quantum Drive | 1.0 | 4 | 250.0 | 167 |
| 56 | Drake Clipper | Spectre | A | Quantum Drive | 1.0 | 4 | 250.0 | 218 |
| 57 | Drake Clipper | Zephyr | B | Quantum Drive | 1.0 | 4 | 250.0 | 184 |
| 58 | Drake Clipper | Drift | C | Quantum Drive | 1.0 | 4 | 250.0 | 167 |
| 59 | Drake Golem | Spectre | A | Quantum Drive | 1.0 | 4 | 250.0 | 218 |
| 60 | Drake Golem | Zephyr | B | Quantum Drive | 1.0 | 4 | 250.0 | 184 |
| 61 | Drake Golem | Drift | C | Quantum Drive | 1.0 | 4 | 250.0 | 167 |
| 62 | Drake Herald | Spectre | A | Quantum Drive | 1.0 | 4 | 250.0 | 218 |
| 63 | Drake Herald | Zephyr | B | Quantum Drive | 1.0 | 4 | 250.0 | 184 |
| 64 | Drake Herald | Drift | C | Quantum Drive | 1.0 | 4 | 250.0 | 167 |
| 65 | MISC Starlite | Spectre | A | Quantum Drive | 1.0 | 4 | 250.0 | 218 |
| 66 | MISC Starlite | Zephyr | B | Quantum Drive | 1.0 | 4 | 250.0 | 184 |
| 67 | MISC Starlite | Drift | C | Quantum Drive | 1.0 | 4 | 250.0 | 167 |
| 68 | MISC Hull A | Eos | C | Quantum Drive | 1.2 | 5 | 240.0 | 199 |
| 69 | MISC Hull A | Voyage | B | Quantum Drive | 1.2 | 5 | 240.0 | 208 |
| 70 | MISC Hull A | Expedition | C | Quantum Drive | 1.2 | 5 | 240.0 | 189 |
| 71 | MISC Hull A | Burst | B | Quantum Drive | 1.2 | 5 | 240.0 | 230 |
| 72 | MISC Hull A | Rush | C | Quantum Drive | 1.2 | 5 | 240.0 | 209 |
| 73 | MISC Hull A | Flood | D | Quantum Drive | 1.2 | 5 | 240.0 | 188 |
| 74 | MISC Hull A | Atlas | A | Quantum Drive | 1.2 | 5 | 240.0 | 259 |
| 75 | MISC Hull A | Siren | B | Quantum Drive | 1.2 | 5 | 240.0 | 178 |
| 76 | MISC Hull A | VK-00 | A | Quantum Drive | 1.2 | 5 | 240.0 | 210 |
| 77 | MISC Hull A | Hyperion | B | Quantum Drive | 1.2 | 5 | 240.0 | 219 |
| 78 | MISC Hull A | Beacon | C | Quantum Drive | 1.2 | 5 | 240.0 | 161 |
| 79 | MISC Hull A | FoxFire | B | Quantum Drive | 1.2 | 5 | 240.0 | 263 |
| 80 | MISC Hull A | Colossus | B | Quantum Drive | 1.2 | 5 | 240.0 | 241 |
| 81 | MISC Hull A | Vulcan | D | Quantum Drive | 1.2 | 5 | 240.0 | 197 |
| 82 | MISC Hull A | LightFire | C | Quantum Drive | 1.2 | 5 | 240.0 | 239 |
| 83 | MISC Hull A | Wayfare | D | Quantum Drive | 1.2 | 5 | 240.0 | 170 |
| 84 | MISC Hull A | Goliath ★ | C | Quantum Drive | 1.2 | 5 | 240.0 | 219 |
| 85 | Aegis Eclipse | Spectre | A | Quantum Drive | 0.9 | 4 | 225.0 | 218 |
| 86 | Aegis Eclipse | Zephyr | B | Quantum Drive | 0.9 | 4 | 225.0 | 184 |
| 87 | Aegis Eclipse | Drift ★ | C | Quantum Drive | 0.9 | 4 | 225.0 | 167 |
| 88 | Aegis Sabre | Spectre | A | Quantum Drive | 0.9 | 4 | 225.0 | 218 |
| 89 | Aegis Sabre | Zephyr | B | Quantum Drive | 0.9 | 4 | 225.0 | 184 |
| 90 | Aegis Sabre | Drift ★ | C | Quantum Drive | 0.9 | 4 | 225.0 | 167 |
| 91 | Aegis Sabre Comet | Spectre | A | Quantum Drive | 0.9 | 4 | 225.0 | 218 |
| 92 | Aegis Sabre Comet | Zephyr | B | Quantum Drive | 0.9 | 4 | 225.0 | 184 |
| 93 | Aegis Sabre Comet | Drift ★ | C | Quantum Drive | 0.9 | 4 | 225.0 | 167 |
| 94 | Aegis Sabre Firebird | Spectre | A | Quantum Drive | 0.9 | 4 | 225.0 | 218 |
| 95 | Aegis Sabre Firebird | Zephyr | B | Quantum Drive | 0.9 | 4 | 225.0 | 184 |
| 96 | Aegis Sabre Firebird | Drift ★ | C | Quantum Drive | 0.9 | 4 | 225.0 | 167 |
| 97 | Aegis Sabre Peregrine | Spectre | A | Quantum Drive | 0.9 | 4 | 225.0 | 218 |
| 98 | Aegis Sabre Peregrine | Zephyr | B | Quantum Drive | 0.9 | 4 | 225.0 | 184 |
| 99 | Aegis Sabre Peregrine | Drift ★ | C | Quantum Drive | 0.9 | 4 | 225.0 | 167 |
| 100 | Anvil C8 Pisces | Spectre | A | Quantum Drive | 0.9 | 4 | 225.0 | 218 |
| 101 | Anvil C8 Pisces | Zephyr | B | Quantum Drive | 0.9 | 4 | 225.0 | 184 |
| 102 | Anvil C8 Pisces | Drift | C | Quantum Drive | 0.9 | 4 | 225.0 | 167 |
| 103 | Anvil C8R Pisces Rescue | Spectre | A | Quantum Drive | 0.9 | 4 | 225.0 | 218 |
| 104 | Anvil C8R Pisces Rescue | Zephyr | B | Quantum Drive | 0.9 | 4 | 225.0 | 184 |
| 105 | Anvil C8R Pisces Rescue | Drift | C | Quantum Drive | 0.9 | 4 | 225.0 | 167 |
| 106 | Anvil C8X Pisces Expedition | Spectre | A | Quantum Drive | 0.9 | 4 | 225.0 | 218 |
| 107 | Anvil C8X Pisces Expedition | Zephyr | B | Quantum Drive | 0.9 | 4 | 225.0 | 184 |
| 108 | Anvil C8X Pisces Expedition | Drift | C | Quantum Drive | 0.9 | 4 | 225.0 | 167 |
| 109 | Anvil F7C Hornet Mk II | Spectre | A | Quantum Drive | 0.9 | 4 | 225.0 | 218 |
| 110 | Anvil F7C Hornet Mk II | Zephyr | B | Quantum Drive | 0.9 | 4 | 225.0 | 184 |
| 111 | Anvil F7C Hornet Mk II | Drift | C | Quantum Drive | 0.9 | 4 | 225.0 | 167 |
| 112 | Anvil F7C-R Hornet Tracker Mk II | Spectre | A | Quantum Drive | 0.9 | 4 | 225.0 | 218 |
| 113 | Anvil F7C-R Hornet Tracker Mk II | Zephyr | B | Quantum Drive | 0.9 | 4 | 225.0 | 184 |
| 114 | Anvil F7C-R Hornet Tracker Mk II | Drift | C | Quantum Drive | 0.9 | 4 | 225.0 | 167 |
| 115 | Anvil F7C-S Hornet Ghost Mk II | Spectre | A | Quantum Drive | 0.9 | 4 | 225.0 | 218 |
| 116 | Anvil F7C-S Hornet Ghost Mk II | Zephyr | B | Quantum Drive | 0.9 | 4 | 225.0 | 184 |
| 117 | Anvil F7C-S Hornet Ghost Mk II | Drift ★ | C | Quantum Drive | 0.9 | 4 | 225.0 | 167 |
| 118 | Anvil Hurricane | Spectre | A | Quantum Drive | 0.9 | 4 | 225.0 | 218 |
| 119 | Anvil Hurricane | Zephyr | B | Quantum Drive | 0.9 | 4 | 225.0 | 184 |
| 120 | Anvil Hurricane | Drift | C | Quantum Drive | 0.9 | 4 | 225.0 | 167 |
| 121 | Aopoa San'tok.yāi | Spectre | A | Quantum Drive | 0.9 | 4 | 225.0 | 218 |
| 122 | Aopoa San'tok.yāi | Zephyr | B | Quantum Drive | 0.9 | 4 | 225.0 | 184 |
| 123 | Aopoa San'tok.yāi | Drift | C | Quantum Drive | 0.9 | 4 | 225.0 | 167 |
| 124 | Drake Vulture | Spectre | A | Quantum Drive | 0.9 | 4 | 225.0 | 218 |
| 125 | Drake Vulture | Zephyr | B | Quantum Drive | 0.9 | 4 | 225.0 | 184 |
| 126 | Drake Vulture | Drift | C | Quantum Drive | 0.9 | 4 | 225.0 | 167 |
| 127 | MISC Fortune | Spectre | A | Quantum Drive | 0.9 | 4 | 225.0 | 218 |
| 128 | MISC Fortune | Zephyr | B | Quantum Drive | 0.9 | 4 | 225.0 | 184 |
| 129 | MISC Fortune | Drift | C | Quantum Drive | 0.9 | 4 | 225.0 | 167 |
| 130 | MISC Prospector | Spectre | A | Quantum Drive | 0.9 | 4 | 225.0 | 218 |
| 131 | MISC Prospector | Zephyr | B | Quantum Drive | 0.9 | 4 | 225.0 | 184 |
| 132 | MISC Prospector | Drift | C | Quantum Drive | 0.9 | 4 | 225.0 | 167 |
| 133 | Origin 100i | Spectre | A | Quantum Drive | 0.9 | 4 | 225.0 | 218 |
| 134 | Origin 100i | Zephyr | B | Quantum Drive | 0.9 | 4 | 225.0 | 184 |
| 135 | Origin 100i | Drift | C | Quantum Drive | 0.9 | 4 | 225.0 | 167 |
| 136 | Origin 125a | Spectre | A | Quantum Drive | 0.9 | 4 | 225.0 | 218 |
| 137 | Origin 125a | Zephyr | B | Quantum Drive | 0.9 | 4 | 225.0 | 184 |
| 138 | Origin 125a | Drift | C | Quantum Drive | 0.9 | 4 | 225.0 | 167 |
| 139 | Origin 135c | Spectre | A | Quantum Drive | 0.9 | 4 | 225.0 | 218 |
| 140 | Origin 135c | Zephyr | B | Quantum Drive | 0.9 | 4 | 225.0 | 184 |
| 141 | Origin 135c | Drift | C | Quantum Drive | 0.9 | 4 | 225.0 | 167 |
| 142 | Origin 315p | Spectre | A | Quantum Drive | 0.9 | 4 | 225.0 | 218 |
| 143 | Origin 315p | Zephyr | B | Quantum Drive | 0.9 | 4 | 225.0 | 184 |
| 144 | Origin 315p | Drift | C | Quantum Drive | 0.9 | 4 | 225.0 | 167 |
| 145 | RSI Aurora Mk II | Spectre | A | Quantum Drive | 0.9 | 4 | 225.0 | 218 |
| 146 | RSI Aurora Mk II | Zephyr | B | Quantum Drive | 0.9 | 4 | 225.0 | 184 |
| 147 | RSI Aurora Mk II | Drift | C | Quantum Drive | 0.9 | 4 | 225.0 | 167 |
| 148 | RSI Mantis | Spectre | A | Quantum Drive | 0.9 | 4 | 225.0 | 218 |
| 149 | RSI Mantis | Zephyr | B | Quantum Drive | 0.9 | 4 | 225.0 | 184 |
| 150 | RSI Mantis | Drift | C | Quantum Drive | 0.9 | 4 | 225.0 | 167 |
| 151 | RSI Meteor | Spectre | A | Quantum Drive | 0.9 | 4 | 225.0 | 218 |
| 152 | RSI Meteor | Zephyr | B | Quantum Drive | 0.9 | 4 | 225.0 | 184 |
| 153 | RSI Meteor | Drift | C | Quantum Drive | 0.9 | 4 | 225.0 | 167 |
| 154 | RSI Scorpius | Spectre | A | Quantum Drive | 0.9 | 4 | 225.0 | 218 |
| 155 | RSI Scorpius | Zephyr | B | Quantum Drive | 0.9 | 4 | 225.0 | 184 |
| 156 | RSI Scorpius | Drift | C | Quantum Drive | 0.9 | 4 | 225.0 | 167 |
| 157 | RSI Scorpius Antares | Spectre | A | Quantum Drive | 0.9 | 4 | 225.0 | 218 |
| 158 | RSI Scorpius Antares | Zephyr | B | Quantum Drive | 0.9 | 4 | 225.0 | 184 |
| 159 | RSI Scorpius Antares | Drift | C | Quantum Drive | 0.9 | 4 | 225.0 | 167 |
| 160 | Anvil Gladiator | Eos | C | Quantum Drive | 1.1 | 5 | 220.0 | 199 |
| 161 | Anvil Gladiator | Voyage | B | Quantum Drive | 1.1 | 5 | 220.0 | 208 |
| 162 | Anvil Gladiator | Expedition | C | Quantum Drive | 1.1 | 5 | 220.0 | 189 |
| 163 | Anvil Gladiator | Burst | B | Quantum Drive | 1.1 | 5 | 220.0 | 230 |
| 164 | Anvil Gladiator | Rush | C | Quantum Drive | 1.1 | 5 | 220.0 | 209 |
| 165 | Anvil Gladiator | Flood | D | Quantum Drive | 1.1 | 5 | 220.0 | 188 |
| 166 | Anvil Gladiator | Atlas | A | Quantum Drive | 1.1 | 5 | 220.0 | 259 |
| 167 | Anvil Gladiator | Siren | B | Quantum Drive | 1.1 | 5 | 220.0 | 178 |
| 168 | Anvil Gladiator | VK-00 | A | Quantum Drive | 1.1 | 5 | 220.0 | 210 |
| 169 | Anvil Gladiator | Hyperion | B | Quantum Drive | 1.1 | 5 | 220.0 | 219 |
| 170 | Anvil Gladiator | Beacon ★ | C | Quantum Drive | 1.1 | 5 | 220.0 | 161 |
| 171 | Anvil Gladiator | FoxFire | B | Quantum Drive | 1.1 | 5 | 220.0 | 263 |
| 172 | Anvil Gladiator | Colossus | B | Quantum Drive | 1.1 | 5 | 220.0 | 241 |
| 173 | Anvil Gladiator | Vulcan | D | Quantum Drive | 1.1 | 5 | 220.0 | 197 |
| 174 | Anvil Gladiator | LightFire | C | Quantum Drive | 1.1 | 5 | 220.0 | 239 |
| 175 | Anvil Gladiator | Wayfare | D | Quantum Drive | 1.1 | 5 | 220.0 | 170 |
| 176 | Anvil Gladiator | Goliath | C | Quantum Drive | 1.1 | 5 | 220.0 | 219 |
| 177 | Banu Defender | Eos | C | Quantum Drive | 1.1 | 5 | 220.0 | 199 |
| 178 | Banu Defender | Voyage | B | Quantum Drive | 1.1 | 5 | 220.0 | 208 |
| 179 | Banu Defender | Expedition | C | Quantum Drive | 1.1 | 5 | 220.0 | 189 |
| 180 | Banu Defender | Burst | B | Quantum Drive | 1.1 | 5 | 220.0 | 230 |
| 181 | Banu Defender | Rush | C | Quantum Drive | 1.1 | 5 | 220.0 | 209 |
| 182 | Banu Defender | Flood | D | Quantum Drive | 1.1 | 5 | 220.0 | 188 |
| 183 | Banu Defender | Atlas | A | Quantum Drive | 1.1 | 5 | 220.0 | 259 |
| 184 | Banu Defender | Siren | B | Quantum Drive | 1.1 | 5 | 220.0 | 178 |
| 185 | Banu Defender | VK-00 | A | Quantum Drive | 1.1 | 5 | 220.0 | 210 |
| 186 | Banu Defender | Hyperion | B | Quantum Drive | 1.1 | 5 | 220.0 | 219 |
| 187 | Banu Defender | Beacon ★ | C | Quantum Drive | 1.1 | 5 | 220.0 | 161 |
| 188 | Banu Defender | FoxFire | B | Quantum Drive | 1.1 | 5 | 220.0 | 263 |
| 189 | Banu Defender | Colossus | B | Quantum Drive | 1.1 | 5 | 220.0 | 241 |
| 190 | Banu Defender | Vulcan | D | Quantum Drive | 1.1 | 5 | 220.0 | 197 |
| 191 | Banu Defender | LightFire | C | Quantum Drive | 1.1 | 5 | 220.0 | 239 |
| 192 | Banu Defender | Wayfare | D | Quantum Drive | 1.1 | 5 | 220.0 | 170 |
| 193 | Banu Defender | Goliath | C | Quantum Drive | 1.1 | 5 | 220.0 | 219 |
| 194 | Drake Golem OX | Eos | C | Quantum Drive | 1.1 | 5 | 220.0 | 199 |
| 195 | Drake Golem OX | Voyage | B | Quantum Drive | 1.1 | 5 | 220.0 | 208 |
| 196 | Drake Golem OX | Expedition | C | Quantum Drive | 1.1 | 5 | 220.0 | 189 |
| 197 | Drake Golem OX | Burst | B | Quantum Drive | 1.1 | 5 | 220.0 | 230 |
| 198 | Drake Golem OX | Rush | C | Quantum Drive | 1.1 | 5 | 220.0 | 209 |
| 199 | Drake Golem OX | Flood | D | Quantum Drive | 1.1 | 5 | 220.0 | 188 |
| 200 | Drake Golem OX | Atlas | A | Quantum Drive | 1.1 | 5 | 220.0 | 259 |
| 201 | Drake Golem OX | Siren | B | Quantum Drive | 1.1 | 5 | 220.0 | 178 |
| 202 | Drake Golem OX | VK-00 | A | Quantum Drive | 1.1 | 5 | 220.0 | 210 |
| 203 | Drake Golem OX | Hyperion | B | Quantum Drive | 1.1 | 5 | 220.0 | 219 |
| 204 | Drake Golem OX | Beacon | C | Quantum Drive | 1.1 | 5 | 220.0 | 161 |
| 205 | Drake Golem OX | FoxFire | B | Quantum Drive | 1.1 | 5 | 220.0 | 263 |
| 206 | Drake Golem OX | Colossus | B | Quantum Drive | 1.1 | 5 | 220.0 | 241 |
| 207 | Drake Golem OX | Vulcan | D | Quantum Drive | 1.1 | 5 | 220.0 | 197 |
| 208 | Drake Golem OX | LightFire | C | Quantum Drive | 1.1 | 5 | 220.0 | 239 |
| 209 | Drake Golem OX | Wayfare | D | Quantum Drive | 1.1 | 5 | 220.0 | 170 |
| 210 | Drake Golem OX | Goliath ★ | C | Quantum Drive | 1.1 | 5 | 220.0 | 219 |
| 211 | C.O. Nomad | Eos | C | Quantum Drive | 1.0 | 5 | 200.0 | 199 |
| 212 | C.O. Nomad | Voyage | B | Quantum Drive | 1.0 | 5 | 200.0 | 208 |
| 213 | C.O. Nomad | Expedition ★ | C | Quantum Drive | 1.0 | 5 | 200.0 | 189 |
| 214 | C.O. Nomad | Burst | B | Quantum Drive | 1.0 | 5 | 200.0 | 230 |
| 215 | C.O. Nomad | Rush | C | Quantum Drive | 1.0 | 5 | 200.0 | 209 |
| 216 | C.O. Nomad | Flood | D | Quantum Drive | 1.0 | 5 | 200.0 | 188 |
| 217 | C.O. Nomad | Atlas | A | Quantum Drive | 1.0 | 5 | 200.0 | 259 |
| 218 | C.O. Nomad | Siren | B | Quantum Drive | 1.0 | 5 | 200.0 | 178 |
| 219 | C.O. Nomad | VK-00 | A | Quantum Drive | 1.0 | 5 | 200.0 | 210 |
| 220 | C.O. Nomad | Hyperion | B | Quantum Drive | 1.0 | 5 | 200.0 | 219 |
| 221 | C.O. Nomad | Beacon | C | Quantum Drive | 1.0 | 5 | 200.0 | 161 |
| 222 | C.O. Nomad | FoxFire | B | Quantum Drive | 1.0 | 5 | 200.0 | 263 |
| 223 | C.O. Nomad | Colossus | B | Quantum Drive | 1.0 | 5 | 200.0 | 241 |
| 224 | C.O. Nomad | Vulcan | D | Quantum Drive | 1.0 | 5 | 200.0 | 197 |
| 225 | C.O. Nomad | LightFire | C | Quantum Drive | 1.0 | 5 | 200.0 | 239 |
| 226 | C.O. Nomad | Wayfare | D | Quantum Drive | 1.0 | 5 | 200.0 | 170 |
| 227 | C.O. Nomad | Goliath | C | Quantum Drive | 1.0 | 5 | 200.0 | 219 |
| 228 | Drake Clipper | Eos | C | Quantum Drive | 1.0 | 5 | 200.0 | 199 |
| 229 | Drake Clipper | Voyage | B | Quantum Drive | 1.0 | 5 | 200.0 | 208 |
| 230 | Drake Clipper | Expedition | C | Quantum Drive | 1.0 | 5 | 200.0 | 189 |
| 231 | Drake Clipper | Burst | B | Quantum Drive | 1.0 | 5 | 200.0 | 230 |
| 232 | Drake Clipper | Rush | C | Quantum Drive | 1.0 | 5 | 200.0 | 209 |
| 233 | Drake Clipper | Flood ★ | D | Quantum Drive | 1.0 | 5 | 200.0 | 188 |
| 234 | Drake Clipper | Atlas | A | Quantum Drive | 1.0 | 5 | 200.0 | 259 |
| 235 | Drake Clipper | Siren | B | Quantum Drive | 1.0 | 5 | 200.0 | 178 |
| 236 | Drake Clipper | VK-00 | A | Quantum Drive | 1.0 | 5 | 200.0 | 210 |
| 237 | Drake Clipper | Hyperion | B | Quantum Drive | 1.0 | 5 | 200.0 | 219 |
| 238 | Drake Clipper | Beacon | C | Quantum Drive | 1.0 | 5 | 200.0 | 161 |
| 239 | Drake Clipper | FoxFire | B | Quantum Drive | 1.0 | 5 | 200.0 | 263 |
| 240 | Drake Clipper | Colossus | B | Quantum Drive | 1.0 | 5 | 200.0 | 241 |
| 241 | Drake Clipper | Vulcan | D | Quantum Drive | 1.0 | 5 | 200.0 | 197 |
| 242 | Drake Clipper | LightFire | C | Quantum Drive | 1.0 | 5 | 200.0 | 239 |
| 243 | Drake Clipper | Wayfare | D | Quantum Drive | 1.0 | 5 | 200.0 | 170 |
| 244 | Drake Clipper | Goliath | C | Quantum Drive | 1.0 | 5 | 200.0 | 219 |
| 245 | Drake Cutter | Spectre | A | Quantum Drive | 0.8 | 4 | 200.0 | 218 |
| 246 | Drake Cutter | Zephyr | B | Quantum Drive | 0.8 | 4 | 200.0 | 184 |
| 247 | Drake Cutter | Drift | C | Quantum Drive | 0.8 | 4 | 200.0 | 167 |
| 248 | Drake Cutter Rambler | Spectre | A | Quantum Drive | 0.8 | 4 | 200.0 | 218 |
| 249 | Drake Cutter Rambler | Zephyr | B | Quantum Drive | 0.8 | 4 | 200.0 | 184 |
| 250 | Drake Cutter Rambler | Drift | C | Quantum Drive | 0.8 | 4 | 200.0 | 167 |
| 251 | Drake Golem | Eos | C | Quantum Drive | 1.0 | 5 | 200.0 | 199 |
| 252 | Drake Golem | Voyage | B | Quantum Drive | 1.0 | 5 | 200.0 | 208 |
| 253 | Drake Golem | Expedition | C | Quantum Drive | 1.0 | 5 | 200.0 | 189 |
| 254 | Drake Golem | Burst | B | Quantum Drive | 1.0 | 5 | 200.0 | 230 |
| 255 | Drake Golem | Rush | C | Quantum Drive | 1.0 | 5 | 200.0 | 209 |
| 256 | Drake Golem | Flood | D | Quantum Drive | 1.0 | 5 | 200.0 | 188 |
| 257 | Drake Golem | Atlas | A | Quantum Drive | 1.0 | 5 | 200.0 | 259 |
| 258 | Drake Golem | Siren | B | Quantum Drive | 1.0 | 5 | 200.0 | 178 |
| 259 | Drake Golem | VK-00 | A | Quantum Drive | 1.0 | 5 | 200.0 | 210 |
| 260 | Drake Golem | Hyperion | B | Quantum Drive | 1.0 | 5 | 200.0 | 219 |
| 261 | Drake Golem | Beacon | C | Quantum Drive | 1.0 | 5 | 200.0 | 161 |
| 262 | Drake Golem | FoxFire | B | Quantum Drive | 1.0 | 5 | 200.0 | 263 |
| 263 | Drake Golem | Colossus | B | Quantum Drive | 1.0 | 5 | 200.0 | 241 |
| 264 | Drake Golem | Vulcan | D | Quantum Drive | 1.0 | 5 | 200.0 | 197 |
| 265 | Drake Golem | LightFire | C | Quantum Drive | 1.0 | 5 | 200.0 | 239 |
| 266 | Drake Golem | Wayfare | D | Quantum Drive | 1.0 | 5 | 200.0 | 170 |
| 267 | Drake Golem | Goliath ★ | C | Quantum Drive | 1.0 | 5 | 200.0 | 219 |
| 268 | Drake Herald | Eos | C | Quantum Drive | 1.0 | 5 | 200.0 | 199 |
| 269 | Drake Herald | Voyage | B | Quantum Drive | 1.0 | 5 | 200.0 | 208 |
| 270 | Drake Herald | Expedition ★ | C | Quantum Drive | 1.0 | 5 | 200.0 | 189 |
| 271 | Drake Herald | Burst | B | Quantum Drive | 1.0 | 5 | 200.0 | 230 |
| 272 | Drake Herald | Rush | C | Quantum Drive | 1.0 | 5 | 200.0 | 209 |
| 273 | Drake Herald | Flood | D | Quantum Drive | 1.0 | 5 | 200.0 | 188 |
| 274 | Drake Herald | Atlas | A | Quantum Drive | 1.0 | 5 | 200.0 | 259 |
| 275 | Drake Herald | Siren | B | Quantum Drive | 1.0 | 5 | 200.0 | 178 |
| 276 | Drake Herald | VK-00 | A | Quantum Drive | 1.0 | 5 | 200.0 | 210 |
| 277 | Drake Herald | Hyperion | B | Quantum Drive | 1.0 | 5 | 200.0 | 219 |
| 278 | Drake Herald | Beacon | C | Quantum Drive | 1.0 | 5 | 200.0 | 161 |
| 279 | Drake Herald | FoxFire | B | Quantum Drive | 1.0 | 5 | 200.0 | 263 |
| 280 | Drake Herald | Colossus | B | Quantum Drive | 1.0 | 5 | 200.0 | 241 |
| 281 | Drake Herald | Vulcan | D | Quantum Drive | 1.0 | 5 | 200.0 | 197 |
| 282 | Drake Herald | LightFire | C | Quantum Drive | 1.0 | 5 | 200.0 | 239 |
| 283 | Drake Herald | Wayfare | D | Quantum Drive | 1.0 | 5 | 200.0 | 170 |
| 284 | Drake Herald | Goliath | C | Quantum Drive | 1.0 | 5 | 200.0 | 219 |
| 285 | MISC Reliant Sen | Spectre | A | Quantum Drive | 0.8 | 4 | 200.0 | 218 |
| 286 | MISC Reliant Sen | Zephyr | B | Quantum Drive | 0.8 | 4 | 200.0 | 184 |
| 287 | MISC Reliant Sen | Drift | C | Quantum Drive | 0.8 | 4 | 200.0 | 167 |
| 288 | MISC Starlite | Eos | C | Quantum Drive | 1.0 | 5 | 200.0 | 199 |
| 289 | MISC Starlite | Voyage | B | Quantum Drive | 1.0 | 5 | 200.0 | 208 |
| 290 | MISC Starlite | Expedition | C | Quantum Drive | 1.0 | 5 | 200.0 | 189 |
| 291 | MISC Starlite | Burst | B | Quantum Drive | 1.0 | 5 | 200.0 | 230 |
| 292 | MISC Starlite | Rush | C | Quantum Drive | 1.0 | 5 | 200.0 | 209 |
| 293 | MISC Starlite | Flood | D | Quantum Drive | 1.0 | 5 | 200.0 | 188 |
| 294 | MISC Starlite | Atlas | A | Quantum Drive | 1.0 | 5 | 200.0 | 259 |
| 295 | MISC Starlite | Siren | B | Quantum Drive | 1.0 | 5 | 200.0 | 178 |
| 296 | MISC Starlite | VK-00 | A | Quantum Drive | 1.0 | 5 | 200.0 | 210 |
| 297 | MISC Starlite | Hyperion | B | Quantum Drive | 1.0 | 5 | 200.0 | 219 |
| 298 | MISC Starlite | Beacon | C | Quantum Drive | 1.0 | 5 | 200.0 | 161 |
| 299 | MISC Starlite | FoxFire | B | Quantum Drive | 1.0 | 5 | 200.0 | 263 |
| 300 | MISC Starlite | Colossus | B | Quantum Drive | 1.0 | 5 | 200.0 | 241 |
| 301 | MISC Starlite | Vulcan | D | Quantum Drive | 1.0 | 5 | 200.0 | 197 |
| 302 | MISC Starlite | LightFire | C | Quantum Drive | 1.0 | 5 | 200.0 | 239 |
| 303 | MISC Starlite | Wayfare | D | Quantum Drive | 1.0 | 5 | 200.0 | 170 |
| 304 | MISC Starlite | Goliath ★ | C | Quantum Drive | 1.0 | 5 | 200.0 | 219 |
| 305 | RSI Salvation | Spectre | A | Quantum Drive | 0.8 | 4 | 200.0 | 218 |
| 306 | RSI Salvation | Zephyr | B | Quantum Drive | 0.8 | 4 | 200.0 | 184 |
| 307 | RSI Salvation | Drift | C | Quantum Drive | 0.8 | 4 | 200.0 | 167 |
| 308 | Aegis Eclipse | Eos | C | Quantum Drive | 0.9 | 5 | 180.0 | 199 |
| 309 | Aegis Eclipse | Voyage | B | Quantum Drive | 0.9 | 5 | 180.0 | 208 |
| 310 | Aegis Eclipse | Expedition | C | Quantum Drive | 0.9 | 5 | 180.0 | 189 |
| 311 | Aegis Eclipse | Burst | B | Quantum Drive | 0.9 | 5 | 180.0 | 230 |
| 312 | Aegis Eclipse | Rush | C | Quantum Drive | 0.9 | 5 | 180.0 | 209 |
| 313 | Aegis Eclipse | Flood | D | Quantum Drive | 0.9 | 5 | 180.0 | 188 |
| 314 | Aegis Eclipse | Atlas | A | Quantum Drive | 0.9 | 5 | 180.0 | 259 |
| 315 | Aegis Eclipse | Siren | B | Quantum Drive | 0.9 | 5 | 180.0 | 178 |
| 316 | Aegis Eclipse | VK-00 | A | Quantum Drive | 0.9 | 5 | 180.0 | 210 |
| 317 | Aegis Eclipse | Hyperion | B | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 318 | Aegis Eclipse | Beacon | C | Quantum Drive | 0.9 | 5 | 180.0 | 161 |
| 319 | Aegis Eclipse | FoxFire | B | Quantum Drive | 0.9 | 5 | 180.0 | 263 |
| 320 | Aegis Eclipse | Colossus | B | Quantum Drive | 0.9 | 5 | 180.0 | 241 |
| 321 | Aegis Eclipse | Vulcan | D | Quantum Drive | 0.9 | 5 | 180.0 | 197 |
| 322 | Aegis Eclipse | LightFire | C | Quantum Drive | 0.9 | 5 | 180.0 | 239 |
| 323 | Aegis Eclipse | Wayfare | D | Quantum Drive | 0.9 | 5 | 180.0 | 170 |
| 324 | Aegis Eclipse | Goliath | C | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 325 | Aegis Sabre | Eos | C | Quantum Drive | 0.9 | 5 | 180.0 | 199 |
| 326 | Aegis Sabre | Voyage | B | Quantum Drive | 0.9 | 5 | 180.0 | 208 |
| 327 | Aegis Sabre | Expedition | C | Quantum Drive | 0.9 | 5 | 180.0 | 189 |
| 328 | Aegis Sabre | Burst | B | Quantum Drive | 0.9 | 5 | 180.0 | 230 |
| 329 | Aegis Sabre | Rush | C | Quantum Drive | 0.9 | 5 | 180.0 | 209 |
| 330 | Aegis Sabre | Flood | D | Quantum Drive | 0.9 | 5 | 180.0 | 188 |
| 331 | Aegis Sabre | Atlas | A | Quantum Drive | 0.9 | 5 | 180.0 | 259 |
| 332 | Aegis Sabre | Siren | B | Quantum Drive | 0.9 | 5 | 180.0 | 178 |
| 333 | Aegis Sabre | VK-00 | A | Quantum Drive | 0.9 | 5 | 180.0 | 210 |
| 334 | Aegis Sabre | Hyperion | B | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 335 | Aegis Sabre | Beacon | C | Quantum Drive | 0.9 | 5 | 180.0 | 161 |
| 336 | Aegis Sabre | FoxFire | B | Quantum Drive | 0.9 | 5 | 180.0 | 263 |
| 337 | Aegis Sabre | Colossus | B | Quantum Drive | 0.9 | 5 | 180.0 | 241 |
| 338 | Aegis Sabre | Vulcan | D | Quantum Drive | 0.9 | 5 | 180.0 | 197 |
| 339 | Aegis Sabre | LightFire | C | Quantum Drive | 0.9 | 5 | 180.0 | 239 |
| 340 | Aegis Sabre | Wayfare | D | Quantum Drive | 0.9 | 5 | 180.0 | 170 |
| 341 | Aegis Sabre | Goliath | C | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 342 | Aegis Sabre Comet | Eos | C | Quantum Drive | 0.9 | 5 | 180.0 | 199 |
| 343 | Aegis Sabre Comet | Voyage | B | Quantum Drive | 0.9 | 5 | 180.0 | 208 |
| 344 | Aegis Sabre Comet | Expedition | C | Quantum Drive | 0.9 | 5 | 180.0 | 189 |
| 345 | Aegis Sabre Comet | Burst | B | Quantum Drive | 0.9 | 5 | 180.0 | 230 |
| 346 | Aegis Sabre Comet | Rush | C | Quantum Drive | 0.9 | 5 | 180.0 | 209 |
| 347 | Aegis Sabre Comet | Flood | D | Quantum Drive | 0.9 | 5 | 180.0 | 188 |
| 348 | Aegis Sabre Comet | Atlas | A | Quantum Drive | 0.9 | 5 | 180.0 | 259 |
| 349 | Aegis Sabre Comet | Siren | B | Quantum Drive | 0.9 | 5 | 180.0 | 178 |
| 350 | Aegis Sabre Comet | VK-00 | A | Quantum Drive | 0.9 | 5 | 180.0 | 210 |
| 351 | Aegis Sabre Comet | Hyperion | B | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 352 | Aegis Sabre Comet | Beacon | C | Quantum Drive | 0.9 | 5 | 180.0 | 161 |
| 353 | Aegis Sabre Comet | FoxFire | B | Quantum Drive | 0.9 | 5 | 180.0 | 263 |
| 354 | Aegis Sabre Comet | Colossus | B | Quantum Drive | 0.9 | 5 | 180.0 | 241 |
| 355 | Aegis Sabre Comet | Vulcan | D | Quantum Drive | 0.9 | 5 | 180.0 | 197 |
| 356 | Aegis Sabre Comet | LightFire | C | Quantum Drive | 0.9 | 5 | 180.0 | 239 |
| 357 | Aegis Sabre Comet | Wayfare | D | Quantum Drive | 0.9 | 5 | 180.0 | 170 |
| 358 | Aegis Sabre Comet | Goliath | C | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 359 | Aegis Sabre Firebird | Eos | C | Quantum Drive | 0.9 | 5 | 180.0 | 199 |
| 360 | Aegis Sabre Firebird | Voyage | B | Quantum Drive | 0.9 | 5 | 180.0 | 208 |
| 361 | Aegis Sabre Firebird | Expedition | C | Quantum Drive | 0.9 | 5 | 180.0 | 189 |
| 362 | Aegis Sabre Firebird | Burst | B | Quantum Drive | 0.9 | 5 | 180.0 | 230 |
| 363 | Aegis Sabre Firebird | Rush | C | Quantum Drive | 0.9 | 5 | 180.0 | 209 |
| 364 | Aegis Sabre Firebird | Flood | D | Quantum Drive | 0.9 | 5 | 180.0 | 188 |
| 365 | Aegis Sabre Firebird | Atlas | A | Quantum Drive | 0.9 | 5 | 180.0 | 259 |
| 366 | Aegis Sabre Firebird | Siren | B | Quantum Drive | 0.9 | 5 | 180.0 | 178 |
| 367 | Aegis Sabre Firebird | VK-00 | A | Quantum Drive | 0.9 | 5 | 180.0 | 210 |
| 368 | Aegis Sabre Firebird | Hyperion | B | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 369 | Aegis Sabre Firebird | Beacon | C | Quantum Drive | 0.9 | 5 | 180.0 | 161 |
| 370 | Aegis Sabre Firebird | FoxFire | B | Quantum Drive | 0.9 | 5 | 180.0 | 263 |
| 371 | Aegis Sabre Firebird | Colossus | B | Quantum Drive | 0.9 | 5 | 180.0 | 241 |
| 372 | Aegis Sabre Firebird | Vulcan | D | Quantum Drive | 0.9 | 5 | 180.0 | 197 |
| 373 | Aegis Sabre Firebird | LightFire | C | Quantum Drive | 0.9 | 5 | 180.0 | 239 |
| 374 | Aegis Sabre Firebird | Wayfare | D | Quantum Drive | 0.9 | 5 | 180.0 | 170 |
| 375 | Aegis Sabre Firebird | Goliath | C | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 376 | Aegis Sabre Peregrine | Eos | C | Quantum Drive | 0.9 | 5 | 180.0 | 199 |
| 377 | Aegis Sabre Peregrine | Voyage | B | Quantum Drive | 0.9 | 5 | 180.0 | 208 |
| 378 | Aegis Sabre Peregrine | Expedition | C | Quantum Drive | 0.9 | 5 | 180.0 | 189 |
| 379 | Aegis Sabre Peregrine | Burst | B | Quantum Drive | 0.9 | 5 | 180.0 | 230 |
| 380 | Aegis Sabre Peregrine | Rush | C | Quantum Drive | 0.9 | 5 | 180.0 | 209 |
| 381 | Aegis Sabre Peregrine | Flood | D | Quantum Drive | 0.9 | 5 | 180.0 | 188 |
| 382 | Aegis Sabre Peregrine | Atlas | A | Quantum Drive | 0.9 | 5 | 180.0 | 259 |
| 383 | Aegis Sabre Peregrine | Siren | B | Quantum Drive | 0.9 | 5 | 180.0 | 178 |
| 384 | Aegis Sabre Peregrine | VK-00 | A | Quantum Drive | 0.9 | 5 | 180.0 | 210 |
| 385 | Aegis Sabre Peregrine | Hyperion | B | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 386 | Aegis Sabre Peregrine | Beacon | C | Quantum Drive | 0.9 | 5 | 180.0 | 161 |
| 387 | Aegis Sabre Peregrine | FoxFire | B | Quantum Drive | 0.9 | 5 | 180.0 | 263 |
| 388 | Aegis Sabre Peregrine | Colossus | B | Quantum Drive | 0.9 | 5 | 180.0 | 241 |
| 389 | Aegis Sabre Peregrine | Vulcan | D | Quantum Drive | 0.9 | 5 | 180.0 | 197 |
| 390 | Aegis Sabre Peregrine | LightFire | C | Quantum Drive | 0.9 | 5 | 180.0 | 239 |
| 391 | Aegis Sabre Peregrine | Wayfare | D | Quantum Drive | 0.9 | 5 | 180.0 | 170 |
| 392 | Aegis Sabre Peregrine | Goliath | C | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 393 | Anvil C8 Pisces | Eos | C | Quantum Drive | 0.9 | 5 | 180.0 | 199 |
| 394 | Anvil C8 Pisces | Voyage | B | Quantum Drive | 0.9 | 5 | 180.0 | 208 |
| 395 | Anvil C8 Pisces | Expedition ★ | C | Quantum Drive | 0.9 | 5 | 180.0 | 189 |
| 396 | Anvil C8 Pisces | Burst | B | Quantum Drive | 0.9 | 5 | 180.0 | 230 |
| 397 | Anvil C8 Pisces | Rush | C | Quantum Drive | 0.9 | 5 | 180.0 | 209 |
| 398 | Anvil C8 Pisces | Flood | D | Quantum Drive | 0.9 | 5 | 180.0 | 188 |
| 399 | Anvil C8 Pisces | Atlas | A | Quantum Drive | 0.9 | 5 | 180.0 | 259 |
| 400 | Anvil C8 Pisces | Siren | B | Quantum Drive | 0.9 | 5 | 180.0 | 178 |
| 401 | Anvil C8 Pisces | VK-00 | A | Quantum Drive | 0.9 | 5 | 180.0 | 210 |
| 402 | Anvil C8 Pisces | Hyperion | B | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 403 | Anvil C8 Pisces | Beacon | C | Quantum Drive | 0.9 | 5 | 180.0 | 161 |
| 404 | Anvil C8 Pisces | FoxFire | B | Quantum Drive | 0.9 | 5 | 180.0 | 263 |
| 405 | Anvil C8 Pisces | Colossus | B | Quantum Drive | 0.9 | 5 | 180.0 | 241 |
| 406 | Anvil C8 Pisces | Vulcan | D | Quantum Drive | 0.9 | 5 | 180.0 | 197 |
| 407 | Anvil C8 Pisces | LightFire | C | Quantum Drive | 0.9 | 5 | 180.0 | 239 |
| 408 | Anvil C8 Pisces | Wayfare | D | Quantum Drive | 0.9 | 5 | 180.0 | 170 |
| 409 | Anvil C8 Pisces | Goliath | C | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 410 | Anvil C8R Pisces Rescue | Eos | C | Quantum Drive | 0.9 | 5 | 180.0 | 199 |
| 411 | Anvil C8R Pisces Rescue | Voyage | B | Quantum Drive | 0.9 | 5 | 180.0 | 208 |
| 412 | Anvil C8R Pisces Rescue | Expedition ★ | C | Quantum Drive | 0.9 | 5 | 180.0 | 189 |
| 413 | Anvil C8R Pisces Rescue | Burst | B | Quantum Drive | 0.9 | 5 | 180.0 | 230 |
| 414 | Anvil C8R Pisces Rescue | Rush | C | Quantum Drive | 0.9 | 5 | 180.0 | 209 |
| 415 | Anvil C8R Pisces Rescue | Flood | D | Quantum Drive | 0.9 | 5 | 180.0 | 188 |
| 416 | Anvil C8R Pisces Rescue | Atlas | A | Quantum Drive | 0.9 | 5 | 180.0 | 259 |
| 417 | Anvil C8R Pisces Rescue | Siren | B | Quantum Drive | 0.9 | 5 | 180.0 | 178 |
| 418 | Anvil C8R Pisces Rescue | VK-00 | A | Quantum Drive | 0.9 | 5 | 180.0 | 210 |
| 419 | Anvil C8R Pisces Rescue | Hyperion | B | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 420 | Anvil C8R Pisces Rescue | Beacon | C | Quantum Drive | 0.9 | 5 | 180.0 | 161 |
| 421 | Anvil C8R Pisces Rescue | FoxFire | B | Quantum Drive | 0.9 | 5 | 180.0 | 263 |
| 422 | Anvil C8R Pisces Rescue | Colossus | B | Quantum Drive | 0.9 | 5 | 180.0 | 241 |
| 423 | Anvil C8R Pisces Rescue | Vulcan | D | Quantum Drive | 0.9 | 5 | 180.0 | 197 |
| 424 | Anvil C8R Pisces Rescue | LightFire | C | Quantum Drive | 0.9 | 5 | 180.0 | 239 |
| 425 | Anvil C8R Pisces Rescue | Wayfare | D | Quantum Drive | 0.9 | 5 | 180.0 | 170 |
| 426 | Anvil C8R Pisces Rescue | Goliath | C | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 427 | Anvil C8X Pisces Expedition | Eos | C | Quantum Drive | 0.9 | 5 | 180.0 | 199 |
| 428 | Anvil C8X Pisces Expedition | Voyage | B | Quantum Drive | 0.9 | 5 | 180.0 | 208 |
| 429 | Anvil C8X Pisces Expedition | Expedition ★ | C | Quantum Drive | 0.9 | 5 | 180.0 | 189 |
| 430 | Anvil C8X Pisces Expedition | Burst | B | Quantum Drive | 0.9 | 5 | 180.0 | 230 |
| 431 | Anvil C8X Pisces Expedition | Rush | C | Quantum Drive | 0.9 | 5 | 180.0 | 209 |
| 432 | Anvil C8X Pisces Expedition | Flood | D | Quantum Drive | 0.9 | 5 | 180.0 | 188 |
| 433 | Anvil C8X Pisces Expedition | Atlas | A | Quantum Drive | 0.9 | 5 | 180.0 | 259 |
| 434 | Anvil C8X Pisces Expedition | Siren | B | Quantum Drive | 0.9 | 5 | 180.0 | 178 |
| 435 | Anvil C8X Pisces Expedition | VK-00 | A | Quantum Drive | 0.9 | 5 | 180.0 | 210 |
| 436 | Anvil C8X Pisces Expedition | Hyperion | B | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 437 | Anvil C8X Pisces Expedition | Beacon | C | Quantum Drive | 0.9 | 5 | 180.0 | 161 |
| 438 | Anvil C8X Pisces Expedition | FoxFire | B | Quantum Drive | 0.9 | 5 | 180.0 | 263 |
| 439 | Anvil C8X Pisces Expedition | Colossus | B | Quantum Drive | 0.9 | 5 | 180.0 | 241 |
| 440 | Anvil C8X Pisces Expedition | Vulcan | D | Quantum Drive | 0.9 | 5 | 180.0 | 197 |
| 441 | Anvil C8X Pisces Expedition | LightFire | C | Quantum Drive | 0.9 | 5 | 180.0 | 239 |
| 442 | Anvil C8X Pisces Expedition | Wayfare | D | Quantum Drive | 0.9 | 5 | 180.0 | 170 |
| 443 | Anvil C8X Pisces Expedition | Goliath | C | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 444 | Anvil F7C Hornet Mk II | Eos ★ | C | Quantum Drive | 0.9 | 5 | 180.0 | 199 |
| 445 | Anvil F7C Hornet Mk II | Voyage | B | Quantum Drive | 0.9 | 5 | 180.0 | 208 |
| 446 | Anvil F7C Hornet Mk II | Expedition | C | Quantum Drive | 0.9 | 5 | 180.0 | 189 |
| 447 | Anvil F7C Hornet Mk II | Burst | B | Quantum Drive | 0.9 | 5 | 180.0 | 230 |
| 448 | Anvil F7C Hornet Mk II | Rush | C | Quantum Drive | 0.9 | 5 | 180.0 | 209 |
| 449 | Anvil F7C Hornet Mk II | Flood | D | Quantum Drive | 0.9 | 5 | 180.0 | 188 |
| 450 | Anvil F7C Hornet Mk II | Atlas | A | Quantum Drive | 0.9 | 5 | 180.0 | 259 |
| 451 | Anvil F7C Hornet Mk II | Siren | B | Quantum Drive | 0.9 | 5 | 180.0 | 178 |
| 452 | Anvil F7C Hornet Mk II | VK-00 | A | Quantum Drive | 0.9 | 5 | 180.0 | 210 |
| 453 | Anvil F7C Hornet Mk II | Hyperion | B | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 454 | Anvil F7C Hornet Mk II | Beacon | C | Quantum Drive | 0.9 | 5 | 180.0 | 161 |
| 455 | Anvil F7C Hornet Mk II | FoxFire | B | Quantum Drive | 0.9 | 5 | 180.0 | 263 |
| 456 | Anvil F7C Hornet Mk II | Colossus | B | Quantum Drive | 0.9 | 5 | 180.0 | 241 |
| 457 | Anvil F7C Hornet Mk II | Vulcan | D | Quantum Drive | 0.9 | 5 | 180.0 | 197 |
| 458 | Anvil F7C Hornet Mk II | LightFire | C | Quantum Drive | 0.9 | 5 | 180.0 | 239 |
| 459 | Anvil F7C Hornet Mk II | Wayfare | D | Quantum Drive | 0.9 | 5 | 180.0 | 170 |
| 460 | Anvil F7C Hornet Mk II | Goliath | C | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 461 | Anvil F7C-R Hornet Tracker Mk II | Eos ★ | C | Quantum Drive | 0.9 | 5 | 180.0 | 199 |
| 462 | Anvil F7C-R Hornet Tracker Mk II | Voyage | B | Quantum Drive | 0.9 | 5 | 180.0 | 208 |
| 463 | Anvil F7C-R Hornet Tracker Mk II | Expedition | C | Quantum Drive | 0.9 | 5 | 180.0 | 189 |
| 464 | Anvil F7C-R Hornet Tracker Mk II | Burst | B | Quantum Drive | 0.9 | 5 | 180.0 | 230 |
| 465 | Anvil F7C-R Hornet Tracker Mk II | Rush | C | Quantum Drive | 0.9 | 5 | 180.0 | 209 |
| 466 | Anvil F7C-R Hornet Tracker Mk II | Flood | D | Quantum Drive | 0.9 | 5 | 180.0 | 188 |
| 467 | Anvil F7C-R Hornet Tracker Mk II | Atlas | A | Quantum Drive | 0.9 | 5 | 180.0 | 259 |
| 468 | Anvil F7C-R Hornet Tracker Mk II | Siren | B | Quantum Drive | 0.9 | 5 | 180.0 | 178 |
| 469 | Anvil F7C-R Hornet Tracker Mk II | VK-00 | A | Quantum Drive | 0.9 | 5 | 180.0 | 210 |
| 470 | Anvil F7C-R Hornet Tracker Mk II | Hyperion | B | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 471 | Anvil F7C-R Hornet Tracker Mk II | Beacon | C | Quantum Drive | 0.9 | 5 | 180.0 | 161 |
| 472 | Anvil F7C-R Hornet Tracker Mk II | FoxFire | B | Quantum Drive | 0.9 | 5 | 180.0 | 263 |
| 473 | Anvil F7C-R Hornet Tracker Mk II | Colossus | B | Quantum Drive | 0.9 | 5 | 180.0 | 241 |
| 474 | Anvil F7C-R Hornet Tracker Mk II | Vulcan | D | Quantum Drive | 0.9 | 5 | 180.0 | 197 |
| 475 | Anvil F7C-R Hornet Tracker Mk II | LightFire | C | Quantum Drive | 0.9 | 5 | 180.0 | 239 |
| 476 | Anvil F7C-R Hornet Tracker Mk II | Wayfare | D | Quantum Drive | 0.9 | 5 | 180.0 | 170 |
| 477 | Anvil F7C-R Hornet Tracker Mk II | Goliath | C | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 478 | Anvil F7C-S Hornet Ghost Mk II | Eos | C | Quantum Drive | 0.9 | 5 | 180.0 | 199 |
| 479 | Anvil F7C-S Hornet Ghost Mk II | Voyage | B | Quantum Drive | 0.9 | 5 | 180.0 | 208 |
| 480 | Anvil F7C-S Hornet Ghost Mk II | Expedition | C | Quantum Drive | 0.9 | 5 | 180.0 | 189 |
| 481 | Anvil F7C-S Hornet Ghost Mk II | Burst | B | Quantum Drive | 0.9 | 5 | 180.0 | 230 |
| 482 | Anvil F7C-S Hornet Ghost Mk II | Rush | C | Quantum Drive | 0.9 | 5 | 180.0 | 209 |
| 483 | Anvil F7C-S Hornet Ghost Mk II | Flood | D | Quantum Drive | 0.9 | 5 | 180.0 | 188 |
| 484 | Anvil F7C-S Hornet Ghost Mk II | Atlas | A | Quantum Drive | 0.9 | 5 | 180.0 | 259 |
| 485 | Anvil F7C-S Hornet Ghost Mk II | Siren | B | Quantum Drive | 0.9 | 5 | 180.0 | 178 |
| 486 | Anvil F7C-S Hornet Ghost Mk II | VK-00 | A | Quantum Drive | 0.9 | 5 | 180.0 | 210 |
| 487 | Anvil F7C-S Hornet Ghost Mk II | Hyperion | B | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 488 | Anvil F7C-S Hornet Ghost Mk II | Beacon | C | Quantum Drive | 0.9 | 5 | 180.0 | 161 |
| 489 | Anvil F7C-S Hornet Ghost Mk II | FoxFire | B | Quantum Drive | 0.9 | 5 | 180.0 | 263 |
| 490 | Anvil F7C-S Hornet Ghost Mk II | Colossus | B | Quantum Drive | 0.9 | 5 | 180.0 | 241 |
| 491 | Anvil F7C-S Hornet Ghost Mk II | Vulcan | D | Quantum Drive | 0.9 | 5 | 180.0 | 197 |
| 492 | Anvil F7C-S Hornet Ghost Mk II | LightFire | C | Quantum Drive | 0.9 | 5 | 180.0 | 239 |
| 493 | Anvil F7C-S Hornet Ghost Mk II | Wayfare | D | Quantum Drive | 0.9 | 5 | 180.0 | 170 |
| 494 | Anvil F7C-S Hornet Ghost Mk II | Goliath | C | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 495 | Anvil Hurricane | Eos | C | Quantum Drive | 0.9 | 5 | 180.0 | 199 |
| 496 | Anvil Hurricane | Voyage | B | Quantum Drive | 0.9 | 5 | 180.0 | 208 |
| 497 | Anvil Hurricane | Expedition ★ | C | Quantum Drive | 0.9 | 5 | 180.0 | 189 |
| 498 | Anvil Hurricane | Burst | B | Quantum Drive | 0.9 | 5 | 180.0 | 230 |
| 499 | Anvil Hurricane | Rush | C | Quantum Drive | 0.9 | 5 | 180.0 | 209 |
| 500 | Anvil Hurricane | Flood | D | Quantum Drive | 0.9 | 5 | 180.0 | 188 |
| 501 | Anvil Hurricane | Atlas | A | Quantum Drive | 0.9 | 5 | 180.0 | 259 |
| 502 | Anvil Hurricane | Siren | B | Quantum Drive | 0.9 | 5 | 180.0 | 178 |
| 503 | Anvil Hurricane | VK-00 | A | Quantum Drive | 0.9 | 5 | 180.0 | 210 |
| 504 | Anvil Hurricane | Hyperion | B | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 505 | Anvil Hurricane | Beacon | C | Quantum Drive | 0.9 | 5 | 180.0 | 161 |
| 506 | Anvil Hurricane | FoxFire | B | Quantum Drive | 0.9 | 5 | 180.0 | 263 |
| 507 | Anvil Hurricane | Colossus | B | Quantum Drive | 0.9 | 5 | 180.0 | 241 |
| 508 | Anvil Hurricane | Vulcan | D | Quantum Drive | 0.9 | 5 | 180.0 | 197 |
| 509 | Anvil Hurricane | LightFire | C | Quantum Drive | 0.9 | 5 | 180.0 | 239 |
| 510 | Anvil Hurricane | Wayfare | D | Quantum Drive | 0.9 | 5 | 180.0 | 170 |
| 511 | Anvil Hurricane | Goliath | C | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 512 | Aopoa San'tok.yāi | Eos | C | Quantum Drive | 0.9 | 5 | 180.0 | 199 |
| 513 | Aopoa San'tok.yāi | Voyage | B | Quantum Drive | 0.9 | 5 | 180.0 | 208 |
| 514 | Aopoa San'tok.yāi | Expedition | C | Quantum Drive | 0.9 | 5 | 180.0 | 189 |
| 515 | Aopoa San'tok.yāi | Burst | B | Quantum Drive | 0.9 | 5 | 180.0 | 230 |
| 516 | Aopoa San'tok.yāi | Rush | C | Quantum Drive | 0.9 | 5 | 180.0 | 209 |
| 517 | Aopoa San'tok.yāi | Flood | D | Quantum Drive | 0.9 | 5 | 180.0 | 188 |
| 518 | Aopoa San'tok.yāi | Atlas | A | Quantum Drive | 0.9 | 5 | 180.0 | 259 |
| 519 | Aopoa San'tok.yāi | Siren | B | Quantum Drive | 0.9 | 5 | 180.0 | 178 |
| 520 | Aopoa San'tok.yāi | VK-00 | A | Quantum Drive | 0.9 | 5 | 180.0 | 210 |
| 521 | Aopoa San'tok.yāi | Hyperion | B | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 522 | Aopoa San'tok.yāi | Beacon ★ | C | Quantum Drive | 0.9 | 5 | 180.0 | 161 |
| 523 | Aopoa San'tok.yāi | FoxFire | B | Quantum Drive | 0.9 | 5 | 180.0 | 263 |
| 524 | Aopoa San'tok.yāi | Colossus | B | Quantum Drive | 0.9 | 5 | 180.0 | 241 |
| 525 | Aopoa San'tok.yāi | Vulcan | D | Quantum Drive | 0.9 | 5 | 180.0 | 197 |
| 526 | Aopoa San'tok.yāi | LightFire | C | Quantum Drive | 0.9 | 5 | 180.0 | 239 |
| 527 | Aopoa San'tok.yāi | Wayfare | D | Quantum Drive | 0.9 | 5 | 180.0 | 170 |
| 528 | Aopoa San'tok.yāi | Goliath | C | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 529 | Drake Vulture | Eos | C | Quantum Drive | 0.9 | 5 | 180.0 | 199 |
| 530 | Drake Vulture | Voyage | B | Quantum Drive | 0.9 | 5 | 180.0 | 208 |
| 531 | Drake Vulture | Expedition | C | Quantum Drive | 0.9 | 5 | 180.0 | 189 |
| 532 | Drake Vulture | Burst | B | Quantum Drive | 0.9 | 5 | 180.0 | 230 |
| 533 | Drake Vulture | Rush | C | Quantum Drive | 0.9 | 5 | 180.0 | 209 |
| 534 | Drake Vulture | Flood | D | Quantum Drive | 0.9 | 5 | 180.0 | 188 |
| 535 | Drake Vulture | Atlas | A | Quantum Drive | 0.9 | 5 | 180.0 | 259 |
| 536 | Drake Vulture | Siren | B | Quantum Drive | 0.9 | 5 | 180.0 | 178 |
| 537 | Drake Vulture | VK-00 | A | Quantum Drive | 0.9 | 5 | 180.0 | 210 |
| 538 | Drake Vulture | Hyperion | B | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 539 | Drake Vulture | Beacon | C | Quantum Drive | 0.9 | 5 | 180.0 | 161 |
| 540 | Drake Vulture | FoxFire | B | Quantum Drive | 0.9 | 5 | 180.0 | 263 |
| 541 | Drake Vulture | Colossus | B | Quantum Drive | 0.9 | 5 | 180.0 | 241 |
| 542 | Drake Vulture | Vulcan | D | Quantum Drive | 0.9 | 5 | 180.0 | 197 |
| 543 | Drake Vulture | LightFire | C | Quantum Drive | 0.9 | 5 | 180.0 | 239 |
| 544 | Drake Vulture | Wayfare | D | Quantum Drive | 0.9 | 5 | 180.0 | 170 |
| 545 | Drake Vulture | Goliath ★ | C | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 546 | MISC Fortune | Eos | C | Quantum Drive | 0.9 | 5 | 180.0 | 199 |
| 547 | MISC Fortune | Voyage | B | Quantum Drive | 0.9 | 5 | 180.0 | 208 |
| 548 | MISC Fortune | Expedition | C | Quantum Drive | 0.9 | 5 | 180.0 | 189 |
| 549 | MISC Fortune | Burst | B | Quantum Drive | 0.9 | 5 | 180.0 | 230 |
| 550 | MISC Fortune | Rush | C | Quantum Drive | 0.9 | 5 | 180.0 | 209 |
| 551 | MISC Fortune | Flood | D | Quantum Drive | 0.9 | 5 | 180.0 | 188 |
| 552 | MISC Fortune | Atlas | A | Quantum Drive | 0.9 | 5 | 180.0 | 259 |
| 553 | MISC Fortune | Siren | B | Quantum Drive | 0.9 | 5 | 180.0 | 178 |
| 554 | MISC Fortune | VK-00 | A | Quantum Drive | 0.9 | 5 | 180.0 | 210 |
| 555 | MISC Fortune | Hyperion | B | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 556 | MISC Fortune | Beacon | C | Quantum Drive | 0.9 | 5 | 180.0 | 161 |
| 557 | MISC Fortune | FoxFire | B | Quantum Drive | 0.9 | 5 | 180.0 | 263 |
| 558 | MISC Fortune | Colossus | B | Quantum Drive | 0.9 | 5 | 180.0 | 241 |
| 559 | MISC Fortune | Vulcan | D | Quantum Drive | 0.9 | 5 | 180.0 | 197 |
| 560 | MISC Fortune | LightFire | C | Quantum Drive | 0.9 | 5 | 180.0 | 239 |
| 561 | MISC Fortune | Wayfare | D | Quantum Drive | 0.9 | 5 | 180.0 | 170 |
| 562 | MISC Fortune | Goliath ★ | C | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 563 | MISC Prospector | Eos | C | Quantum Drive | 0.9 | 5 | 180.0 | 199 |
| 564 | MISC Prospector | Voyage | B | Quantum Drive | 0.9 | 5 | 180.0 | 208 |
| 565 | MISC Prospector | Expedition | C | Quantum Drive | 0.9 | 5 | 180.0 | 189 |
| 566 | MISC Prospector | Burst | B | Quantum Drive | 0.9 | 5 | 180.0 | 230 |
| 567 | MISC Prospector | Rush | C | Quantum Drive | 0.9 | 5 | 180.0 | 209 |
| 568 | MISC Prospector | Flood | D | Quantum Drive | 0.9 | 5 | 180.0 | 188 |
| 569 | MISC Prospector | Atlas | A | Quantum Drive | 0.9 | 5 | 180.0 | 259 |
| 570 | MISC Prospector | Siren | B | Quantum Drive | 0.9 | 5 | 180.0 | 178 |
| 571 | MISC Prospector | VK-00 | A | Quantum Drive | 0.9 | 5 | 180.0 | 210 |
| 572 | MISC Prospector | Hyperion | B | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 573 | MISC Prospector | Beacon | C | Quantum Drive | 0.9 | 5 | 180.0 | 161 |
| 574 | MISC Prospector | FoxFire | B | Quantum Drive | 0.9 | 5 | 180.0 | 263 |
| 575 | MISC Prospector | Colossus | B | Quantum Drive | 0.9 | 5 | 180.0 | 241 |
| 576 | MISC Prospector | Vulcan | D | Quantum Drive | 0.9 | 5 | 180.0 | 197 |
| 577 | MISC Prospector | LightFire | C | Quantum Drive | 0.9 | 5 | 180.0 | 239 |
| 578 | MISC Prospector | Wayfare | D | Quantum Drive | 0.9 | 5 | 180.0 | 170 |
| 579 | MISC Prospector | Goliath ★ | C | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 580 | Origin 100i | Eos | C | Quantum Drive | 0.9 | 5 | 180.0 | 199 |
| 581 | Origin 100i | Voyage | B | Quantum Drive | 0.9 | 5 | 180.0 | 208 |
| 582 | Origin 100i | Expedition ★ | C | Quantum Drive | 0.9 | 5 | 180.0 | 189 |
| 583 | Origin 100i | Burst | B | Quantum Drive | 0.9 | 5 | 180.0 | 230 |
| 584 | Origin 100i | Rush | C | Quantum Drive | 0.9 | 5 | 180.0 | 209 |
| 585 | Origin 100i | Flood | D | Quantum Drive | 0.9 | 5 | 180.0 | 188 |
| 586 | Origin 100i | Atlas | A | Quantum Drive | 0.9 | 5 | 180.0 | 259 |
| 587 | Origin 100i | Siren | B | Quantum Drive | 0.9 | 5 | 180.0 | 178 |
| 588 | Origin 100i | VK-00 | A | Quantum Drive | 0.9 | 5 | 180.0 | 210 |
| 589 | Origin 100i | Hyperion | B | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 590 | Origin 100i | Beacon | C | Quantum Drive | 0.9 | 5 | 180.0 | 161 |
| 591 | Origin 100i | FoxFire | B | Quantum Drive | 0.9 | 5 | 180.0 | 263 |
| 592 | Origin 100i | Colossus | B | Quantum Drive | 0.9 | 5 | 180.0 | 241 |
| 593 | Origin 100i | Vulcan | D | Quantum Drive | 0.9 | 5 | 180.0 | 197 |
| 594 | Origin 100i | LightFire | C | Quantum Drive | 0.9 | 5 | 180.0 | 239 |
| 595 | Origin 100i | Wayfare | D | Quantum Drive | 0.9 | 5 | 180.0 | 170 |
| 596 | Origin 100i | Goliath | C | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 597 | Origin 125a | Eos | C | Quantum Drive | 0.9 | 5 | 180.0 | 199 |
| 598 | Origin 125a | Voyage | B | Quantum Drive | 0.9 | 5 | 180.0 | 208 |
| 599 | Origin 125a | Expedition ★ | C | Quantum Drive | 0.9 | 5 | 180.0 | 189 |
| 600 | Origin 125a | Burst | B | Quantum Drive | 0.9 | 5 | 180.0 | 230 |
| 601 | Origin 125a | Rush | C | Quantum Drive | 0.9 | 5 | 180.0 | 209 |
| 602 | Origin 125a | Flood | D | Quantum Drive | 0.9 | 5 | 180.0 | 188 |
| 603 | Origin 125a | Atlas | A | Quantum Drive | 0.9 | 5 | 180.0 | 259 |
| 604 | Origin 125a | Siren | B | Quantum Drive | 0.9 | 5 | 180.0 | 178 |
| 605 | Origin 125a | VK-00 | A | Quantum Drive | 0.9 | 5 | 180.0 | 210 |
| 606 | Origin 125a | Hyperion | B | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 607 | Origin 125a | Beacon | C | Quantum Drive | 0.9 | 5 | 180.0 | 161 |
| 608 | Origin 125a | FoxFire | B | Quantum Drive | 0.9 | 5 | 180.0 | 263 |
| 609 | Origin 125a | Colossus | B | Quantum Drive | 0.9 | 5 | 180.0 | 241 |
| 610 | Origin 125a | Vulcan | D | Quantum Drive | 0.9 | 5 | 180.0 | 197 |
| 611 | Origin 125a | LightFire | C | Quantum Drive | 0.9 | 5 | 180.0 | 239 |
| 612 | Origin 125a | Wayfare | D | Quantum Drive | 0.9 | 5 | 180.0 | 170 |
| 613 | Origin 125a | Goliath | C | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 614 | Origin 135c | Eos | C | Quantum Drive | 0.9 | 5 | 180.0 | 199 |
| 615 | Origin 135c | Voyage | B | Quantum Drive | 0.9 | 5 | 180.0 | 208 |
| 616 | Origin 135c | Expedition ★ | C | Quantum Drive | 0.9 | 5 | 180.0 | 189 |
| 617 | Origin 135c | Burst | B | Quantum Drive | 0.9 | 5 | 180.0 | 230 |
| 618 | Origin 135c | Rush | C | Quantum Drive | 0.9 | 5 | 180.0 | 209 |
| 619 | Origin 135c | Flood | D | Quantum Drive | 0.9 | 5 | 180.0 | 188 |
| 620 | Origin 135c | Atlas | A | Quantum Drive | 0.9 | 5 | 180.0 | 259 |
| 621 | Origin 135c | Siren | B | Quantum Drive | 0.9 | 5 | 180.0 | 178 |
| 622 | Origin 135c | VK-00 | A | Quantum Drive | 0.9 | 5 | 180.0 | 210 |
| 623 | Origin 135c | Hyperion | B | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 624 | Origin 135c | Beacon | C | Quantum Drive | 0.9 | 5 | 180.0 | 161 |
| 625 | Origin 135c | FoxFire | B | Quantum Drive | 0.9 | 5 | 180.0 | 263 |
| 626 | Origin 135c | Colossus | B | Quantum Drive | 0.9 | 5 | 180.0 | 241 |
| 627 | Origin 135c | Vulcan | D | Quantum Drive | 0.9 | 5 | 180.0 | 197 |
| 628 | Origin 135c | LightFire | C | Quantum Drive | 0.9 | 5 | 180.0 | 239 |
| 629 | Origin 135c | Wayfare | D | Quantum Drive | 0.9 | 5 | 180.0 | 170 |
| 630 | Origin 135c | Goliath | C | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 631 | Origin 315p | Eos | C | Quantum Drive | 0.9 | 5 | 180.0 | 199 |
| 632 | Origin 315p | Voyage | B | Quantum Drive | 0.9 | 5 | 180.0 | 208 |
| 633 | Origin 315p | Expedition | C | Quantum Drive | 0.9 | 5 | 180.0 | 189 |
| 634 | Origin 315p | Burst | B | Quantum Drive | 0.9 | 5 | 180.0 | 230 |
| 635 | Origin 315p | Rush | C | Quantum Drive | 0.9 | 5 | 180.0 | 209 |
| 636 | Origin 315p | Flood | D | Quantum Drive | 0.9 | 5 | 180.0 | 188 |
| 637 | Origin 315p | Atlas | A | Quantum Drive | 0.9 | 5 | 180.0 | 259 |
| 638 | Origin 315p | Siren | B | Quantum Drive | 0.9 | 5 | 180.0 | 178 |
| 639 | Origin 315p | VK-00 | A | Quantum Drive | 0.9 | 5 | 180.0 | 210 |
| 640 | Origin 315p | Hyperion | B | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 641 | Origin 315p | Beacon | C | Quantum Drive | 0.9 | 5 | 180.0 | 161 |
| 642 | Origin 315p | FoxFire | B | Quantum Drive | 0.9 | 5 | 180.0 | 263 |
| 643 | Origin 315p | Colossus | B | Quantum Drive | 0.9 | 5 | 180.0 | 241 |
| 644 | Origin 315p | Vulcan | D | Quantum Drive | 0.9 | 5 | 180.0 | 197 |
| 645 | Origin 315p | LightFire | C | Quantum Drive | 0.9 | 5 | 180.0 | 239 |
| 646 | Origin 315p | Wayfare | D | Quantum Drive | 0.9 | 5 | 180.0 | 170 |
| 647 | Origin 315p | Goliath ★ | C | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 648 | RSI Aurora Mk II | Eos ★ | C | Quantum Drive | 0.9 | 5 | 180.0 | 199 |
| 649 | RSI Aurora Mk II | Voyage | B | Quantum Drive | 0.9 | 5 | 180.0 | 208 |
| 650 | RSI Aurora Mk II | Expedition | C | Quantum Drive | 0.9 | 5 | 180.0 | 189 |
| 651 | RSI Aurora Mk II | Burst | B | Quantum Drive | 0.9 | 5 | 180.0 | 230 |
| 652 | RSI Aurora Mk II | Rush | C | Quantum Drive | 0.9 | 5 | 180.0 | 209 |
| 653 | RSI Aurora Mk II | Flood | D | Quantum Drive | 0.9 | 5 | 180.0 | 188 |
| 654 | RSI Aurora Mk II | Atlas | A | Quantum Drive | 0.9 | 5 | 180.0 | 259 |
| 655 | RSI Aurora Mk II | Siren | B | Quantum Drive | 0.9 | 5 | 180.0 | 178 |
| 656 | RSI Aurora Mk II | VK-00 | A | Quantum Drive | 0.9 | 5 | 180.0 | 210 |
| 657 | RSI Aurora Mk II | Hyperion | B | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 658 | RSI Aurora Mk II | Beacon | C | Quantum Drive | 0.9 | 5 | 180.0 | 161 |
| 659 | RSI Aurora Mk II | FoxFire | B | Quantum Drive | 0.9 | 5 | 180.0 | 263 |
| 660 | RSI Aurora Mk II | Colossus | B | Quantum Drive | 0.9 | 5 | 180.0 | 241 |
| 661 | RSI Aurora Mk II | Vulcan | D | Quantum Drive | 0.9 | 5 | 180.0 | 197 |
| 662 | RSI Aurora Mk II | LightFire | C | Quantum Drive | 0.9 | 5 | 180.0 | 239 |
| 663 | RSI Aurora Mk II | Wayfare | D | Quantum Drive | 0.9 | 5 | 180.0 | 170 |
| 664 | RSI Aurora Mk II | Goliath | C | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 665 | RSI Mantis | Eos | C | Quantum Drive | 0.9 | 5 | 180.0 | 199 |
| 666 | RSI Mantis | Voyage | B | Quantum Drive | 0.9 | 5 | 180.0 | 208 |
| 667 | RSI Mantis | Expedition | C | Quantum Drive | 0.9 | 5 | 180.0 | 189 |
| 668 | RSI Mantis | Burst | B | Quantum Drive | 0.9 | 5 | 180.0 | 230 |
| 669 | RSI Mantis | Rush | C | Quantum Drive | 0.9 | 5 | 180.0 | 209 |
| 670 | RSI Mantis | Flood | D | Quantum Drive | 0.9 | 5 | 180.0 | 188 |
| 671 | RSI Mantis | Atlas | A | Quantum Drive | 0.9 | 5 | 180.0 | 259 |
| 672 | RSI Mantis | Siren | B | Quantum Drive | 0.9 | 5 | 180.0 | 178 |
| 673 | RSI Mantis | VK-00 | A | Quantum Drive | 0.9 | 5 | 180.0 | 210 |
| 674 | RSI Mantis | Hyperion | B | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 675 | RSI Mantis | Beacon ★ | C | Quantum Drive | 0.9 | 5 | 180.0 | 161 |
| 676 | RSI Mantis | FoxFire | B | Quantum Drive | 0.9 | 5 | 180.0 | 263 |
| 677 | RSI Mantis | Colossus | B | Quantum Drive | 0.9 | 5 | 180.0 | 241 |
| 678 | RSI Mantis | Vulcan | D | Quantum Drive | 0.9 | 5 | 180.0 | 197 |
| 679 | RSI Mantis | LightFire | C | Quantum Drive | 0.9 | 5 | 180.0 | 239 |
| 680 | RSI Mantis | Wayfare | D | Quantum Drive | 0.9 | 5 | 180.0 | 170 |
| 681 | RSI Mantis | Goliath | C | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 682 | RSI Meteor | Eos | C | Quantum Drive | 0.9 | 5 | 180.0 | 199 |
| 683 | RSI Meteor | Voyage | B | Quantum Drive | 0.9 | 5 | 180.0 | 208 |
| 684 | RSI Meteor | Expedition | C | Quantum Drive | 0.9 | 5 | 180.0 | 189 |
| 685 | RSI Meteor | Burst | B | Quantum Drive | 0.9 | 5 | 180.0 | 230 |
| 686 | RSI Meteor | Rush | C | Quantum Drive | 0.9 | 5 | 180.0 | 209 |
| 687 | RSI Meteor | Flood | D | Quantum Drive | 0.9 | 5 | 180.0 | 188 |
| 688 | RSI Meteor | Atlas | A | Quantum Drive | 0.9 | 5 | 180.0 | 259 |
| 689 | RSI Meteor | Siren | B | Quantum Drive | 0.9 | 5 | 180.0 | 178 |
| 690 | RSI Meteor | VK-00 | A | Quantum Drive | 0.9 | 5 | 180.0 | 210 |
| 691 | RSI Meteor | Hyperion | B | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 692 | RSI Meteor | Beacon ★ | C | Quantum Drive | 0.9 | 5 | 180.0 | 161 |
| 693 | RSI Meteor | FoxFire | B | Quantum Drive | 0.9 | 5 | 180.0 | 263 |
| 694 | RSI Meteor | Colossus | B | Quantum Drive | 0.9 | 5 | 180.0 | 241 |
| 695 | RSI Meteor | Vulcan | D | Quantum Drive | 0.9 | 5 | 180.0 | 197 |
| 696 | RSI Meteor | LightFire | C | Quantum Drive | 0.9 | 5 | 180.0 | 239 |
| 697 | RSI Meteor | Wayfare | D | Quantum Drive | 0.9 | 5 | 180.0 | 170 |
| 698 | RSI Meteor | Goliath | C | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 699 | RSI Scorpius | Eos ★ | C | Quantum Drive | 0.9 | 5 | 180.0 | 199 |
| 700 | RSI Scorpius | Voyage | B | Quantum Drive | 0.9 | 5 | 180.0 | 208 |
| 701 | RSI Scorpius | Expedition | C | Quantum Drive | 0.9 | 5 | 180.0 | 189 |
| 702 | RSI Scorpius | Burst | B | Quantum Drive | 0.9 | 5 | 180.0 | 230 |
| 703 | RSI Scorpius | Rush | C | Quantum Drive | 0.9 | 5 | 180.0 | 209 |
| 704 | RSI Scorpius | Flood | D | Quantum Drive | 0.9 | 5 | 180.0 | 188 |
| 705 | RSI Scorpius | Atlas | A | Quantum Drive | 0.9 | 5 | 180.0 | 259 |
| 706 | RSI Scorpius | Siren | B | Quantum Drive | 0.9 | 5 | 180.0 | 178 |
| 707 | RSI Scorpius | VK-00 | A | Quantum Drive | 0.9 | 5 | 180.0 | 210 |
| 708 | RSI Scorpius | Hyperion | B | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 709 | RSI Scorpius | Beacon | C | Quantum Drive | 0.9 | 5 | 180.0 | 161 |
| 710 | RSI Scorpius | FoxFire | B | Quantum Drive | 0.9 | 5 | 180.0 | 263 |
| 711 | RSI Scorpius | Colossus | B | Quantum Drive | 0.9 | 5 | 180.0 | 241 |
| 712 | RSI Scorpius | Vulcan | D | Quantum Drive | 0.9 | 5 | 180.0 | 197 |
| 713 | RSI Scorpius | LightFire | C | Quantum Drive | 0.9 | 5 | 180.0 | 239 |
| 714 | RSI Scorpius | Wayfare | D | Quantum Drive | 0.9 | 5 | 180.0 | 170 |
| 715 | RSI Scorpius | Goliath | C | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 716 | RSI Scorpius Antares | Eos ★ | C | Quantum Drive | 0.9 | 5 | 180.0 | 199 |
| 717 | RSI Scorpius Antares | Voyage | B | Quantum Drive | 0.9 | 5 | 180.0 | 208 |
| 718 | RSI Scorpius Antares | Expedition | C | Quantum Drive | 0.9 | 5 | 180.0 | 189 |
| 719 | RSI Scorpius Antares | Burst | B | Quantum Drive | 0.9 | 5 | 180.0 | 230 |
| 720 | RSI Scorpius Antares | Rush | C | Quantum Drive | 0.9 | 5 | 180.0 | 209 |
| 721 | RSI Scorpius Antares | Flood | D | Quantum Drive | 0.9 | 5 | 180.0 | 188 |
| 722 | RSI Scorpius Antares | Atlas | A | Quantum Drive | 0.9 | 5 | 180.0 | 259 |
| 723 | RSI Scorpius Antares | Siren | B | Quantum Drive | 0.9 | 5 | 180.0 | 178 |
| 724 | RSI Scorpius Antares | VK-00 | A | Quantum Drive | 0.9 | 5 | 180.0 | 210 |
| 725 | RSI Scorpius Antares | Hyperion | B | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 726 | RSI Scorpius Antares | Beacon | C | Quantum Drive | 0.9 | 5 | 180.0 | 161 |
| 727 | RSI Scorpius Antares | FoxFire | B | Quantum Drive | 0.9 | 5 | 180.0 | 263 |
| 728 | RSI Scorpius Antares | Colossus | B | Quantum Drive | 0.9 | 5 | 180.0 | 241 |
| 729 | RSI Scorpius Antares | Vulcan | D | Quantum Drive | 0.9 | 5 | 180.0 | 197 |
| 730 | RSI Scorpius Antares | LightFire | C | Quantum Drive | 0.9 | 5 | 180.0 | 239 |
| 731 | RSI Scorpius Antares | Wayfare | D | Quantum Drive | 0.9 | 5 | 180.0 | 170 |
| 732 | RSI Scorpius Antares | Goliath | C | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 733 | C.O. Mustang Beta | Spectre | A | Quantum Drive | 0.7 | 4 | 175.0 | 218 |
| 734 | C.O. Mustang Beta | Zephyr | B | Quantum Drive | 0.7 | 4 | 175.0 | 184 |
| 735 | C.O. Mustang Beta | Drift | C | Quantum Drive | 0.7 | 4 | 175.0 | 167 |
| 736 | Drake Buccaneer | Spectre | A | Quantum Drive | 0.7 | 4 | 175.0 | 218 |
| 737 | Drake Buccaneer | Zephyr | B | Quantum Drive | 0.7 | 4 | 175.0 | 184 |
| 738 | Drake Buccaneer | Drift | C | Quantum Drive | 0.7 | 4 | 175.0 | 167 |
| 739 | MISC Reliant Kore | Spectre | A | Quantum Drive | 0.7 | 4 | 175.0 | 218 |
| 740 | MISC Reliant Kore | Zephyr | B | Quantum Drive | 0.7 | 4 | 175.0 | 184 |
| 741 | MISC Reliant Kore | Drift | C | Quantum Drive | 0.7 | 4 | 175.0 | 167 |
| 742 | MISC Reliant Mako | Spectre | A | Quantum Drive | 0.7 | 4 | 175.0 | 218 |
| 743 | MISC Reliant Mako | Zephyr | B | Quantum Drive | 0.7 | 4 | 175.0 | 184 |
| 744 | MISC Reliant Mako | Drift ★ | C | Quantum Drive | 0.7 | 4 | 175.0 | 167 |
| 745 | MISC Reliant Tana | Spectre | A | Quantum Drive | 0.7 | 4 | 175.0 | 218 |
| 746 | MISC Reliant Tana | Zephyr | B | Quantum Drive | 0.7 | 4 | 175.0 | 184 |
| 747 | MISC Reliant Tana | Drift | C | Quantum Drive | 0.7 | 4 | 175.0 | 167 |
| 748 | Origin 300i | Spectre | A | Quantum Drive | 0.7 | 4 | 175.0 | 218 |
| 749 | Origin 300i | Zephyr | B | Quantum Drive | 0.7 | 4 | 175.0 | 184 |
| 750 | Origin 300i | Drift | C | Quantum Drive | 0.7 | 4 | 175.0 | 167 |
| 751 | Origin 325a | Spectre | A | Quantum Drive | 0.7 | 4 | 175.0 | 218 |
| 752 | Origin 325a | Zephyr | B | Quantum Drive | 0.7 | 4 | 175.0 | 184 |
| 753 | Origin 325a | Drift | C | Quantum Drive | 0.7 | 4 | 175.0 | 167 |
| 754 | Drake Cutter | Eos | C | Quantum Drive | 0.8 | 5 | 160.0 | 199 |
| 755 | Drake Cutter | Voyage | B | Quantum Drive | 0.8 | 5 | 160.0 | 208 |
| 756 | Drake Cutter | Expedition | C | Quantum Drive | 0.8 | 5 | 160.0 | 189 |
| 757 | Drake Cutter | Burst | B | Quantum Drive | 0.8 | 5 | 160.0 | 230 |
| 758 | Drake Cutter | Rush | C | Quantum Drive | 0.8 | 5 | 160.0 | 209 |
| 759 | Drake Cutter | Flood | D | Quantum Drive | 0.8 | 5 | 160.0 | 188 |
| 760 | Drake Cutter | Atlas | A | Quantum Drive | 0.8 | 5 | 160.0 | 259 |
| 761 | Drake Cutter | Siren | B | Quantum Drive | 0.8 | 5 | 160.0 | 178 |
| 762 | Drake Cutter | VK-00 | A | Quantum Drive | 0.8 | 5 | 160.0 | 210 |
| 763 | Drake Cutter | Hyperion | B | Quantum Drive | 0.8 | 5 | 160.0 | 219 |
| 764 | Drake Cutter | Beacon | C | Quantum Drive | 0.8 | 5 | 160.0 | 161 |
| 765 | Drake Cutter | FoxFire ★ | B | Quantum Drive | 0.8 | 5 | 160.0 | 263 |
| 766 | Drake Cutter | Colossus | B | Quantum Drive | 0.8 | 5 | 160.0 | 241 |
| 767 | Drake Cutter | Vulcan | D | Quantum Drive | 0.8 | 5 | 160.0 | 197 |
| 768 | Drake Cutter | LightFire | C | Quantum Drive | 0.8 | 5 | 160.0 | 239 |
| 769 | Drake Cutter | Wayfare | D | Quantum Drive | 0.8 | 5 | 160.0 | 170 |
| 770 | Drake Cutter | Goliath | C | Quantum Drive | 0.8 | 5 | 160.0 | 219 |
| 771 | Drake Cutter Rambler | Eos | C | Quantum Drive | 0.8 | 5 | 160.0 | 199 |
| 772 | Drake Cutter Rambler | Voyage | B | Quantum Drive | 0.8 | 5 | 160.0 | 208 |
| 773 | Drake Cutter Rambler | Expedition | C | Quantum Drive | 0.8 | 5 | 160.0 | 189 |
| 774 | Drake Cutter Rambler | Burst | B | Quantum Drive | 0.8 | 5 | 160.0 | 230 |
| 775 | Drake Cutter Rambler | Rush | C | Quantum Drive | 0.8 | 5 | 160.0 | 209 |
| 776 | Drake Cutter Rambler | Flood | D | Quantum Drive | 0.8 | 5 | 160.0 | 188 |
| 777 | Drake Cutter Rambler | Atlas | A | Quantum Drive | 0.8 | 5 | 160.0 | 259 |
| 778 | Drake Cutter Rambler | Siren | B | Quantum Drive | 0.8 | 5 | 160.0 | 178 |
| 779 | Drake Cutter Rambler | VK-00 | A | Quantum Drive | 0.8 | 5 | 160.0 | 210 |
| 780 | Drake Cutter Rambler | Hyperion | B | Quantum Drive | 0.8 | 5 | 160.0 | 219 |
| 781 | Drake Cutter Rambler | Beacon | C | Quantum Drive | 0.8 | 5 | 160.0 | 161 |
| 782 | Drake Cutter Rambler | FoxFire ★ | B | Quantum Drive | 0.8 | 5 | 160.0 | 263 |
| 783 | Drake Cutter Rambler | Colossus | B | Quantum Drive | 0.8 | 5 | 160.0 | 241 |
| 784 | Drake Cutter Rambler | Vulcan | D | Quantum Drive | 0.8 | 5 | 160.0 | 197 |
| 785 | Drake Cutter Rambler | LightFire | C | Quantum Drive | 0.8 | 5 | 160.0 | 239 |
| 786 | Drake Cutter Rambler | Wayfare | D | Quantum Drive | 0.8 | 5 | 160.0 | 170 |
| 787 | Drake Cutter Rambler | Goliath | C | Quantum Drive | 0.8 | 5 | 160.0 | 219 |
| 788 | MISC Reliant Sen | Eos | C | Quantum Drive | 0.8 | 5 | 160.0 | 199 |
| 789 | MISC Reliant Sen | Voyage | B | Quantum Drive | 0.8 | 5 | 160.0 | 208 |
| 790 | MISC Reliant Sen | Expedition | C | Quantum Drive | 0.8 | 5 | 160.0 | 189 |
| 791 | MISC Reliant Sen | Burst | B | Quantum Drive | 0.8 | 5 | 160.0 | 230 |
| 792 | MISC Reliant Sen | Rush | C | Quantum Drive | 0.8 | 5 | 160.0 | 209 |
| 793 | MISC Reliant Sen | Flood | D | Quantum Drive | 0.8 | 5 | 160.0 | 188 |
| 794 | MISC Reliant Sen | Atlas | A | Quantum Drive | 0.8 | 5 | 160.0 | 259 |
| 795 | MISC Reliant Sen | Siren | B | Quantum Drive | 0.8 | 5 | 160.0 | 178 |
| 796 | MISC Reliant Sen | VK-00 | A | Quantum Drive | 0.8 | 5 | 160.0 | 210 |
| 797 | MISC Reliant Sen | Hyperion | B | Quantum Drive | 0.8 | 5 | 160.0 | 219 |
| 798 | MISC Reliant Sen | Beacon | C | Quantum Drive | 0.8 | 5 | 160.0 | 161 |
| 799 | MISC Reliant Sen | FoxFire | B | Quantum Drive | 0.8 | 5 | 160.0 | 263 |
| 800 | MISC Reliant Sen | Colossus | B | Quantum Drive | 0.8 | 5 | 160.0 | 241 |
| 801 | MISC Reliant Sen | Vulcan | D | Quantum Drive | 0.8 | 5 | 160.0 | 197 |
| 802 | MISC Reliant Sen | LightFire | C | Quantum Drive | 0.8 | 5 | 160.0 | 239 |
| 803 | MISC Reliant Sen | Wayfare | D | Quantum Drive | 0.8 | 5 | 160.0 | 170 |
| 804 | MISC Reliant Sen | Goliath ★ | C | Quantum Drive | 0.8 | 5 | 160.0 | 219 |
| 805 | RSI Salvation | Eos | C | Quantum Drive | 0.8 | 5 | 160.0 | 199 |
| 806 | RSI Salvation | Voyage | B | Quantum Drive | 0.8 | 5 | 160.0 | 208 |
| 807 | RSI Salvation | Expedition | C | Quantum Drive | 0.8 | 5 | 160.0 | 189 |
| 808 | RSI Salvation | Burst | B | Quantum Drive | 0.8 | 5 | 160.0 | 230 |
| 809 | RSI Salvation | Rush | C | Quantum Drive | 0.8 | 5 | 160.0 | 209 |
| 810 | RSI Salvation | Flood | D | Quantum Drive | 0.8 | 5 | 160.0 | 188 |
| 811 | RSI Salvation | Atlas | A | Quantum Drive | 0.8 | 5 | 160.0 | 259 |
| 812 | RSI Salvation | Siren | B | Quantum Drive | 0.8 | 5 | 160.0 | 178 |
| 813 | RSI Salvation | VK-00 | A | Quantum Drive | 0.8 | 5 | 160.0 | 210 |
| 814 | RSI Salvation | Hyperion | B | Quantum Drive | 0.8 | 5 | 160.0 | 219 |
| 815 | RSI Salvation | Beacon | C | Quantum Drive | 0.8 | 5 | 160.0 | 161 |
| 816 | RSI Salvation | FoxFire | B | Quantum Drive | 0.8 | 5 | 160.0 | 263 |
| 817 | RSI Salvation | Colossus ★ | B | Quantum Drive | 0.8 | 5 | 160.0 | 241 |
| 818 | RSI Salvation | Vulcan | D | Quantum Drive | 0.8 | 5 | 160.0 | 197 |
| 819 | RSI Salvation | LightFire | C | Quantum Drive | 0.8 | 5 | 160.0 | 239 |
| 820 | RSI Salvation | Wayfare | D | Quantum Drive | 0.8 | 5 | 160.0 | 170 |
| 821 | RSI Salvation | Goliath | C | Quantum Drive | 0.8 | 5 | 160.0 | 219 |
| 822 | Aegis Avenger Stalker | Spectre | A | Quantum Drive | 0.6 | 4 | 150.0 | 218 |
| 823 | Aegis Avenger Stalker | Zephyr | B | Quantum Drive | 0.6 | 4 | 150.0 | 184 |
| 824 | Aegis Avenger Stalker | Drift | C | Quantum Drive | 0.6 | 4 | 150.0 | 167 |
| 825 | Aegis Avenger Titan | Spectre | A | Quantum Drive | 0.6 | 4 | 150.0 | 218 |
| 826 | Aegis Avenger Titan | Zephyr | B | Quantum Drive | 0.6 | 4 | 150.0 | 184 |
| 827 | Aegis Avenger Titan | Drift | C | Quantum Drive | 0.6 | 4 | 150.0 | 167 |
| 828 | Aegis Avenger Titan Renegade | Spectre | A | Quantum Drive | 0.6 | 4 | 150.0 | 218 |
| 829 | Aegis Avenger Titan Renegade | Zephyr | B | Quantum Drive | 0.6 | 4 | 150.0 | 184 |
| 830 | Aegis Avenger Titan Renegade | Drift | C | Quantum Drive | 0.6 | 4 | 150.0 | 167 |
| 831 | Aegis Avenger Warlock | Spectre | A | Quantum Drive | 0.6 | 4 | 150.0 | 218 |
| 832 | Aegis Avenger Warlock | Zephyr | B | Quantum Drive | 0.6 | 4 | 150.0 | 184 |
| 833 | Aegis Avenger Warlock | Drift | C | Quantum Drive | 0.6 | 4 | 150.0 | 167 |
| 834 | Aegis Gladius | Spectre | A | Quantum Drive | 0.6 | 4 | 150.0 | 218 |
| 835 | Aegis Gladius | Zephyr | B | Quantum Drive | 0.6 | 4 | 150.0 | 184 |
| 836 | Aegis Gladius | Drift | C | Quantum Drive | 0.6 | 4 | 150.0 | 167 |
| 837 | Aegis Gladius Valiant | Spectre | A | Quantum Drive | 0.6 | 4 | 150.0 | 218 |
| 838 | Aegis Gladius Valiant | Zephyr | B | Quantum Drive | 0.6 | 4 | 150.0 | 184 |
| 839 | Aegis Gladius Valiant | Drift | C | Quantum Drive | 0.6 | 4 | 150.0 | 167 |
| 840 | Anvil Arrow | Spectre | A | Quantum Drive | 0.6 | 4 | 150.0 | 218 |
| 841 | Anvil Arrow | Zephyr | B | Quantum Drive | 0.6 | 4 | 150.0 | 184 |
| 842 | Anvil Arrow | Drift | C | Quantum Drive | 0.6 | 4 | 150.0 | 167 |
| 843 | Anvil Hawk | Spectre | A | Quantum Drive | 0.6 | 4 | 150.0 | 218 |
| 844 | Anvil Hawk | Zephyr | B | Quantum Drive | 0.6 | 4 | 150.0 | 184 |
| 845 | Anvil Hawk | Drift | C | Quantum Drive | 0.6 | 4 | 150.0 | 167 |
| 846 | Aopoa Khartu-al | Spectre | A | Quantum Drive | 0.6 | 4 | 150.0 | 218 |
| 847 | Aopoa Khartu-al | Zephyr | B | Quantum Drive | 0.6 | 4 | 150.0 | 184 |
| 848 | Aopoa Khartu-al | Drift | C | Quantum Drive | 0.6 | 4 | 150.0 | 167 |
| 849 | C.O. Mustang Alpha | Spectre | A | Quantum Drive | 0.6 | 4 | 150.0 | 218 |
| 850 | C.O. Mustang Alpha | Zephyr | B | Quantum Drive | 0.6 | 4 | 150.0 | 184 |
| 851 | C.O. Mustang Alpha | Drift | C | Quantum Drive | 0.6 | 4 | 150.0 | 167 |
| 852 | C.O. Mustang Delta | Spectre | A | Quantum Drive | 0.6 | 4 | 150.0 | 218 |
| 853 | C.O. Mustang Delta | Zephyr | B | Quantum Drive | 0.6 | 4 | 150.0 | 184 |
| 854 | C.O. Mustang Delta | Drift | C | Quantum Drive | 0.6 | 4 | 150.0 | 167 |
| 855 | C.O. Mustang Gamma | Spectre | A | Quantum Drive | 0.6 | 4 | 150.0 | 218 |
| 856 | C.O. Mustang Gamma | Zephyr | B | Quantum Drive | 0.6 | 4 | 150.0 | 184 |
| 857 | C.O. Mustang Gamma | Drift | C | Quantum Drive | 0.6 | 4 | 150.0 | 167 |
| 858 | Esperia Blade | Spectre | A | Quantum Drive | 0.6 | 4 | 150.0 | 218 |
| 859 | Esperia Blade | Zephyr | B | Quantum Drive | 0.6 | 4 | 150.0 | 184 |
| 860 | Esperia Blade | Drift | C | Quantum Drive | 0.6 | 4 | 150.0 | 167 |
| 861 | Esperia Talon | Spectre | A | Quantum Drive | 0.6 | 4 | 150.0 | 218 |
| 862 | Esperia Talon | Zephyr | B | Quantum Drive | 0.6 | 4 | 150.0 | 184 |
| 863 | Esperia Talon | Drift ★ | C | Quantum Drive | 0.6 | 4 | 150.0 | 167 |
| 864 | Esperia Talon Shrike | Spectre | A | Quantum Drive | 0.6 | 4 | 150.0 | 218 |
| 865 | Esperia Talon Shrike | Zephyr | B | Quantum Drive | 0.6 | 4 | 150.0 | 184 |
| 866 | Esperia Talon Shrike | Drift ★ | C | Quantum Drive | 0.6 | 4 | 150.0 | 167 |
| 867 | Grey's Basher | Spectre | A | Quantum Drive | 0.6 | 4 | 150.0 | 218 |
| 868 | Grey's Basher | Zephyr | B | Quantum Drive | 0.6 | 4 | 150.0 | 184 |
| 869 | Grey's Basher | Drift | C | Quantum Drive | 0.6 | 4 | 150.0 | 167 |
| 870 | Mirai Razor | Spectre | A | Quantum Drive | 0.6 | 4 | 150.0 | 218 |
| 871 | Mirai Razor | Zephyr | B | Quantum Drive | 0.6 | 4 | 150.0 | 184 |
| 872 | Mirai Razor | Drift | C | Quantum Drive | 0.6 | 4 | 150.0 | 167 |
| 873 | Mirai Razor EX | Spectre | A | Quantum Drive | 0.6 | 4 | 150.0 | 218 |
| 874 | Mirai Razor EX | Zephyr | B | Quantum Drive | 0.6 | 4 | 150.0 | 184 |
| 875 | Mirai Razor EX | Drift | C | Quantum Drive | 0.6 | 4 | 150.0 | 167 |
| 876 | Mirai Razor LX | Spectre | A | Quantum Drive | 0.6 | 4 | 150.0 | 218 |
| 877 | Mirai Razor LX | Zephyr | B | Quantum Drive | 0.6 | 4 | 150.0 | 184 |
| 878 | Mirai Razor LX | Drift | C | Quantum Drive | 0.6 | 4 | 150.0 | 167 |
| 879 | Origin 350r | Spectre | A | Quantum Drive | 0.6 | 4 | 150.0 | 218 |
| 880 | Origin 350r | Zephyr | B | Quantum Drive | 0.6 | 4 | 150.0 | 184 |
| 881 | Origin 350r | Drift | C | Quantum Drive | 0.6 | 4 | 150.0 | 167 |
| 882 | Origin 85X Limited | Spectre | A | Quantum Drive | 0.6 | 4 | 150.0 | 218 |
| 883 | Origin 85X Limited | Zephyr | B | Quantum Drive | 0.6 | 4 | 150.0 | 184 |
| 884 | Origin 85X Limited | Drift | C | Quantum Drive | 0.6 | 4 | 150.0 | 167 |
| 885 | Origin M50 Interceptor | Spectre | A | Quantum Drive | 0.6 | 4 | 150.0 | 218 |
| 886 | Origin M50 Interceptor | Zephyr | B | Quantum Drive | 0.6 | 4 | 150.0 | 184 |
| 887 | Origin M50 Interceptor | Drift | C | Quantum Drive | 0.6 | 4 | 150.0 | 167 |
| 888 | C.O. Mustang Beta | Eos | C | Quantum Drive | 0.7 | 5 | 140.0 | 199 |
| 889 | C.O. Mustang Beta | Voyage | B | Quantum Drive | 0.7 | 5 | 140.0 | 208 |
| 890 | C.O. Mustang Beta | Expedition | C | Quantum Drive | 0.7 | 5 | 140.0 | 189 |
| 891 | C.O. Mustang Beta | Burst | B | Quantum Drive | 0.7 | 5 | 140.0 | 230 |
| 892 | C.O. Mustang Beta | Rush ★ | C | Quantum Drive | 0.7 | 5 | 140.0 | 209 |
| 893 | C.O. Mustang Beta | Flood | D | Quantum Drive | 0.7 | 5 | 140.0 | 188 |
| 894 | C.O. Mustang Beta | Atlas | A | Quantum Drive | 0.7 | 5 | 140.0 | 259 |
| 895 | C.O. Mustang Beta | Siren | B | Quantum Drive | 0.7 | 5 | 140.0 | 178 |
| 896 | C.O. Mustang Beta | VK-00 | A | Quantum Drive | 0.7 | 5 | 140.0 | 210 |
| 897 | C.O. Mustang Beta | Hyperion | B | Quantum Drive | 0.7 | 5 | 140.0 | 219 |
| 898 | C.O. Mustang Beta | Beacon | C | Quantum Drive | 0.7 | 5 | 140.0 | 161 |
| 899 | C.O. Mustang Beta | FoxFire | B | Quantum Drive | 0.7 | 5 | 140.0 | 263 |
| 900 | C.O. Mustang Beta | Colossus | B | Quantum Drive | 0.7 | 5 | 140.0 | 241 |
| 901 | C.O. Mustang Beta | Vulcan | D | Quantum Drive | 0.7 | 5 | 140.0 | 197 |
| 902 | C.O. Mustang Beta | LightFire | C | Quantum Drive | 0.7 | 5 | 140.0 | 239 |
| 903 | C.O. Mustang Beta | Wayfare | D | Quantum Drive | 0.7 | 5 | 140.0 | 170 |
| 904 | C.O. Mustang Beta | Goliath | C | Quantum Drive | 0.7 | 5 | 140.0 | 219 |
| 905 | Drake Buccaneer | Eos | C | Quantum Drive | 0.7 | 5 | 140.0 | 199 |
| 906 | Drake Buccaneer | Voyage | B | Quantum Drive | 0.7 | 5 | 140.0 | 208 |
| 907 | Drake Buccaneer | Expedition | C | Quantum Drive | 0.7 | 5 | 140.0 | 189 |
| 908 | Drake Buccaneer | Burst | B | Quantum Drive | 0.7 | 5 | 140.0 | 230 |
| 909 | Drake Buccaneer | Rush ★ | C | Quantum Drive | 0.7 | 5 | 140.0 | 209 |
| 910 | Drake Buccaneer | Flood | D | Quantum Drive | 0.7 | 5 | 140.0 | 188 |
| 911 | Drake Buccaneer | Atlas | A | Quantum Drive | 0.7 | 5 | 140.0 | 259 |
| 912 | Drake Buccaneer | Siren | B | Quantum Drive | 0.7 | 5 | 140.0 | 178 |
| 913 | Drake Buccaneer | VK-00 | A | Quantum Drive | 0.7 | 5 | 140.0 | 210 |
| 914 | Drake Buccaneer | Hyperion | B | Quantum Drive | 0.7 | 5 | 140.0 | 219 |
| 915 | Drake Buccaneer | Beacon | C | Quantum Drive | 0.7 | 5 | 140.0 | 161 |
| 916 | Drake Buccaneer | FoxFire | B | Quantum Drive | 0.7 | 5 | 140.0 | 263 |
| 917 | Drake Buccaneer | Colossus | B | Quantum Drive | 0.7 | 5 | 140.0 | 241 |
| 918 | Drake Buccaneer | Vulcan | D | Quantum Drive | 0.7 | 5 | 140.0 | 197 |
| 919 | Drake Buccaneer | LightFire | C | Quantum Drive | 0.7 | 5 | 140.0 | 239 |
| 920 | Drake Buccaneer | Wayfare | D | Quantum Drive | 0.7 | 5 | 140.0 | 170 |
| 921 | Drake Buccaneer | Goliath | C | Quantum Drive | 0.7 | 5 | 140.0 | 219 |
| 922 | MISC Reliant Kore | Eos | C | Quantum Drive | 0.7 | 5 | 140.0 | 199 |
| 923 | MISC Reliant Kore | Voyage | B | Quantum Drive | 0.7 | 5 | 140.0 | 208 |
| 924 | MISC Reliant Kore | Expedition | C | Quantum Drive | 0.7 | 5 | 140.0 | 189 |
| 925 | MISC Reliant Kore | Burst | B | Quantum Drive | 0.7 | 5 | 140.0 | 230 |
| 926 | MISC Reliant Kore | Rush ★ | C | Quantum Drive | 0.7 | 5 | 140.0 | 209 |
| 927 | MISC Reliant Kore | Flood | D | Quantum Drive | 0.7 | 5 | 140.0 | 188 |
| 928 | MISC Reliant Kore | Atlas | A | Quantum Drive | 0.7 | 5 | 140.0 | 259 |
| 929 | MISC Reliant Kore | Siren | B | Quantum Drive | 0.7 | 5 | 140.0 | 178 |
| 930 | MISC Reliant Kore | VK-00 | A | Quantum Drive | 0.7 | 5 | 140.0 | 210 |
| 931 | MISC Reliant Kore | Hyperion | B | Quantum Drive | 0.7 | 5 | 140.0 | 219 |
| 932 | MISC Reliant Kore | Beacon | C | Quantum Drive | 0.7 | 5 | 140.0 | 161 |
| 933 | MISC Reliant Kore | FoxFire | B | Quantum Drive | 0.7 | 5 | 140.0 | 263 |
| 934 | MISC Reliant Kore | Colossus | B | Quantum Drive | 0.7 | 5 | 140.0 | 241 |
| 935 | MISC Reliant Kore | Vulcan | D | Quantum Drive | 0.7 | 5 | 140.0 | 197 |
| 936 | MISC Reliant Kore | LightFire | C | Quantum Drive | 0.7 | 5 | 140.0 | 239 |
| 937 | MISC Reliant Kore | Wayfare | D | Quantum Drive | 0.7 | 5 | 140.0 | 170 |
| 938 | MISC Reliant Kore | Goliath | C | Quantum Drive | 0.7 | 5 | 140.0 | 219 |
| 939 | MISC Reliant Mako | Eos | C | Quantum Drive | 0.7 | 5 | 140.0 | 199 |
| 940 | MISC Reliant Mako | Voyage | B | Quantum Drive | 0.7 | 5 | 140.0 | 208 |
| 941 | MISC Reliant Mako | Expedition | C | Quantum Drive | 0.7 | 5 | 140.0 | 189 |
| 942 | MISC Reliant Mako | Burst | B | Quantum Drive | 0.7 | 5 | 140.0 | 230 |
| 943 | MISC Reliant Mako | Rush | C | Quantum Drive | 0.7 | 5 | 140.0 | 209 |
| 944 | MISC Reliant Mako | Flood | D | Quantum Drive | 0.7 | 5 | 140.0 | 188 |
| 945 | MISC Reliant Mako | Atlas | A | Quantum Drive | 0.7 | 5 | 140.0 | 259 |
| 946 | MISC Reliant Mako | Siren | B | Quantum Drive | 0.7 | 5 | 140.0 | 178 |
| 947 | MISC Reliant Mako | VK-00 | A | Quantum Drive | 0.7 | 5 | 140.0 | 210 |
| 948 | MISC Reliant Mako | Hyperion | B | Quantum Drive | 0.7 | 5 | 140.0 | 219 |
| 949 | MISC Reliant Mako | Beacon | C | Quantum Drive | 0.7 | 5 | 140.0 | 161 |
| 950 | MISC Reliant Mako | FoxFire | B | Quantum Drive | 0.7 | 5 | 140.0 | 263 |
| 951 | MISC Reliant Mako | Colossus | B | Quantum Drive | 0.7 | 5 | 140.0 | 241 |
| 952 | MISC Reliant Mako | Vulcan | D | Quantum Drive | 0.7 | 5 | 140.0 | 197 |
| 953 | MISC Reliant Mako | LightFire | C | Quantum Drive | 0.7 | 5 | 140.0 | 239 |
| 954 | MISC Reliant Mako | Wayfare | D | Quantum Drive | 0.7 | 5 | 140.0 | 170 |
| 955 | MISC Reliant Mako | Goliath | C | Quantum Drive | 0.7 | 5 | 140.0 | 219 |
| 956 | MISC Reliant Tana | Eos | C | Quantum Drive | 0.7 | 5 | 140.0 | 199 |
| 957 | MISC Reliant Tana | Voyage | B | Quantum Drive | 0.7 | 5 | 140.0 | 208 |
| 958 | MISC Reliant Tana | Expedition | C | Quantum Drive | 0.7 | 5 | 140.0 | 189 |
| 959 | MISC Reliant Tana | Burst | B | Quantum Drive | 0.7 | 5 | 140.0 | 230 |
| 960 | MISC Reliant Tana | Rush | C | Quantum Drive | 0.7 | 5 | 140.0 | 209 |
| 961 | MISC Reliant Tana | Flood | D | Quantum Drive | 0.7 | 5 | 140.0 | 188 |
| 962 | MISC Reliant Tana | Atlas | A | Quantum Drive | 0.7 | 5 | 140.0 | 259 |
| 963 | MISC Reliant Tana | Siren | B | Quantum Drive | 0.7 | 5 | 140.0 | 178 |
| 964 | MISC Reliant Tana | VK-00 | A | Quantum Drive | 0.7 | 5 | 140.0 | 210 |
| 965 | MISC Reliant Tana | Hyperion | B | Quantum Drive | 0.7 | 5 | 140.0 | 219 |
| 966 | MISC Reliant Tana | Beacon ★ | C | Quantum Drive | 0.7 | 5 | 140.0 | 161 |
| 967 | MISC Reliant Tana | FoxFire | B | Quantum Drive | 0.7 | 5 | 140.0 | 263 |
| 968 | MISC Reliant Tana | Colossus | B | Quantum Drive | 0.7 | 5 | 140.0 | 241 |
| 969 | MISC Reliant Tana | Vulcan | D | Quantum Drive | 0.7 | 5 | 140.0 | 197 |
| 970 | MISC Reliant Tana | LightFire | C | Quantum Drive | 0.7 | 5 | 140.0 | 239 |
| 971 | MISC Reliant Tana | Wayfare | D | Quantum Drive | 0.7 | 5 | 140.0 | 170 |
| 972 | MISC Reliant Tana | Goliath | C | Quantum Drive | 0.7 | 5 | 140.0 | 219 |
| 973 | Origin 300i | Eos | C | Quantum Drive | 0.7 | 5 | 140.0 | 199 |
| 974 | Origin 300i | Voyage | B | Quantum Drive | 0.7 | 5 | 140.0 | 208 |
| 975 | Origin 300i | Expedition ★ | C | Quantum Drive | 0.7 | 5 | 140.0 | 189 |
| 976 | Origin 300i | Burst | B | Quantum Drive | 0.7 | 5 | 140.0 | 230 |
| 977 | Origin 300i | Rush | C | Quantum Drive | 0.7 | 5 | 140.0 | 209 |
| 978 | Origin 300i | Flood | D | Quantum Drive | 0.7 | 5 | 140.0 | 188 |
| 979 | Origin 300i | Atlas | A | Quantum Drive | 0.7 | 5 | 140.0 | 259 |
| 980 | Origin 300i | Siren | B | Quantum Drive | 0.7 | 5 | 140.0 | 178 |
| 981 | Origin 300i | VK-00 | A | Quantum Drive | 0.7 | 5 | 140.0 | 210 |
| 982 | Origin 300i | Hyperion | B | Quantum Drive | 0.7 | 5 | 140.0 | 219 |
| 983 | Origin 300i | Beacon | C | Quantum Drive | 0.7 | 5 | 140.0 | 161 |
| 984 | Origin 300i | FoxFire | B | Quantum Drive | 0.7 | 5 | 140.0 | 263 |
| 985 | Origin 300i | Colossus | B | Quantum Drive | 0.7 | 5 | 140.0 | 241 |
| 986 | Origin 300i | Vulcan | D | Quantum Drive | 0.7 | 5 | 140.0 | 197 |
| 987 | Origin 300i | LightFire | C | Quantum Drive | 0.7 | 5 | 140.0 | 239 |
| 988 | Origin 300i | Wayfare | D | Quantum Drive | 0.7 | 5 | 140.0 | 170 |
| 989 | Origin 300i | Goliath | C | Quantum Drive | 0.7 | 5 | 140.0 | 219 |
| 990 | Origin 325a | Eos | C | Quantum Drive | 0.7 | 5 | 140.0 | 199 |
| 991 | Origin 325a | Voyage | B | Quantum Drive | 0.7 | 5 | 140.0 | 208 |
| 992 | Origin 325a | Expedition | C | Quantum Drive | 0.7 | 5 | 140.0 | 189 |
| 993 | Origin 325a | Burst | B | Quantum Drive | 0.7 | 5 | 140.0 | 230 |
| 994 | Origin 325a | Rush | C | Quantum Drive | 0.7 | 5 | 140.0 | 209 |
| 995 | Origin 325a | Flood | D | Quantum Drive | 0.7 | 5 | 140.0 | 188 |
| 996 | Origin 325a | Atlas | A | Quantum Drive | 0.7 | 5 | 140.0 | 259 |
| 997 | Origin 325a | Siren | B | Quantum Drive | 0.7 | 5 | 140.0 | 178 |
| 998 | Origin 325a | VK-00 | A | Quantum Drive | 0.7 | 5 | 140.0 | 210 |
| 999 | Origin 325a | Hyperion | B | Quantum Drive | 0.7 | 5 | 140.0 | 219 |
| 1000 | Origin 325a | Beacon ★ | C | Quantum Drive | 0.7 | 5 | 140.0 | 161 |
| 1001 | Origin 325a | FoxFire | B | Quantum Drive | 0.7 | 5 | 140.0 | 263 |
| 1002 | Origin 325a | Colossus | B | Quantum Drive | 0.7 | 5 | 140.0 | 241 |
| 1003 | Origin 325a | Vulcan | D | Quantum Drive | 0.7 | 5 | 140.0 | 197 |
| 1004 | Origin 325a | LightFire | C | Quantum Drive | 0.7 | 5 | 140.0 | 239 |
| 1005 | Origin 325a | Wayfare | D | Quantum Drive | 0.7 | 5 | 140.0 | 170 |
| 1006 | Origin 325a | Goliath | C | Quantum Drive | 0.7 | 5 | 140.0 | 219 |
| 1007 | Aegis Avenger Stalker | Eos | C | Quantum Drive | 0.6 | 5 | 120.0 | 199 |
| 1008 | Aegis Avenger Stalker | Voyage | B | Quantum Drive | 0.6 | 5 | 120.0 | 208 |
| 1009 | Aegis Avenger Stalker | Expedition ★ | C | Quantum Drive | 0.6 | 5 | 120.0 | 189 |
| 1010 | Aegis Avenger Stalker | Burst | B | Quantum Drive | 0.6 | 5 | 120.0 | 230 |
| 1011 | Aegis Avenger Stalker | Rush | C | Quantum Drive | 0.6 | 5 | 120.0 | 209 |
| 1012 | Aegis Avenger Stalker | Flood | D | Quantum Drive | 0.6 | 5 | 120.0 | 188 |
| 1013 | Aegis Avenger Stalker | Atlas | A | Quantum Drive | 0.6 | 5 | 120.0 | 259 |
| 1014 | Aegis Avenger Stalker | Siren | B | Quantum Drive | 0.6 | 5 | 120.0 | 178 |
| 1015 | Aegis Avenger Stalker | VK-00 | A | Quantum Drive | 0.6 | 5 | 120.0 | 210 |
| 1016 | Aegis Avenger Stalker | Hyperion | B | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1017 | Aegis Avenger Stalker | Beacon | C | Quantum Drive | 0.6 | 5 | 120.0 | 161 |
| 1018 | Aegis Avenger Stalker | FoxFire | B | Quantum Drive | 0.6 | 5 | 120.0 | 263 |
| 1019 | Aegis Avenger Stalker | Colossus | B | Quantum Drive | 0.6 | 5 | 120.0 | 241 |
| 1020 | Aegis Avenger Stalker | Vulcan | D | Quantum Drive | 0.6 | 5 | 120.0 | 197 |
| 1021 | Aegis Avenger Stalker | LightFire | C | Quantum Drive | 0.6 | 5 | 120.0 | 239 |
| 1022 | Aegis Avenger Stalker | Wayfare | D | Quantum Drive | 0.6 | 5 | 120.0 | 170 |
| 1023 | Aegis Avenger Stalker | Goliath | C | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1024 | Aegis Avenger Titan | Eos | C | Quantum Drive | 0.6 | 5 | 120.0 | 199 |
| 1025 | Aegis Avenger Titan | Voyage | B | Quantum Drive | 0.6 | 5 | 120.0 | 208 |
| 1026 | Aegis Avenger Titan | Expedition ★ | C | Quantum Drive | 0.6 | 5 | 120.0 | 189 |
| 1027 | Aegis Avenger Titan | Burst | B | Quantum Drive | 0.6 | 5 | 120.0 | 230 |
| 1028 | Aegis Avenger Titan | Rush | C | Quantum Drive | 0.6 | 5 | 120.0 | 209 |
| 1029 | Aegis Avenger Titan | Flood | D | Quantum Drive | 0.6 | 5 | 120.0 | 188 |
| 1030 | Aegis Avenger Titan | Atlas | A | Quantum Drive | 0.6 | 5 | 120.0 | 259 |
| 1031 | Aegis Avenger Titan | Siren | B | Quantum Drive | 0.6 | 5 | 120.0 | 178 |
| 1032 | Aegis Avenger Titan | VK-00 | A | Quantum Drive | 0.6 | 5 | 120.0 | 210 |
| 1033 | Aegis Avenger Titan | Hyperion | B | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1034 | Aegis Avenger Titan | Beacon | C | Quantum Drive | 0.6 | 5 | 120.0 | 161 |
| 1035 | Aegis Avenger Titan | FoxFire | B | Quantum Drive | 0.6 | 5 | 120.0 | 263 |
| 1036 | Aegis Avenger Titan | Colossus | B | Quantum Drive | 0.6 | 5 | 120.0 | 241 |
| 1037 | Aegis Avenger Titan | Vulcan | D | Quantum Drive | 0.6 | 5 | 120.0 | 197 |
| 1038 | Aegis Avenger Titan | LightFire | C | Quantum Drive | 0.6 | 5 | 120.0 | 239 |
| 1039 | Aegis Avenger Titan | Wayfare | D | Quantum Drive | 0.6 | 5 | 120.0 | 170 |
| 1040 | Aegis Avenger Titan | Goliath | C | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1041 | Aegis Avenger Titan Renegade | Eos | C | Quantum Drive | 0.6 | 5 | 120.0 | 199 |
| 1042 | Aegis Avenger Titan Renegade | Voyage | B | Quantum Drive | 0.6 | 5 | 120.0 | 208 |
| 1043 | Aegis Avenger Titan Renegade | Expedition ★ | C | Quantum Drive | 0.6 | 5 | 120.0 | 189 |
| 1044 | Aegis Avenger Titan Renegade | Burst | B | Quantum Drive | 0.6 | 5 | 120.0 | 230 |
| 1045 | Aegis Avenger Titan Renegade | Rush | C | Quantum Drive | 0.6 | 5 | 120.0 | 209 |
| 1046 | Aegis Avenger Titan Renegade | Flood | D | Quantum Drive | 0.6 | 5 | 120.0 | 188 |
| 1047 | Aegis Avenger Titan Renegade | Atlas | A | Quantum Drive | 0.6 | 5 | 120.0 | 259 |
| 1048 | Aegis Avenger Titan Renegade | Siren | B | Quantum Drive | 0.6 | 5 | 120.0 | 178 |
| 1049 | Aegis Avenger Titan Renegade | VK-00 | A | Quantum Drive | 0.6 | 5 | 120.0 | 210 |
| 1050 | Aegis Avenger Titan Renegade | Hyperion | B | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1051 | Aegis Avenger Titan Renegade | Beacon | C | Quantum Drive | 0.6 | 5 | 120.0 | 161 |
| 1052 | Aegis Avenger Titan Renegade | FoxFire | B | Quantum Drive | 0.6 | 5 | 120.0 | 263 |
| 1053 | Aegis Avenger Titan Renegade | Colossus | B | Quantum Drive | 0.6 | 5 | 120.0 | 241 |
| 1054 | Aegis Avenger Titan Renegade | Vulcan | D | Quantum Drive | 0.6 | 5 | 120.0 | 197 |
| 1055 | Aegis Avenger Titan Renegade | LightFire | C | Quantum Drive | 0.6 | 5 | 120.0 | 239 |
| 1056 | Aegis Avenger Titan Renegade | Wayfare | D | Quantum Drive | 0.6 | 5 | 120.0 | 170 |
| 1057 | Aegis Avenger Titan Renegade | Goliath | C | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1058 | Aegis Avenger Warlock | Eos | C | Quantum Drive | 0.6 | 5 | 120.0 | 199 |
| 1059 | Aegis Avenger Warlock | Voyage | B | Quantum Drive | 0.6 | 5 | 120.0 | 208 |
| 1060 | Aegis Avenger Warlock | Expedition ★ | C | Quantum Drive | 0.6 | 5 | 120.0 | 189 |
| 1061 | Aegis Avenger Warlock | Burst | B | Quantum Drive | 0.6 | 5 | 120.0 | 230 |
| 1062 | Aegis Avenger Warlock | Rush | C | Quantum Drive | 0.6 | 5 | 120.0 | 209 |
| 1063 | Aegis Avenger Warlock | Flood | D | Quantum Drive | 0.6 | 5 | 120.0 | 188 |
| 1064 | Aegis Avenger Warlock | Atlas | A | Quantum Drive | 0.6 | 5 | 120.0 | 259 |
| 1065 | Aegis Avenger Warlock | Siren | B | Quantum Drive | 0.6 | 5 | 120.0 | 178 |
| 1066 | Aegis Avenger Warlock | VK-00 | A | Quantum Drive | 0.6 | 5 | 120.0 | 210 |
| 1067 | Aegis Avenger Warlock | Hyperion | B | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1068 | Aegis Avenger Warlock | Beacon | C | Quantum Drive | 0.6 | 5 | 120.0 | 161 |
| 1069 | Aegis Avenger Warlock | FoxFire | B | Quantum Drive | 0.6 | 5 | 120.0 | 263 |
| 1070 | Aegis Avenger Warlock | Colossus | B | Quantum Drive | 0.6 | 5 | 120.0 | 241 |
| 1071 | Aegis Avenger Warlock | Vulcan | D | Quantum Drive | 0.6 | 5 | 120.0 | 197 |
| 1072 | Aegis Avenger Warlock | LightFire | C | Quantum Drive | 0.6 | 5 | 120.0 | 239 |
| 1073 | Aegis Avenger Warlock | Wayfare | D | Quantum Drive | 0.6 | 5 | 120.0 | 170 |
| 1074 | Aegis Avenger Warlock | Goliath | C | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1075 | Aegis Gladius | Eos | C | Quantum Drive | 0.6 | 5 | 120.0 | 199 |
| 1076 | Aegis Gladius | Voyage | B | Quantum Drive | 0.6 | 5 | 120.0 | 208 |
| 1077 | Aegis Gladius | Expedition | C | Quantum Drive | 0.6 | 5 | 120.0 | 189 |
| 1078 | Aegis Gladius | Burst | B | Quantum Drive | 0.6 | 5 | 120.0 | 230 |
| 1079 | Aegis Gladius | Rush | C | Quantum Drive | 0.6 | 5 | 120.0 | 209 |
| 1080 | Aegis Gladius | Flood | D | Quantum Drive | 0.6 | 5 | 120.0 | 188 |
| 1081 | Aegis Gladius | Atlas | A | Quantum Drive | 0.6 | 5 | 120.0 | 259 |
| 1082 | Aegis Gladius | Siren | B | Quantum Drive | 0.6 | 5 | 120.0 | 178 |
| 1083 | Aegis Gladius | VK-00 | A | Quantum Drive | 0.6 | 5 | 120.0 | 210 |
| 1084 | Aegis Gladius | Hyperion | B | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1085 | Aegis Gladius | Beacon ★ | C | Quantum Drive | 0.6 | 5 | 120.0 | 161 |
| 1086 | Aegis Gladius | FoxFire | B | Quantum Drive | 0.6 | 5 | 120.0 | 263 |
| 1087 | Aegis Gladius | Colossus | B | Quantum Drive | 0.6 | 5 | 120.0 | 241 |
| 1088 | Aegis Gladius | Vulcan | D | Quantum Drive | 0.6 | 5 | 120.0 | 197 |
| 1089 | Aegis Gladius | LightFire | C | Quantum Drive | 0.6 | 5 | 120.0 | 239 |
| 1090 | Aegis Gladius | Wayfare | D | Quantum Drive | 0.6 | 5 | 120.0 | 170 |
| 1091 | Aegis Gladius | Goliath | C | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1092 | Aegis Gladius Valiant | Eos | C | Quantum Drive | 0.6 | 5 | 120.0 | 199 |
| 1093 | Aegis Gladius Valiant | Voyage | B | Quantum Drive | 0.6 | 5 | 120.0 | 208 |
| 1094 | Aegis Gladius Valiant | Expedition | C | Quantum Drive | 0.6 | 5 | 120.0 | 189 |
| 1095 | Aegis Gladius Valiant | Burst | B | Quantum Drive | 0.6 | 5 | 120.0 | 230 |
| 1096 | Aegis Gladius Valiant | Rush | C | Quantum Drive | 0.6 | 5 | 120.0 | 209 |
| 1097 | Aegis Gladius Valiant | Flood | D | Quantum Drive | 0.6 | 5 | 120.0 | 188 |
| 1098 | Aegis Gladius Valiant | Atlas | A | Quantum Drive | 0.6 | 5 | 120.0 | 259 |
| 1099 | Aegis Gladius Valiant | Siren | B | Quantum Drive | 0.6 | 5 | 120.0 | 178 |
| 1100 | Aegis Gladius Valiant | VK-00 | A | Quantum Drive | 0.6 | 5 | 120.0 | 210 |
| 1101 | Aegis Gladius Valiant | Hyperion | B | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1102 | Aegis Gladius Valiant | Beacon ★ | C | Quantum Drive | 0.6 | 5 | 120.0 | 161 |
| 1103 | Aegis Gladius Valiant | FoxFire | B | Quantum Drive | 0.6 | 5 | 120.0 | 263 |
| 1104 | Aegis Gladius Valiant | Colossus | B | Quantum Drive | 0.6 | 5 | 120.0 | 241 |
| 1105 | Aegis Gladius Valiant | Vulcan | D | Quantum Drive | 0.6 | 5 | 120.0 | 197 |
| 1106 | Aegis Gladius Valiant | LightFire | C | Quantum Drive | 0.6 | 5 | 120.0 | 239 |
| 1107 | Aegis Gladius Valiant | Wayfare | D | Quantum Drive | 0.6 | 5 | 120.0 | 170 |
| 1108 | Aegis Gladius Valiant | Goliath | C | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1109 | Anvil Arrow | Eos | C | Quantum Drive | 0.6 | 5 | 120.0 | 199 |
| 1110 | Anvil Arrow | Voyage | B | Quantum Drive | 0.6 | 5 | 120.0 | 208 |
| 1111 | Anvil Arrow | Expedition | C | Quantum Drive | 0.6 | 5 | 120.0 | 189 |
| 1112 | Anvil Arrow | Burst | B | Quantum Drive | 0.6 | 5 | 120.0 | 230 |
| 1113 | Anvil Arrow | Rush | C | Quantum Drive | 0.6 | 5 | 120.0 | 209 |
| 1114 | Anvil Arrow | Flood | D | Quantum Drive | 0.6 | 5 | 120.0 | 188 |
| 1115 | Anvil Arrow | Atlas | A | Quantum Drive | 0.6 | 5 | 120.0 | 259 |
| 1116 | Anvil Arrow | Siren | B | Quantum Drive | 0.6 | 5 | 120.0 | 178 |
| 1117 | Anvil Arrow | VK-00 | A | Quantum Drive | 0.6 | 5 | 120.0 | 210 |
| 1118 | Anvil Arrow | Hyperion | B | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1119 | Anvil Arrow | Beacon ★ | C | Quantum Drive | 0.6 | 5 | 120.0 | 161 |
| 1120 | Anvil Arrow | FoxFire | B | Quantum Drive | 0.6 | 5 | 120.0 | 263 |
| 1121 | Anvil Arrow | Colossus | B | Quantum Drive | 0.6 | 5 | 120.0 | 241 |
| 1122 | Anvil Arrow | Vulcan | D | Quantum Drive | 0.6 | 5 | 120.0 | 197 |
| 1123 | Anvil Arrow | LightFire | C | Quantum Drive | 0.6 | 5 | 120.0 | 239 |
| 1124 | Anvil Arrow | Wayfare | D | Quantum Drive | 0.6 | 5 | 120.0 | 170 |
| 1125 | Anvil Arrow | Goliath | C | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1126 | Anvil Hawk | Eos | C | Quantum Drive | 0.6 | 5 | 120.0 | 199 |
| 1127 | Anvil Hawk | Voyage | B | Quantum Drive | 0.6 | 5 | 120.0 | 208 |
| 1128 | Anvil Hawk | Expedition | C | Quantum Drive | 0.6 | 5 | 120.0 | 189 |
| 1129 | Anvil Hawk | Burst | B | Quantum Drive | 0.6 | 5 | 120.0 | 230 |
| 1130 | Anvil Hawk | Rush ★ | C | Quantum Drive | 0.6 | 5 | 120.0 | 209 |
| 1131 | Anvil Hawk | Flood | D | Quantum Drive | 0.6 | 5 | 120.0 | 188 |
| 1132 | Anvil Hawk | Atlas | A | Quantum Drive | 0.6 | 5 | 120.0 | 259 |
| 1133 | Anvil Hawk | Siren | B | Quantum Drive | 0.6 | 5 | 120.0 | 178 |
| 1134 | Anvil Hawk | VK-00 | A | Quantum Drive | 0.6 | 5 | 120.0 | 210 |
| 1135 | Anvil Hawk | Hyperion | B | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1136 | Anvil Hawk | Beacon | C | Quantum Drive | 0.6 | 5 | 120.0 | 161 |
| 1137 | Anvil Hawk | FoxFire | B | Quantum Drive | 0.6 | 5 | 120.0 | 263 |
| 1138 | Anvil Hawk | Colossus | B | Quantum Drive | 0.6 | 5 | 120.0 | 241 |
| 1139 | Anvil Hawk | Vulcan | D | Quantum Drive | 0.6 | 5 | 120.0 | 197 |
| 1140 | Anvil Hawk | LightFire | C | Quantum Drive | 0.6 | 5 | 120.0 | 239 |
| 1141 | Anvil Hawk | Wayfare | D | Quantum Drive | 0.6 | 5 | 120.0 | 170 |
| 1142 | Anvil Hawk | Goliath | C | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1143 | Aopoa Khartu-al | Eos ★ | C | Quantum Drive | 0.6 | 5 | 120.0 | 199 |
| 1144 | Aopoa Khartu-al | Voyage | B | Quantum Drive | 0.6 | 5 | 120.0 | 208 |
| 1145 | Aopoa Khartu-al | Expedition | C | Quantum Drive | 0.6 | 5 | 120.0 | 189 |
| 1146 | Aopoa Khartu-al | Burst | B | Quantum Drive | 0.6 | 5 | 120.0 | 230 |
| 1147 | Aopoa Khartu-al | Rush | C | Quantum Drive | 0.6 | 5 | 120.0 | 209 |
| 1148 | Aopoa Khartu-al | Flood | D | Quantum Drive | 0.6 | 5 | 120.0 | 188 |
| 1149 | Aopoa Khartu-al | Atlas | A | Quantum Drive | 0.6 | 5 | 120.0 | 259 |
| 1150 | Aopoa Khartu-al | Siren | B | Quantum Drive | 0.6 | 5 | 120.0 | 178 |
| 1151 | Aopoa Khartu-al | VK-00 | A | Quantum Drive | 0.6 | 5 | 120.0 | 210 |
| 1152 | Aopoa Khartu-al | Hyperion | B | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1153 | Aopoa Khartu-al | Beacon | C | Quantum Drive | 0.6 | 5 | 120.0 | 161 |
| 1154 | Aopoa Khartu-al | FoxFire | B | Quantum Drive | 0.6 | 5 | 120.0 | 263 |
| 1155 | Aopoa Khartu-al | Colossus | B | Quantum Drive | 0.6 | 5 | 120.0 | 241 |
| 1156 | Aopoa Khartu-al | Vulcan | D | Quantum Drive | 0.6 | 5 | 120.0 | 197 |
| 1157 | Aopoa Khartu-al | LightFire | C | Quantum Drive | 0.6 | 5 | 120.0 | 239 |
| 1158 | Aopoa Khartu-al | Wayfare | D | Quantum Drive | 0.6 | 5 | 120.0 | 170 |
| 1159 | Aopoa Khartu-al | Goliath | C | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1160 | C.O. Mustang Alpha | Eos | C | Quantum Drive | 0.6 | 5 | 120.0 | 199 |
| 1161 | C.O. Mustang Alpha | Voyage | B | Quantum Drive | 0.6 | 5 | 120.0 | 208 |
| 1162 | C.O. Mustang Alpha | Expedition | C | Quantum Drive | 0.6 | 5 | 120.0 | 189 |
| 1163 | C.O. Mustang Alpha | Burst | B | Quantum Drive | 0.6 | 5 | 120.0 | 230 |
| 1164 | C.O. Mustang Alpha | Rush ★ | C | Quantum Drive | 0.6 | 5 | 120.0 | 209 |
| 1165 | C.O. Mustang Alpha | Flood | D | Quantum Drive | 0.6 | 5 | 120.0 | 188 |
| 1166 | C.O. Mustang Alpha | Atlas | A | Quantum Drive | 0.6 | 5 | 120.0 | 259 |
| 1167 | C.O. Mustang Alpha | Siren | B | Quantum Drive | 0.6 | 5 | 120.0 | 178 |
| 1168 | C.O. Mustang Alpha | VK-00 | A | Quantum Drive | 0.6 | 5 | 120.0 | 210 |
| 1169 | C.O. Mustang Alpha | Hyperion | B | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1170 | C.O. Mustang Alpha | Beacon | C | Quantum Drive | 0.6 | 5 | 120.0 | 161 |
| 1171 | C.O. Mustang Alpha | FoxFire | B | Quantum Drive | 0.6 | 5 | 120.0 | 263 |
| 1172 | C.O. Mustang Alpha | Colossus | B | Quantum Drive | 0.6 | 5 | 120.0 | 241 |
| 1173 | C.O. Mustang Alpha | Vulcan | D | Quantum Drive | 0.6 | 5 | 120.0 | 197 |
| 1174 | C.O. Mustang Alpha | LightFire | C | Quantum Drive | 0.6 | 5 | 120.0 | 239 |
| 1175 | C.O. Mustang Alpha | Wayfare | D | Quantum Drive | 0.6 | 5 | 120.0 | 170 |
| 1176 | C.O. Mustang Alpha | Goliath | C | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1177 | C.O. Mustang Delta | Eos | C | Quantum Drive | 0.6 | 5 | 120.0 | 199 |
| 1178 | C.O. Mustang Delta | Voyage | B | Quantum Drive | 0.6 | 5 | 120.0 | 208 |
| 1179 | C.O. Mustang Delta | Expedition | C | Quantum Drive | 0.6 | 5 | 120.0 | 189 |
| 1180 | C.O. Mustang Delta | Burst | B | Quantum Drive | 0.6 | 5 | 120.0 | 230 |
| 1181 | C.O. Mustang Delta | Rush ★ | C | Quantum Drive | 0.6 | 5 | 120.0 | 209 |
| 1182 | C.O. Mustang Delta | Flood | D | Quantum Drive | 0.6 | 5 | 120.0 | 188 |
| 1183 | C.O. Mustang Delta | Atlas | A | Quantum Drive | 0.6 | 5 | 120.0 | 259 |
| 1184 | C.O. Mustang Delta | Siren | B | Quantum Drive | 0.6 | 5 | 120.0 | 178 |
| 1185 | C.O. Mustang Delta | VK-00 | A | Quantum Drive | 0.6 | 5 | 120.0 | 210 |
| 1186 | C.O. Mustang Delta | Hyperion | B | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1187 | C.O. Mustang Delta | Beacon | C | Quantum Drive | 0.6 | 5 | 120.0 | 161 |
| 1188 | C.O. Mustang Delta | FoxFire | B | Quantum Drive | 0.6 | 5 | 120.0 | 263 |
| 1189 | C.O. Mustang Delta | Colossus | B | Quantum Drive | 0.6 | 5 | 120.0 | 241 |
| 1190 | C.O. Mustang Delta | Vulcan | D | Quantum Drive | 0.6 | 5 | 120.0 | 197 |
| 1191 | C.O. Mustang Delta | LightFire | C | Quantum Drive | 0.6 | 5 | 120.0 | 239 |
| 1192 | C.O. Mustang Delta | Wayfare | D | Quantum Drive | 0.6 | 5 | 120.0 | 170 |
| 1193 | C.O. Mustang Delta | Goliath | C | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1194 | C.O. Mustang Gamma | Eos | C | Quantum Drive | 0.6 | 5 | 120.0 | 199 |
| 1195 | C.O. Mustang Gamma | Voyage | B | Quantum Drive | 0.6 | 5 | 120.0 | 208 |
| 1196 | C.O. Mustang Gamma | Expedition | C | Quantum Drive | 0.6 | 5 | 120.0 | 189 |
| 1197 | C.O. Mustang Gamma | Burst | B | Quantum Drive | 0.6 | 5 | 120.0 | 230 |
| 1198 | C.O. Mustang Gamma | Rush ★ | C | Quantum Drive | 0.6 | 5 | 120.0 | 209 |
| 1199 | C.O. Mustang Gamma | Flood | D | Quantum Drive | 0.6 | 5 | 120.0 | 188 |
| 1200 | C.O. Mustang Gamma | Atlas | A | Quantum Drive | 0.6 | 5 | 120.0 | 259 |
| 1201 | C.O. Mustang Gamma | Siren | B | Quantum Drive | 0.6 | 5 | 120.0 | 178 |
| 1202 | C.O. Mustang Gamma | VK-00 | A | Quantum Drive | 0.6 | 5 | 120.0 | 210 |
| 1203 | C.O. Mustang Gamma | Hyperion | B | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1204 | C.O. Mustang Gamma | Beacon | C | Quantum Drive | 0.6 | 5 | 120.0 | 161 |
| 1205 | C.O. Mustang Gamma | FoxFire | B | Quantum Drive | 0.6 | 5 | 120.0 | 263 |
| 1206 | C.O. Mustang Gamma | Colossus | B | Quantum Drive | 0.6 | 5 | 120.0 | 241 |
| 1207 | C.O. Mustang Gamma | Vulcan | D | Quantum Drive | 0.6 | 5 | 120.0 | 197 |
| 1208 | C.O. Mustang Gamma | LightFire | C | Quantum Drive | 0.6 | 5 | 120.0 | 239 |
| 1209 | C.O. Mustang Gamma | Wayfare | D | Quantum Drive | 0.6 | 5 | 120.0 | 170 |
| 1210 | C.O. Mustang Gamma | Goliath | C | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1211 | Esperia Blade | Eos | C | Quantum Drive | 0.6 | 5 | 120.0 | 199 |
| 1212 | Esperia Blade | Voyage | B | Quantum Drive | 0.6 | 5 | 120.0 | 208 |
| 1213 | Esperia Blade | Expedition | C | Quantum Drive | 0.6 | 5 | 120.0 | 189 |
| 1214 | Esperia Blade | Burst | B | Quantum Drive | 0.6 | 5 | 120.0 | 230 |
| 1215 | Esperia Blade | Rush ★ | C | Quantum Drive | 0.6 | 5 | 120.0 | 209 |
| 1216 | Esperia Blade | Flood | D | Quantum Drive | 0.6 | 5 | 120.0 | 188 |
| 1217 | Esperia Blade | Atlas | A | Quantum Drive | 0.6 | 5 | 120.0 | 259 |
| 1218 | Esperia Blade | Siren | B | Quantum Drive | 0.6 | 5 | 120.0 | 178 |
| 1219 | Esperia Blade | VK-00 | A | Quantum Drive | 0.6 | 5 | 120.0 | 210 |
| 1220 | Esperia Blade | Hyperion | B | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1221 | Esperia Blade | Beacon | C | Quantum Drive | 0.6 | 5 | 120.0 | 161 |
| 1222 | Esperia Blade | FoxFire | B | Quantum Drive | 0.6 | 5 | 120.0 | 263 |
| 1223 | Esperia Blade | Colossus | B | Quantum Drive | 0.6 | 5 | 120.0 | 241 |
| 1224 | Esperia Blade | Vulcan | D | Quantum Drive | 0.6 | 5 | 120.0 | 197 |
| 1225 | Esperia Blade | LightFire | C | Quantum Drive | 0.6 | 5 | 120.0 | 239 |
| 1226 | Esperia Blade | Wayfare | D | Quantum Drive | 0.6 | 5 | 120.0 | 170 |
| 1227 | Esperia Blade | Goliath | C | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1228 | Esperia Talon | Eos | C | Quantum Drive | 0.6 | 5 | 120.0 | 199 |
| 1229 | Esperia Talon | Voyage | B | Quantum Drive | 0.6 | 5 | 120.0 | 208 |
| 1230 | Esperia Talon | Expedition | C | Quantum Drive | 0.6 | 5 | 120.0 | 189 |
| 1231 | Esperia Talon | Burst | B | Quantum Drive | 0.6 | 5 | 120.0 | 230 |
| 1232 | Esperia Talon | Rush | C | Quantum Drive | 0.6 | 5 | 120.0 | 209 |
| 1233 | Esperia Talon | Flood | D | Quantum Drive | 0.6 | 5 | 120.0 | 188 |
| 1234 | Esperia Talon | Atlas | A | Quantum Drive | 0.6 | 5 | 120.0 | 259 |
| 1235 | Esperia Talon | Siren | B | Quantum Drive | 0.6 | 5 | 120.0 | 178 |
| 1236 | Esperia Talon | VK-00 | A | Quantum Drive | 0.6 | 5 | 120.0 | 210 |
| 1237 | Esperia Talon | Hyperion | B | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1238 | Esperia Talon | Beacon | C | Quantum Drive | 0.6 | 5 | 120.0 | 161 |
| 1239 | Esperia Talon | FoxFire | B | Quantum Drive | 0.6 | 5 | 120.0 | 263 |
| 1240 | Esperia Talon | Colossus | B | Quantum Drive | 0.6 | 5 | 120.0 | 241 |
| 1241 | Esperia Talon | Vulcan | D | Quantum Drive | 0.6 | 5 | 120.0 | 197 |
| 1242 | Esperia Talon | LightFire | C | Quantum Drive | 0.6 | 5 | 120.0 | 239 |
| 1243 | Esperia Talon | Wayfare | D | Quantum Drive | 0.6 | 5 | 120.0 | 170 |
| 1244 | Esperia Talon | Goliath | C | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1245 | Esperia Talon Shrike | Eos | C | Quantum Drive | 0.6 | 5 | 120.0 | 199 |
| 1246 | Esperia Talon Shrike | Voyage | B | Quantum Drive | 0.6 | 5 | 120.0 | 208 |
| 1247 | Esperia Talon Shrike | Expedition | C | Quantum Drive | 0.6 | 5 | 120.0 | 189 |
| 1248 | Esperia Talon Shrike | Burst | B | Quantum Drive | 0.6 | 5 | 120.0 | 230 |
| 1249 | Esperia Talon Shrike | Rush | C | Quantum Drive | 0.6 | 5 | 120.0 | 209 |
| 1250 | Esperia Talon Shrike | Flood | D | Quantum Drive | 0.6 | 5 | 120.0 | 188 |
| 1251 | Esperia Talon Shrike | Atlas | A | Quantum Drive | 0.6 | 5 | 120.0 | 259 |
| 1252 | Esperia Talon Shrike | Siren | B | Quantum Drive | 0.6 | 5 | 120.0 | 178 |
| 1253 | Esperia Talon Shrike | VK-00 | A | Quantum Drive | 0.6 | 5 | 120.0 | 210 |
| 1254 | Esperia Talon Shrike | Hyperion | B | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1255 | Esperia Talon Shrike | Beacon | C | Quantum Drive | 0.6 | 5 | 120.0 | 161 |
| 1256 | Esperia Talon Shrike | FoxFire | B | Quantum Drive | 0.6 | 5 | 120.0 | 263 |
| 1257 | Esperia Talon Shrike | Colossus | B | Quantum Drive | 0.6 | 5 | 120.0 | 241 |
| 1258 | Esperia Talon Shrike | Vulcan | D | Quantum Drive | 0.6 | 5 | 120.0 | 197 |
| 1259 | Esperia Talon Shrike | LightFire | C | Quantum Drive | 0.6 | 5 | 120.0 | 239 |
| 1260 | Esperia Talon Shrike | Wayfare | D | Quantum Drive | 0.6 | 5 | 120.0 | 170 |
| 1261 | Esperia Talon Shrike | Goliath | C | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1262 | Grey's Basher | Eos ★ | C | Quantum Drive | 0.6 | 5 | 120.0 | 199 |
| 1263 | Grey's Basher | Voyage | B | Quantum Drive | 0.6 | 5 | 120.0 | 208 |
| 1264 | Grey's Basher | Expedition | C | Quantum Drive | 0.6 | 5 | 120.0 | 189 |
| 1265 | Grey's Basher | Burst | B | Quantum Drive | 0.6 | 5 | 120.0 | 230 |
| 1266 | Grey's Basher | Rush | C | Quantum Drive | 0.6 | 5 | 120.0 | 209 |
| 1267 | Grey's Basher | Flood | D | Quantum Drive | 0.6 | 5 | 120.0 | 188 |
| 1268 | Grey's Basher | Atlas | A | Quantum Drive | 0.6 | 5 | 120.0 | 259 |
| 1269 | Grey's Basher | Siren | B | Quantum Drive | 0.6 | 5 | 120.0 | 178 |
| 1270 | Grey's Basher | VK-00 | A | Quantum Drive | 0.6 | 5 | 120.0 | 210 |
| 1271 | Grey's Basher | Hyperion | B | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1272 | Grey's Basher | Beacon | C | Quantum Drive | 0.6 | 5 | 120.0 | 161 |
| 1273 | Grey's Basher | FoxFire | B | Quantum Drive | 0.6 | 5 | 120.0 | 263 |
| 1274 | Grey's Basher | Colossus | B | Quantum Drive | 0.6 | 5 | 120.0 | 241 |
| 1275 | Grey's Basher | Vulcan | D | Quantum Drive | 0.6 | 5 | 120.0 | 197 |
| 1276 | Grey's Basher | LightFire | C | Quantum Drive | 0.6 | 5 | 120.0 | 239 |
| 1277 | Grey's Basher | Wayfare | D | Quantum Drive | 0.6 | 5 | 120.0 | 170 |
| 1278 | Grey's Basher | Goliath | C | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1279 | Mirai Razor | Eos | C | Quantum Drive | 0.6 | 5 | 120.0 | 199 |
| 1280 | Mirai Razor | Voyage | B | Quantum Drive | 0.6 | 5 | 120.0 | 208 |
| 1281 | Mirai Razor | Expedition | C | Quantum Drive | 0.6 | 5 | 120.0 | 189 |
| 1282 | Mirai Razor | Burst | B | Quantum Drive | 0.6 | 5 | 120.0 | 230 |
| 1283 | Mirai Razor | Rush | C | Quantum Drive | 0.6 | 5 | 120.0 | 209 |
| 1284 | Mirai Razor | Flood | D | Quantum Drive | 0.6 | 5 | 120.0 | 188 |
| 1285 | Mirai Razor | Atlas | A | Quantum Drive | 0.6 | 5 | 120.0 | 259 |
| 1286 | Mirai Razor | Siren | B | Quantum Drive | 0.6 | 5 | 120.0 | 178 |
| 1287 | Mirai Razor | VK-00 | A | Quantum Drive | 0.6 | 5 | 120.0 | 210 |
| 1288 | Mirai Razor | Hyperion | B | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1289 | Mirai Razor | Beacon | C | Quantum Drive | 0.6 | 5 | 120.0 | 161 |
| 1290 | Mirai Razor | FoxFire | B | Quantum Drive | 0.6 | 5 | 120.0 | 263 |
| 1291 | Mirai Razor | Colossus | B | Quantum Drive | 0.6 | 5 | 120.0 | 241 |
| 1292 | Mirai Razor | Vulcan | D | Quantum Drive | 0.6 | 5 | 120.0 | 197 |
| 1293 | Mirai Razor | LightFire ★ | C | Quantum Drive | 0.6 | 5 | 120.0 | 239 |
| 1294 | Mirai Razor | Wayfare | D | Quantum Drive | 0.6 | 5 | 120.0 | 170 |
| 1295 | Mirai Razor | Goliath | C | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1296 | Mirai Razor EX | Eos | C | Quantum Drive | 0.6 | 5 | 120.0 | 199 |
| 1297 | Mirai Razor EX | Voyage | B | Quantum Drive | 0.6 | 5 | 120.0 | 208 |
| 1298 | Mirai Razor EX | Expedition | C | Quantum Drive | 0.6 | 5 | 120.0 | 189 |
| 1299 | Mirai Razor EX | Burst | B | Quantum Drive | 0.6 | 5 | 120.0 | 230 |
| 1300 | Mirai Razor EX | Rush | C | Quantum Drive | 0.6 | 5 | 120.0 | 209 |
| 1301 | Mirai Razor EX | Flood | D | Quantum Drive | 0.6 | 5 | 120.0 | 188 |
| 1302 | Mirai Razor EX | Atlas | A | Quantum Drive | 0.6 | 5 | 120.0 | 259 |
| 1303 | Mirai Razor EX | Siren | B | Quantum Drive | 0.6 | 5 | 120.0 | 178 |
| 1304 | Mirai Razor EX | VK-00 | A | Quantum Drive | 0.6 | 5 | 120.0 | 210 |
| 1305 | Mirai Razor EX | Hyperion | B | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1306 | Mirai Razor EX | Beacon | C | Quantum Drive | 0.6 | 5 | 120.0 | 161 |
| 1307 | Mirai Razor EX | FoxFire | B | Quantum Drive | 0.6 | 5 | 120.0 | 263 |
| 1308 | Mirai Razor EX | Colossus | B | Quantum Drive | 0.6 | 5 | 120.0 | 241 |
| 1309 | Mirai Razor EX | Vulcan | D | Quantum Drive | 0.6 | 5 | 120.0 | 197 |
| 1310 | Mirai Razor EX | LightFire ★ | C | Quantum Drive | 0.6 | 5 | 120.0 | 239 |
| 1311 | Mirai Razor EX | Wayfare | D | Quantum Drive | 0.6 | 5 | 120.0 | 170 |
| 1312 | Mirai Razor EX | Goliath | C | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1313 | Mirai Razor LX | Eos | C | Quantum Drive | 0.6 | 5 | 120.0 | 199 |
| 1314 | Mirai Razor LX | Voyage | B | Quantum Drive | 0.6 | 5 | 120.0 | 208 |
| 1315 | Mirai Razor LX | Expedition | C | Quantum Drive | 0.6 | 5 | 120.0 | 189 |
| 1316 | Mirai Razor LX | Burst | B | Quantum Drive | 0.6 | 5 | 120.0 | 230 |
| 1317 | Mirai Razor LX | Rush | C | Quantum Drive | 0.6 | 5 | 120.0 | 209 |
| 1318 | Mirai Razor LX | Flood | D | Quantum Drive | 0.6 | 5 | 120.0 | 188 |
| 1319 | Mirai Razor LX | Atlas | A | Quantum Drive | 0.6 | 5 | 120.0 | 259 |
| 1320 | Mirai Razor LX | Siren | B | Quantum Drive | 0.6 | 5 | 120.0 | 178 |
| 1321 | Mirai Razor LX | VK-00 | A | Quantum Drive | 0.6 | 5 | 120.0 | 210 |
| 1322 | Mirai Razor LX | Hyperion | B | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1323 | Mirai Razor LX | Beacon | C | Quantum Drive | 0.6 | 5 | 120.0 | 161 |
| 1324 | Mirai Razor LX | FoxFire | B | Quantum Drive | 0.6 | 5 | 120.0 | 263 |
| 1325 | Mirai Razor LX | Colossus | B | Quantum Drive | 0.6 | 5 | 120.0 | 241 |
| 1326 | Mirai Razor LX | Vulcan | D | Quantum Drive | 0.6 | 5 | 120.0 | 197 |
| 1327 | Mirai Razor LX | LightFire ★ | C | Quantum Drive | 0.6 | 5 | 120.0 | 239 |
| 1328 | Mirai Razor LX | Wayfare | D | Quantum Drive | 0.6 | 5 | 120.0 | 170 |
| 1329 | Mirai Razor LX | Goliath | C | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1330 | Origin 350r | Eos ★ | C | Quantum Drive | 0.6 | 5 | 120.0 | 199 |
| 1331 | Origin 350r | Voyage | B | Quantum Drive | 0.6 | 5 | 120.0 | 208 |
| 1332 | Origin 350r | Expedition | C | Quantum Drive | 0.6 | 5 | 120.0 | 189 |
| 1333 | Origin 350r | Burst | B | Quantum Drive | 0.6 | 5 | 120.0 | 230 |
| 1334 | Origin 350r | Rush | C | Quantum Drive | 0.6 | 5 | 120.0 | 209 |
| 1335 | Origin 350r | Flood | D | Quantum Drive | 0.6 | 5 | 120.0 | 188 |
| 1336 | Origin 350r | Atlas | A | Quantum Drive | 0.6 | 5 | 120.0 | 259 |
| 1337 | Origin 350r | Siren | B | Quantum Drive | 0.6 | 5 | 120.0 | 178 |
| 1338 | Origin 350r | VK-00 | A | Quantum Drive | 0.6 | 5 | 120.0 | 210 |
| 1339 | Origin 350r | Hyperion | B | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1340 | Origin 350r | Beacon | C | Quantum Drive | 0.6 | 5 | 120.0 | 161 |
| 1341 | Origin 350r | FoxFire | B | Quantum Drive | 0.6 | 5 | 120.0 | 263 |
| 1342 | Origin 350r | Colossus | B | Quantum Drive | 0.6 | 5 | 120.0 | 241 |
| 1343 | Origin 350r | Vulcan | D | Quantum Drive | 0.6 | 5 | 120.0 | 197 |
| 1344 | Origin 350r | LightFire | C | Quantum Drive | 0.6 | 5 | 120.0 | 239 |
| 1345 | Origin 350r | Wayfare | D | Quantum Drive | 0.6 | 5 | 120.0 | 170 |
| 1346 | Origin 350r | Goliath | C | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1347 | Origin 85X Limited | Eos | C | Quantum Drive | 0.6 | 5 | 120.0 | 199 |
| 1348 | Origin 85X Limited | Voyage | B | Quantum Drive | 0.6 | 5 | 120.0 | 208 |
| 1349 | Origin 85X Limited | Expedition | C | Quantum Drive | 0.6 | 5 | 120.0 | 189 |
| 1350 | Origin 85X Limited | Burst | B | Quantum Drive | 0.6 | 5 | 120.0 | 230 |
| 1351 | Origin 85X Limited | Rush | C | Quantum Drive | 0.6 | 5 | 120.0 | 209 |
| 1352 | Origin 85X Limited | Flood | D | Quantum Drive | 0.6 | 5 | 120.0 | 188 |
| 1353 | Origin 85X Limited | Atlas | A | Quantum Drive | 0.6 | 5 | 120.0 | 259 |
| 1354 | Origin 85X Limited | Siren | B | Quantum Drive | 0.6 | 5 | 120.0 | 178 |
| 1355 | Origin 85X Limited | VK-00 | A | Quantum Drive | 0.6 | 5 | 120.0 | 210 |
| 1356 | Origin 85X Limited | Hyperion | B | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1357 | Origin 85X Limited | Beacon ★ | C | Quantum Drive | 0.6 | 5 | 120.0 | 161 |
| 1358 | Origin 85X Limited | FoxFire | B | Quantum Drive | 0.6 | 5 | 120.0 | 263 |
| 1359 | Origin 85X Limited | Colossus | B | Quantum Drive | 0.6 | 5 | 120.0 | 241 |
| 1360 | Origin 85X Limited | Vulcan | D | Quantum Drive | 0.6 | 5 | 120.0 | 197 |
| 1361 | Origin 85X Limited | LightFire | C | Quantum Drive | 0.6 | 5 | 120.0 | 239 |
| 1362 | Origin 85X Limited | Wayfare | D | Quantum Drive | 0.6 | 5 | 120.0 | 170 |
| 1363 | Origin 85X Limited | Goliath | C | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1364 | Origin M50 Interceptor | Eos | C | Quantum Drive | 0.6 | 5 | 120.0 | 199 |
| 1365 | Origin M50 Interceptor | Voyage | B | Quantum Drive | 0.6 | 5 | 120.0 | 208 |
| 1366 | Origin M50 Interceptor | Expedition | C | Quantum Drive | 0.6 | 5 | 120.0 | 189 |
| 1367 | Origin M50 Interceptor | Burst | B | Quantum Drive | 0.6 | 5 | 120.0 | 230 |
| 1368 | Origin M50 Interceptor | Rush | C | Quantum Drive | 0.6 | 5 | 120.0 | 209 |
| 1369 | Origin M50 Interceptor | Flood | D | Quantum Drive | 0.6 | 5 | 120.0 | 188 |
| 1370 | Origin M50 Interceptor | Atlas | A | Quantum Drive | 0.6 | 5 | 120.0 | 259 |
| 1371 | Origin M50 Interceptor | Siren | B | Quantum Drive | 0.6 | 5 | 120.0 | 178 |
| 1372 | Origin M50 Interceptor | VK-00 | A | Quantum Drive | 0.6 | 5 | 120.0 | 210 |
| 1373 | Origin M50 Interceptor | Hyperion | B | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1374 | Origin M50 Interceptor | Beacon | C | Quantum Drive | 0.6 | 5 | 120.0 | 161 |
| 1375 | Origin M50 Interceptor | FoxFire | B | Quantum Drive | 0.6 | 5 | 120.0 | 263 |
| 1376 | Origin M50 Interceptor | Colossus | B | Quantum Drive | 0.6 | 5 | 120.0 | 241 |
| 1377 | Origin M50 Interceptor | Vulcan | D | Quantum Drive | 0.6 | 5 | 120.0 | 197 |
| 1378 | Origin M50 Interceptor | LightFire ★ | C | Quantum Drive | 0.6 | 5 | 120.0 | 239 |
| 1379 | Origin M50 Interceptor | Wayfare | D | Quantum Drive | 0.6 | 5 | 120.0 | 170 |
| 1380 | Origin M50 Interceptor | Goliath | C | Quantum Drive | 0.6 | 5 | 120.0 | 219 |

## Quantum drive size 2 (44 ships, 880 combinations)

| # | Ship | Quantum drive | Grade | Class | Tank SCU | mSCU/Gm | Range Gm | Speed Mm/s |
|--|--|--|--|--|--|--|--|--|
| 1 | Origin 600i | Nova | C | Quantum Drive | 9.9 | 18 | 550.0 | 211 |
| 2 | Origin 600i | Spicule | A | Quantum Drive | 9.9 | 18 | 550.0 | 274 |
| 3 | Origin 600i | Bolt | B | Quantum Drive | 9.9 | 18 | 550.0 | 232 |
| 4 | Origin 600i Touring | Nova | C | Quantum Drive | 9.9 | 18 | 550.0 | 211 |
| 5 | Origin 600i Touring | Spicule | A | Quantum Drive | 9.9 | 18 | 550.0 | 274 |
| 6 | Origin 600i Touring | Bolt | B | Quantum Drive | 9.9 | 18 | 550.0 | 232 |
| 7 | RSI Apollo Medivac | Nova | C | Quantum Drive | 9.4 | 18 | 522.2 | 211 |
| 8 | RSI Apollo Medivac | Spicule | A | Quantum Drive | 9.4 | 18 | 522.2 | 274 |
| 9 | RSI Apollo Medivac | Bolt | B | Quantum Drive | 9.4 | 18 | 522.2 | 232 |
| 10 | RSI Apollo Triage | Nova | C | Quantum Drive | 9.4 | 18 | 522.2 | 211 |
| 11 | RSI Apollo Triage | Spicule | A | Quantum Drive | 9.4 | 18 | 522.2 | 274 |
| 12 | RSI Apollo Triage | Bolt | B | Quantum Drive | 9.4 | 18 | 522.2 | 232 |
| 13 | RSI Hermes | Nova | C | Quantum Drive | 9.4 | 18 | 522.2 | 211 |
| 14 | RSI Hermes | Spicule | A | Quantum Drive | 9.4 | 18 | 522.2 | 274 |
| 15 | RSI Hermes | Bolt | B | Quantum Drive | 9.4 | 18 | 522.2 | 232 |
| 16 | Origin 600i | Huracan | B | Quantum Drive | 9.9 | 20 | 495.0 | 304 |
| 17 | Origin 600i | Yaluk | D | Quantum Drive | 9.9 | 20 | 495.0 | 248 |
| 18 | Origin 600i | Bolon | C | Quantum Drive | 9.9 | 20 | 495.0 | 276 |
| 19 | Origin 600i Touring | Huracan | B | Quantum Drive | 9.9 | 20 | 495.0 | 304 |
| 20 | Origin 600i Touring | Yaluk | D | Quantum Drive | 9.9 | 20 | 495.0 | 248 |
| 21 | Origin 600i Touring | Bolon | C | Quantum Drive | 9.9 | 20 | 495.0 | 276 |
| 22 | Gatac Railen | Nova | C | Quantum Drive | 8.8 | 18 | 488.9 | 211 |
| 23 | Gatac Railen | Spicule | A | Quantum Drive | 8.8 | 18 | 488.9 | 274 |
| 24 | Gatac Railen | Bolt | B | Quantum Drive | 8.8 | 18 | 488.9 | 232 |
| 25 | MISC Starlancer MAX | Nova | C | Quantum Drive | 8.6 | 18 | 477.8 | 211 |
| 26 | MISC Starlancer MAX | Spicule | A | Quantum Drive | 8.6 | 18 | 477.8 | 274 |
| 27 | MISC Starlancer MAX | Bolt | B | Quantum Drive | 8.6 | 18 | 477.8 | 232 |
| 28 | MISC Starlancer TAC | Nova | C | Quantum Drive | 8.6 | 18 | 477.8 | 211 |
| 29 | MISC Starlancer TAC | Spicule | A | Quantum Drive | 8.6 | 18 | 477.8 | 274 |
| 30 | MISC Starlancer TAC | Bolt | B | Quantum Drive | 8.6 | 18 | 477.8 | 232 |
| 31 | Origin 600i | Yeager | B | Quantum Drive | 9.9 | 21 | 471.4 | 224 |
| 32 | Origin 600i | Crossfield | C | Quantum Drive | 9.9 | 21 | 471.4 | 203 |
| 33 | Origin 600i | XL-1 | A | Quantum Drive | 9.9 | 21 | 471.4 | 264 |
| 34 | Origin 600i Touring | Yeager | B | Quantum Drive | 9.9 | 21 | 471.4 | 224 |
| 35 | Origin 600i Touring | Crossfield | C | Quantum Drive | 9.9 | 21 | 471.4 | 203 |
| 36 | Origin 600i Touring | XL-1 | A | Quantum Drive | 9.9 | 21 | 471.4 | 264 |
| 37 | RSI Apollo Medivac | Huracan | B | Quantum Drive | 9.4 | 20 | 470.0 | 304 |
| 38 | RSI Apollo Medivac | Yaluk | D | Quantum Drive | 9.4 | 20 | 470.0 | 248 |
| 39 | RSI Apollo Medivac | Bolon | C | Quantum Drive | 9.4 | 20 | 470.0 | 276 |
| 40 | RSI Apollo Triage | Huracan | B | Quantum Drive | 9.4 | 20 | 470.0 | 304 |
| 41 | RSI Apollo Triage | Yaluk | D | Quantum Drive | 9.4 | 20 | 470.0 | 248 |
| 42 | RSI Apollo Triage | Bolon | C | Quantum Drive | 9.4 | 20 | 470.0 | 276 |
| 43 | RSI Hermes | Huracan | B | Quantum Drive | 9.4 | 20 | 470.0 | 304 |
| 44 | RSI Hermes | Yaluk | D | Quantum Drive | 9.4 | 20 | 470.0 | 248 |
| 45 | RSI Hermes | Bolon | C | Quantum Drive | 9.4 | 20 | 470.0 | 276 |
| 46 | MISC Hull B | Nova | C | Quantum Drive | 8.4 | 18 | 466.7 | 211 |
| 47 | MISC Hull B | Spicule | A | Quantum Drive | 8.4 | 18 | 466.7 | 274 |
| 48 | MISC Hull B | Bolt | B | Quantum Drive | 8.4 | 18 | 466.7 | 232 |
| 49 | Crusader Mercury Star Runner | Nova | C | Quantum Drive | 8.1 | 18 | 450.0 | 211 |
| 50 | Crusader Mercury Star Runner | Spicule | A | Quantum Drive | 8.1 | 18 | 450.0 | 274 |
| 51 | Crusader Mercury Star Runner | Bolt | B | Quantum Drive | 8.1 | 18 | 450.0 | 232 |
| 52 | Drake Corsair | Nova | C | Quantum Drive | 8.1 | 18 | 450.0 | 211 |
| 53 | Drake Corsair | Spicule | A | Quantum Drive | 8.1 | 18 | 450.0 | 274 |
| 54 | Drake Corsair | Bolt | B | Quantum Drive | 8.1 | 18 | 450.0 | 232 |
| 55 | Origin 400i | Nova | C | Quantum Drive | 8.1 | 18 | 450.0 | 211 |
| 56 | Origin 400i | Spicule | A | Quantum Drive | 8.1 | 18 | 450.0 | 274 |
| 57 | Origin 400i | Bolt | B | Quantum Drive | 8.1 | 18 | 450.0 | 232 |
| 58 | Origin 600i | Odyssey ★ | C | Quantum Drive | 9.9 | 22 | 450.0 | 238 |
| 59 | Origin 600i | Khaos | C | Quantum Drive | 9.9 | 22 | 450.0 | 251 |
| 60 | Origin 600i | Hemera | A | Quantum Drive | 9.9 | 22 | 450.0 | 326 |
| 61 | Origin 600i | Sojourn | B | Quantum Drive | 9.9 | 22 | 450.0 | 262 |
| 62 | Origin 600i | Flash | B | Quantum Drive | 9.9 | 22 | 450.0 | 290 |
| 63 | Origin 600i | SparkFire | C | Quantum Drive | 9.9 | 22 | 450.0 | 301 |
| 64 | Origin 600i | Torrent | C | Quantum Drive | 9.9 | 22 | 450.0 | 263 |
| 65 | Origin 600i | Cascade | D | Quantum Drive | 9.9 | 22 | 450.0 | 237 |
| 66 | Origin 600i | Quest | D | Quantum Drive | 9.9 | 22 | 450.0 | 214 |
| 67 | Origin 600i | SunFire | B | Quantum Drive | 9.9 | 22 | 450.0 | 331 |
| 68 | Origin 600i | Aither | B | Quantum Drive | 9.9 | 22 | 450.0 | 276 |
| 69 | Origin 600i Touring | Odyssey ★ | C | Quantum Drive | 9.9 | 22 | 450.0 | 238 |
| 70 | Origin 600i Touring | Khaos | C | Quantum Drive | 9.9 | 22 | 450.0 | 251 |
| 71 | Origin 600i Touring | Hemera | A | Quantum Drive | 9.9 | 22 | 450.0 | 326 |
| 72 | Origin 600i Touring | Sojourn | B | Quantum Drive | 9.9 | 22 | 450.0 | 262 |
| 73 | Origin 600i Touring | Flash | B | Quantum Drive | 9.9 | 22 | 450.0 | 290 |
| 74 | Origin 600i Touring | SparkFire | C | Quantum Drive | 9.9 | 22 | 450.0 | 301 |
| 75 | Origin 600i Touring | Torrent | C | Quantum Drive | 9.9 | 22 | 450.0 | 263 |
| 76 | Origin 600i Touring | Cascade | D | Quantum Drive | 9.9 | 22 | 450.0 | 237 |
| 77 | Origin 600i Touring | Quest | D | Quantum Drive | 9.9 | 22 | 450.0 | 214 |
| 78 | Origin 600i Touring | SunFire | B | Quantum Drive | 9.9 | 22 | 450.0 | 331 |
| 79 | Origin 600i Touring | Aither | B | Quantum Drive | 9.9 | 22 | 450.0 | 276 |
| 80 | RSI Apollo Medivac | Yeager | B | Quantum Drive | 9.4 | 21 | 447.6 | 224 |
| 81 | RSI Apollo Medivac | Crossfield | C | Quantum Drive | 9.4 | 21 | 447.6 | 203 |
| 82 | RSI Apollo Medivac | XL-1 | A | Quantum Drive | 9.4 | 21 | 447.6 | 264 |
| 83 | RSI Apollo Triage | Yeager | B | Quantum Drive | 9.4 | 21 | 447.6 | 224 |
| 84 | RSI Apollo Triage | Crossfield | C | Quantum Drive | 9.4 | 21 | 447.6 | 203 |
| 85 | RSI Apollo Triage | XL-1 | A | Quantum Drive | 9.4 | 21 | 447.6 | 264 |
| 86 | RSI Hermes | Yeager | B | Quantum Drive | 9.4 | 21 | 447.6 | 224 |
| 87 | RSI Hermes | Crossfield | C | Quantum Drive | 9.4 | 21 | 447.6 | 203 |
| 88 | RSI Hermes | XL-1 | A | Quantum Drive | 9.4 | 21 | 447.6 | 264 |
| 89 | Gatac Railen | Huracan | B | Quantum Drive | 8.8 | 20 | 440.0 | 304 |
| 90 | Gatac Railen | Yaluk | D | Quantum Drive | 8.8 | 20 | 440.0 | 248 |
| 91 | Gatac Railen | Bolon ★ | C | Quantum Drive | 8.8 | 20 | 440.0 | 276 |
| 92 | MISC Starlancer MAX | Huracan | B | Quantum Drive | 8.6 | 20 | 430.0 | 304 |
| 93 | MISC Starlancer MAX | Yaluk | D | Quantum Drive | 8.6 | 20 | 430.0 | 248 |
| 94 | MISC Starlancer MAX | Bolon | C | Quantum Drive | 8.6 | 20 | 430.0 | 276 |
| 95 | MISC Starlancer TAC | Huracan | B | Quantum Drive | 8.6 | 20 | 430.0 | 304 |
| 96 | MISC Starlancer TAC | Yaluk | D | Quantum Drive | 8.6 | 20 | 430.0 | 248 |
| 97 | MISC Starlancer TAC | Bolon | C | Quantum Drive | 8.6 | 20 | 430.0 | 276 |
| 98 | Anvil Asgard | Nova | C | Quantum Drive | 7.7 | 18 | 427.8 | 211 |
| 99 | Anvil Asgard | Spicule | A | Quantum Drive | 7.7 | 18 | 427.8 | 274 |
| 100 | Anvil Asgard | Bolt | B | Quantum Drive | 7.7 | 18 | 427.8 | 232 |
| 101 | Anvil Valkyrie | Nova | C | Quantum Drive | 7.7 | 18 | 427.8 | 211 |
| 102 | Anvil Valkyrie | Spicule | A | Quantum Drive | 7.7 | 18 | 427.8 | 274 |
| 103 | Anvil Valkyrie | Bolt | B | Quantum Drive | 7.7 | 18 | 427.8 | 232 |
| 104 | RSI Constellation Mk IV Taurus | Nova | C | Quantum Drive | 7.7 | 18 | 427.8 | 211 |
| 105 | RSI Constellation Mk IV Taurus | Spicule | A | Quantum Drive | 7.7 | 18 | 427.8 | 274 |
| 106 | RSI Constellation Mk IV Taurus | Bolt | B | Quantum Drive | 7.7 | 18 | 427.8 | 232 |
| 107 | RSI Apollo Medivac | Odyssey ★ | C | Quantum Drive | 9.4 | 22 | 427.3 | 238 |
| 108 | RSI Apollo Medivac | Khaos | C | Quantum Drive | 9.4 | 22 | 427.3 | 251 |
| 109 | RSI Apollo Medivac | Hemera | A | Quantum Drive | 9.4 | 22 | 427.3 | 326 |
| 110 | RSI Apollo Medivac | Sojourn | B | Quantum Drive | 9.4 | 22 | 427.3 | 262 |
| 111 | RSI Apollo Medivac | Flash | B | Quantum Drive | 9.4 | 22 | 427.3 | 290 |
| 112 | RSI Apollo Medivac | SparkFire | C | Quantum Drive | 9.4 | 22 | 427.3 | 301 |
| 113 | RSI Apollo Medivac | Torrent | C | Quantum Drive | 9.4 | 22 | 427.3 | 263 |
| 114 | RSI Apollo Medivac | Cascade | D | Quantum Drive | 9.4 | 22 | 427.3 | 237 |
| 115 | RSI Apollo Medivac | Quest | D | Quantum Drive | 9.4 | 22 | 427.3 | 214 |
| 116 | RSI Apollo Medivac | SunFire | B | Quantum Drive | 9.4 | 22 | 427.3 | 331 |
| 117 | RSI Apollo Medivac | Aither | B | Quantum Drive | 9.4 | 22 | 427.3 | 276 |
| 118 | RSI Apollo Triage | Odyssey ★ | C | Quantum Drive | 9.4 | 22 | 427.3 | 238 |
| 119 | RSI Apollo Triage | Khaos | C | Quantum Drive | 9.4 | 22 | 427.3 | 251 |
| 120 | RSI Apollo Triage | Hemera | A | Quantum Drive | 9.4 | 22 | 427.3 | 326 |
| 121 | RSI Apollo Triage | Sojourn | B | Quantum Drive | 9.4 | 22 | 427.3 | 262 |
| 122 | RSI Apollo Triage | Flash | B | Quantum Drive | 9.4 | 22 | 427.3 | 290 |
| 123 | RSI Apollo Triage | SparkFire | C | Quantum Drive | 9.4 | 22 | 427.3 | 301 |
| 124 | RSI Apollo Triage | Torrent | C | Quantum Drive | 9.4 | 22 | 427.3 | 263 |
| 125 | RSI Apollo Triage | Cascade | D | Quantum Drive | 9.4 | 22 | 427.3 | 237 |
| 126 | RSI Apollo Triage | Quest | D | Quantum Drive | 9.4 | 22 | 427.3 | 214 |
| 127 | RSI Apollo Triage | SunFire | B | Quantum Drive | 9.4 | 22 | 427.3 | 331 |
| 128 | RSI Apollo Triage | Aither | B | Quantum Drive | 9.4 | 22 | 427.3 | 276 |
| 129 | RSI Hermes | Odyssey ★ | C | Quantum Drive | 9.4 | 22 | 427.3 | 238 |
| 130 | RSI Hermes | Khaos | C | Quantum Drive | 9.4 | 22 | 427.3 | 251 |
| 131 | RSI Hermes | Hemera | A | Quantum Drive | 9.4 | 22 | 427.3 | 326 |
| 132 | RSI Hermes | Sojourn | B | Quantum Drive | 9.4 | 22 | 427.3 | 262 |
| 133 | RSI Hermes | Flash | B | Quantum Drive | 9.4 | 22 | 427.3 | 290 |
| 134 | RSI Hermes | SparkFire | C | Quantum Drive | 9.4 | 22 | 427.3 | 301 |
| 135 | RSI Hermes | Torrent | C | Quantum Drive | 9.4 | 22 | 427.3 | 263 |
| 136 | RSI Hermes | Cascade | D | Quantum Drive | 9.4 | 22 | 427.3 | 237 |
| 137 | RSI Hermes | Quest | D | Quantum Drive | 9.4 | 22 | 427.3 | 214 |
| 138 | RSI Hermes | SunFire | B | Quantum Drive | 9.4 | 22 | 427.3 | 331 |
| 139 | RSI Hermes | Aither | B | Quantum Drive | 9.4 | 22 | 427.3 | 276 |
| 140 | MISC Hull B | Huracan | B | Quantum Drive | 8.4 | 20 | 420.0 | 304 |
| 141 | MISC Hull B | Yaluk | D | Quantum Drive | 8.4 | 20 | 420.0 | 248 |
| 142 | MISC Hull B | Bolon | C | Quantum Drive | 8.4 | 20 | 420.0 | 276 |
| 143 | Gatac Railen | Yeager | B | Quantum Drive | 8.8 | 21 | 419.0 | 224 |
| 144 | Gatac Railen | Crossfield | C | Quantum Drive | 8.8 | 21 | 419.0 | 203 |
| 145 | Gatac Railen | XL-1 | A | Quantum Drive | 8.8 | 21 | 419.0 | 264 |
| 146 | Esperia Prowler Utility | Nova ★ | C | Quantum Drive | 7.5 | 18 | 416.7 | 211 |
| 147 | Esperia Prowler Utility | Spicule | A | Quantum Drive | 7.5 | 18 | 416.7 | 274 |
| 148 | Esperia Prowler Utility | Bolt | B | Quantum Drive | 7.5 | 18 | 416.7 | 232 |
| 149 | MISC Starlancer MAX | Yeager | B | Quantum Drive | 8.6 | 21 | 409.5 | 224 |
| 150 | MISC Starlancer MAX | Crossfield | C | Quantum Drive | 8.6 | 21 | 409.5 | 203 |
| 151 | MISC Starlancer MAX | XL-1 | A | Quantum Drive | 8.6 | 21 | 409.5 | 264 |
| 152 | MISC Starlancer TAC | Yeager | B | Quantum Drive | 8.6 | 21 | 409.5 | 224 |
| 153 | MISC Starlancer TAC | Crossfield | C | Quantum Drive | 8.6 | 21 | 409.5 | 203 |
| 154 | MISC Starlancer TAC | XL-1 | A | Quantum Drive | 8.6 | 21 | 409.5 | 264 |
| 155 | Crusader Mercury Star Runner | Huracan | B | Quantum Drive | 8.1 | 20 | 405.0 | 304 |
| 156 | Crusader Mercury Star Runner | Yaluk | D | Quantum Drive | 8.1 | 20 | 405.0 | 248 |
| 157 | Crusader Mercury Star Runner | Bolon ★ | C | Quantum Drive | 8.1 | 20 | 405.0 | 276 |
| 158 | Drake Corsair | Huracan | B | Quantum Drive | 8.1 | 20 | 405.0 | 304 |
| 159 | Drake Corsair | Yaluk | D | Quantum Drive | 8.1 | 20 | 405.0 | 248 |
| 160 | Drake Corsair | Bolon | C | Quantum Drive | 8.1 | 20 | 405.0 | 276 |
| 161 | Origin 400i | Huracan | B | Quantum Drive | 8.1 | 20 | 405.0 | 304 |
| 162 | Origin 400i | Yaluk | D | Quantum Drive | 8.1 | 20 | 405.0 | 248 |
| 163 | Origin 400i | Bolon | C | Quantum Drive | 8.1 | 20 | 405.0 | 276 |
| 164 | Argo RAFT | Nova | C | Quantum Drive | 7.2 | 18 | 400.0 | 211 |
| 165 | Argo RAFT | Spicule | A | Quantum Drive | 7.2 | 18 | 400.0 | 274 |
| 166 | Argo RAFT | Bolt | B | Quantum Drive | 7.2 | 18 | 400.0 | 232 |
| 167 | Drake Cutlass Steel | Nova | C | Quantum Drive | 7.2 | 18 | 400.0 | 211 |
| 168 | Drake Cutlass Steel | Spicule | A | Quantum Drive | 7.2 | 18 | 400.0 | 274 |
| 169 | Drake Cutlass Steel | Bolt | B | Quantum Drive | 7.2 | 18 | 400.0 | 232 |
| 170 | Gatac Railen | Odyssey | C | Quantum Drive | 8.8 | 22 | 400.0 | 238 |
| 171 | Gatac Railen | Khaos | C | Quantum Drive | 8.8 | 22 | 400.0 | 251 |
| 172 | Gatac Railen | Hemera | A | Quantum Drive | 8.8 | 22 | 400.0 | 326 |
| 173 | Gatac Railen | Sojourn | B | Quantum Drive | 8.8 | 22 | 400.0 | 262 |
| 174 | Gatac Railen | Flash | B | Quantum Drive | 8.8 | 22 | 400.0 | 290 |
| 175 | Gatac Railen | SparkFire | C | Quantum Drive | 8.8 | 22 | 400.0 | 301 |
| 176 | Gatac Railen | Torrent | C | Quantum Drive | 8.8 | 22 | 400.0 | 263 |
| 177 | Gatac Railen | Cascade | D | Quantum Drive | 8.8 | 22 | 400.0 | 237 |
| 178 | Gatac Railen | Quest | D | Quantum Drive | 8.8 | 22 | 400.0 | 214 |
| 179 | Gatac Railen | SunFire | B | Quantum Drive | 8.8 | 22 | 400.0 | 331 |
| 180 | Gatac Railen | Aither | B | Quantum Drive | 8.8 | 22 | 400.0 | 276 |
| 181 | MISC Hull B | Yeager | B | Quantum Drive | 8.4 | 21 | 400.0 | 224 |
| 182 | MISC Hull B | Crossfield | C | Quantum Drive | 8.4 | 21 | 400.0 | 203 |
| 183 | MISC Hull B | XL-1 | A | Quantum Drive | 8.4 | 21 | 400.0 | 264 |
| 184 | MISC Starlancer MAX | Odyssey | C | Quantum Drive | 8.6 | 22 | 390.9 | 238 |
| 185 | MISC Starlancer MAX | Khaos | C | Quantum Drive | 8.6 | 22 | 390.9 | 251 |
| 186 | MISC Starlancer MAX | Hemera | A | Quantum Drive | 8.6 | 22 | 390.9 | 326 |
| 187 | MISC Starlancer MAX | Sojourn | B | Quantum Drive | 8.6 | 22 | 390.9 | 262 |
| 188 | MISC Starlancer MAX | Flash | B | Quantum Drive | 8.6 | 22 | 390.9 | 290 |
| 189 | MISC Starlancer MAX | SparkFire ★ | C | Quantum Drive | 8.6 | 22 | 390.9 | 301 |
| 190 | MISC Starlancer MAX | Torrent | C | Quantum Drive | 8.6 | 22 | 390.9 | 263 |
| 191 | MISC Starlancer MAX | Cascade | D | Quantum Drive | 8.6 | 22 | 390.9 | 237 |
| 192 | MISC Starlancer MAX | Quest | D | Quantum Drive | 8.6 | 22 | 390.9 | 214 |
| 193 | MISC Starlancer MAX | SunFire | B | Quantum Drive | 8.6 | 22 | 390.9 | 331 |
| 194 | MISC Starlancer MAX | Aither | B | Quantum Drive | 8.6 | 22 | 390.9 | 276 |
| 195 | MISC Starlancer TAC | Odyssey | C | Quantum Drive | 8.6 | 22 | 390.9 | 238 |
| 196 | MISC Starlancer TAC | Khaos | C | Quantum Drive | 8.6 | 22 | 390.9 | 251 |
| 197 | MISC Starlancer TAC | Hemera | A | Quantum Drive | 8.6 | 22 | 390.9 | 326 |
| 198 | MISC Starlancer TAC | Sojourn | B | Quantum Drive | 8.6 | 22 | 390.9 | 262 |
| 199 | MISC Starlancer TAC | Flash | B | Quantum Drive | 8.6 | 22 | 390.9 | 290 |
| 200 | MISC Starlancer TAC | SparkFire ★ | C | Quantum Drive | 8.6 | 22 | 390.9 | 301 |
| 201 | MISC Starlancer TAC | Torrent | C | Quantum Drive | 8.6 | 22 | 390.9 | 263 |
| 202 | MISC Starlancer TAC | Cascade | D | Quantum Drive | 8.6 | 22 | 390.9 | 237 |
| 203 | MISC Starlancer TAC | Quest | D | Quantum Drive | 8.6 | 22 | 390.9 | 214 |
| 204 | MISC Starlancer TAC | SunFire | B | Quantum Drive | 8.6 | 22 | 390.9 | 331 |
| 205 | MISC Starlancer TAC | Aither | B | Quantum Drive | 8.6 | 22 | 390.9 | 276 |
| 206 | Aegis Retaliator | Nova | C | Quantum Drive | 7.0 | 18 | 388.9 | 211 |
| 207 | Aegis Retaliator | Spicule | A | Quantum Drive | 7.0 | 18 | 388.9 | 274 |
| 208 | Aegis Retaliator | Bolt | B | Quantum Drive | 7.0 | 18 | 388.9 | 232 |
| 209 | RSI Constellation Mk IV Phoenix | Nova | C | Quantum Drive | 7.0 | 18 | 388.9 | 211 |
| 210 | RSI Constellation Mk IV Phoenix | Spicule | A | Quantum Drive | 7.0 | 18 | 388.9 | 274 |
| 211 | RSI Constellation Mk IV Phoenix | Bolt | B | Quantum Drive | 7.0 | 18 | 388.9 | 232 |
| 212 | Crusader Mercury Star Runner | Yeager | B | Quantum Drive | 8.1 | 21 | 385.7 | 224 |
| 213 | Crusader Mercury Star Runner | Crossfield | C | Quantum Drive | 8.1 | 21 | 385.7 | 203 |
| 214 | Crusader Mercury Star Runner | XL-1 | A | Quantum Drive | 8.1 | 21 | 385.7 | 264 |
| 215 | Drake Corsair | Yeager | B | Quantum Drive | 8.1 | 21 | 385.7 | 224 |
| 216 | Drake Corsair | Crossfield | C | Quantum Drive | 8.1 | 21 | 385.7 | 203 |
| 217 | Drake Corsair | XL-1 | A | Quantum Drive | 8.1 | 21 | 385.7 | 264 |
| 218 | Origin 400i | Yeager | B | Quantum Drive | 8.1 | 21 | 385.7 | 224 |
| 219 | Origin 400i | Crossfield | C | Quantum Drive | 8.1 | 21 | 385.7 | 203 |
| 220 | Origin 400i | XL-1 | A | Quantum Drive | 8.1 | 21 | 385.7 | 264 |
| 221 | Anvil Asgard | Huracan | B | Quantum Drive | 7.7 | 20 | 385.0 | 304 |
| 222 | Anvil Asgard | Yaluk | D | Quantum Drive | 7.7 | 20 | 385.0 | 248 |
| 223 | Anvil Asgard | Bolon | C | Quantum Drive | 7.7 | 20 | 385.0 | 276 |
| 224 | Anvil Valkyrie | Huracan | B | Quantum Drive | 7.7 | 20 | 385.0 | 304 |
| 225 | Anvil Valkyrie | Yaluk | D | Quantum Drive | 7.7 | 20 | 385.0 | 248 |
| 226 | Anvil Valkyrie | Bolon | C | Quantum Drive | 7.7 | 20 | 385.0 | 276 |
| 227 | RSI Constellation Mk IV Taurus | Huracan | B | Quantum Drive | 7.7 | 20 | 385.0 | 304 |
| 228 | RSI Constellation Mk IV Taurus | Yaluk | D | Quantum Drive | 7.7 | 20 | 385.0 | 248 |
| 229 | RSI Constellation Mk IV Taurus | Bolon ★ | C | Quantum Drive | 7.7 | 20 | 385.0 | 276 |
| 230 | MISC Hull B | Odyssey | C | Quantum Drive | 8.4 | 22 | 381.8 | 238 |
| 231 | MISC Hull B | Khaos | C | Quantum Drive | 8.4 | 22 | 381.8 | 251 |
| 232 | MISC Hull B | Hemera | A | Quantum Drive | 8.4 | 22 | 381.8 | 326 |
| 233 | MISC Hull B | Sojourn | B | Quantum Drive | 8.4 | 22 | 381.8 | 262 |
| 234 | MISC Hull B | Flash | B | Quantum Drive | 8.4 | 22 | 381.8 | 290 |
| 235 | MISC Hull B | SparkFire ★ | C | Quantum Drive | 8.4 | 22 | 381.8 | 301 |
| 236 | MISC Hull B | Torrent | C | Quantum Drive | 8.4 | 22 | 381.8 | 263 |
| 237 | MISC Hull B | Cascade | D | Quantum Drive | 8.4 | 22 | 381.8 | 237 |
| 238 | MISC Hull B | Quest | D | Quantum Drive | 8.4 | 22 | 381.8 | 214 |
| 239 | MISC Hull B | SunFire | B | Quantum Drive | 8.4 | 22 | 381.8 | 331 |
| 240 | MISC Hull B | Aither | B | Quantum Drive | 8.4 | 22 | 381.8 | 276 |
| 241 | Esperia Prowler Utility | Huracan | B | Quantum Drive | 7.5 | 20 | 375.0 | 304 |
| 242 | Esperia Prowler Utility | Yaluk | D | Quantum Drive | 7.5 | 20 | 375.0 | 248 |
| 243 | Esperia Prowler Utility | Bolon | C | Quantum Drive | 7.5 | 20 | 375.0 | 276 |
| 244 | MISC Freelancer DUR | Nova | C | Quantum Drive | 6.7 | 18 | 372.2 | 211 |
| 245 | MISC Freelancer DUR | Spicule | A | Quantum Drive | 6.7 | 18 | 372.2 | 274 |
| 246 | MISC Freelancer DUR | Bolt | B | Quantum Drive | 6.7 | 18 | 372.2 | 232 |
| 247 | RSI Zeus Mk II ES | Nova | C | Quantum Drive | 6.7 | 18 | 372.2 | 211 |
| 248 | RSI Zeus Mk II ES | Spicule | A | Quantum Drive | 6.7 | 18 | 372.2 | 274 |
| 249 | RSI Zeus Mk II ES | Bolt | B | Quantum Drive | 6.7 | 18 | 372.2 | 232 |
| 250 | Crusader Mercury Star Runner | Odyssey | C | Quantum Drive | 8.1 | 22 | 368.2 | 238 |
| 251 | Crusader Mercury Star Runner | Khaos | C | Quantum Drive | 8.1 | 22 | 368.2 | 251 |
| 252 | Crusader Mercury Star Runner | Hemera | A | Quantum Drive | 8.1 | 22 | 368.2 | 326 |
| 253 | Crusader Mercury Star Runner | Sojourn | B | Quantum Drive | 8.1 | 22 | 368.2 | 262 |
| 254 | Crusader Mercury Star Runner | Flash | B | Quantum Drive | 8.1 | 22 | 368.2 | 290 |
| 255 | Crusader Mercury Star Runner | SparkFire | C | Quantum Drive | 8.1 | 22 | 368.2 | 301 |
| 256 | Crusader Mercury Star Runner | Torrent | C | Quantum Drive | 8.1 | 22 | 368.2 | 263 |
| 257 | Crusader Mercury Star Runner | Cascade | D | Quantum Drive | 8.1 | 22 | 368.2 | 237 |
| 258 | Crusader Mercury Star Runner | Quest | D | Quantum Drive | 8.1 | 22 | 368.2 | 214 |
| 259 | Crusader Mercury Star Runner | SunFire | B | Quantum Drive | 8.1 | 22 | 368.2 | 331 |
| 260 | Crusader Mercury Star Runner | Aither | B | Quantum Drive | 8.1 | 22 | 368.2 | 276 |
| 261 | Drake Corsair | Odyssey | C | Quantum Drive | 8.1 | 22 | 368.2 | 238 |
| 262 | Drake Corsair | Khaos | C | Quantum Drive | 8.1 | 22 | 368.2 | 251 |
| 263 | Drake Corsair | Hemera | A | Quantum Drive | 8.1 | 22 | 368.2 | 326 |
| 264 | Drake Corsair | Sojourn | B | Quantum Drive | 8.1 | 22 | 368.2 | 262 |
| 265 | Drake Corsair | Flash | B | Quantum Drive | 8.1 | 22 | 368.2 | 290 |
| 266 | Drake Corsair | SparkFire | C | Quantum Drive | 8.1 | 22 | 368.2 | 301 |
| 267 | Drake Corsair | Torrent ★ | C | Quantum Drive | 8.1 | 22 | 368.2 | 263 |
| 268 | Drake Corsair | Cascade | D | Quantum Drive | 8.1 | 22 | 368.2 | 237 |
| 269 | Drake Corsair | Quest | D | Quantum Drive | 8.1 | 22 | 368.2 | 214 |
| 270 | Drake Corsair | SunFire | B | Quantum Drive | 8.1 | 22 | 368.2 | 331 |
| 271 | Drake Corsair | Aither | B | Quantum Drive | 8.1 | 22 | 368.2 | 276 |
| 272 | Origin 400i | Odyssey | C | Quantum Drive | 8.1 | 22 | 368.2 | 238 |
| 273 | Origin 400i | Khaos | C | Quantum Drive | 8.1 | 22 | 368.2 | 251 |
| 274 | Origin 400i | Hemera | A | Quantum Drive | 8.1 | 22 | 368.2 | 326 |
| 275 | Origin 400i | Sojourn | B | Quantum Drive | 8.1 | 22 | 368.2 | 262 |
| 276 | Origin 400i | Flash | B | Quantum Drive | 8.1 | 22 | 368.2 | 290 |
| 277 | Origin 400i | SparkFire | C | Quantum Drive | 8.1 | 22 | 368.2 | 301 |
| 278 | Origin 400i | Torrent ★ | C | Quantum Drive | 8.1 | 22 | 368.2 | 263 |
| 279 | Origin 400i | Cascade | D | Quantum Drive | 8.1 | 22 | 368.2 | 237 |
| 280 | Origin 400i | Quest | D | Quantum Drive | 8.1 | 22 | 368.2 | 214 |
| 281 | Origin 400i | SunFire | B | Quantum Drive | 8.1 | 22 | 368.2 | 331 |
| 282 | Origin 400i | Aither | B | Quantum Drive | 8.1 | 22 | 368.2 | 276 |
| 283 | Anvil Asgard | Yeager | B | Quantum Drive | 7.7 | 21 | 366.7 | 224 |
| 284 | Anvil Asgard | Crossfield | C | Quantum Drive | 7.7 | 21 | 366.7 | 203 |
| 285 | Anvil Asgard | XL-1 | A | Quantum Drive | 7.7 | 21 | 366.7 | 264 |
| 286 | Anvil Valkyrie | Yeager | B | Quantum Drive | 7.7 | 21 | 366.7 | 224 |
| 287 | Anvil Valkyrie | Crossfield | C | Quantum Drive | 7.7 | 21 | 366.7 | 203 |
| 288 | Anvil Valkyrie | XL-1 | A | Quantum Drive | 7.7 | 21 | 366.7 | 264 |
| 289 | RSI Constellation Mk IV Taurus | Yeager | B | Quantum Drive | 7.7 | 21 | 366.7 | 224 |
| 290 | RSI Constellation Mk IV Taurus | Crossfield | C | Quantum Drive | 7.7 | 21 | 366.7 | 203 |
| 291 | RSI Constellation Mk IV Taurus | XL-1 | A | Quantum Drive | 7.7 | 21 | 366.7 | 264 |
| 292 | Argo RAFT | Huracan | B | Quantum Drive | 7.2 | 20 | 360.0 | 304 |
| 293 | Argo RAFT | Yaluk | D | Quantum Drive | 7.2 | 20 | 360.0 | 248 |
| 294 | Argo RAFT | Bolon ★ | C | Quantum Drive | 7.2 | 20 | 360.0 | 276 |
| 295 | Drake Cutlass Steel | Huracan | B | Quantum Drive | 7.2 | 20 | 360.0 | 304 |
| 296 | Drake Cutlass Steel | Yaluk | D | Quantum Drive | 7.2 | 20 | 360.0 | 248 |
| 297 | Drake Cutlass Steel | Bolon | C | Quantum Drive | 7.2 | 20 | 360.0 | 276 |
| 298 | Esperia Prowler Utility | Yeager | B | Quantum Drive | 7.5 | 21 | 357.1 | 224 |
| 299 | Esperia Prowler Utility | Crossfield | C | Quantum Drive | 7.5 | 21 | 357.1 | 203 |
| 300 | Esperia Prowler Utility | XL-1 | A | Quantum Drive | 7.5 | 21 | 357.1 | 264 |
| 301 | Argo MOLE | Nova | C | Quantum Drive | 6.4 | 18 | 355.6 | 211 |
| 302 | Argo MOLE | Spicule | A | Quantum Drive | 6.4 | 18 | 355.6 | 274 |
| 303 | Argo MOLE | Bolt | B | Quantum Drive | 6.4 | 18 | 355.6 | 232 |
| 304 | Argo MOTH | Nova | C | Quantum Drive | 6.4 | 18 | 355.6 | 211 |
| 305 | Argo MOTH | Spicule | A | Quantum Drive | 6.4 | 18 | 355.6 | 274 |
| 306 | Argo MOTH | Bolt | B | Quantum Drive | 6.4 | 18 | 355.6 | 232 |
| 307 | Argo SRV | Nova | C | Quantum Drive | 6.4 | 18 | 355.6 | 211 |
| 308 | Argo SRV | Spicule | A | Quantum Drive | 6.4 | 18 | 355.6 | 274 |
| 309 | Argo SRV | Bolt | B | Quantum Drive | 6.4 | 18 | 355.6 | 232 |
| 310 | MISC Freelancer MAX | Nova | C | Quantum Drive | 6.4 | 18 | 355.6 | 211 |
| 311 | MISC Freelancer MAX | Spicule | A | Quantum Drive | 6.4 | 18 | 355.6 | 274 |
| 312 | MISC Freelancer MAX | Bolt | B | Quantum Drive | 6.4 | 18 | 355.6 | 232 |
| 313 | Aegis Redeemer | Nova | C | Quantum Drive | 6.3 | 18 | 350.0 | 211 |
| 314 | Aegis Redeemer | Spicule | A | Quantum Drive | 6.3 | 18 | 350.0 | 274 |
| 315 | Aegis Redeemer | Bolt | B | Quantum Drive | 6.3 | 18 | 350.0 | 232 |
| 316 | Aegis Retaliator | Huracan | B | Quantum Drive | 7.0 | 20 | 350.0 | 304 |
| 317 | Aegis Retaliator | Yaluk | D | Quantum Drive | 7.0 | 20 | 350.0 | 248 |
| 318 | Aegis Retaliator | Bolon | C | Quantum Drive | 7.0 | 20 | 350.0 | 276 |
| 319 | Anvil Asgard | Odyssey ★ | C | Quantum Drive | 7.7 | 22 | 350.0 | 238 |
| 320 | Anvil Asgard | Khaos | C | Quantum Drive | 7.7 | 22 | 350.0 | 251 |
| 321 | Anvil Asgard | Hemera | A | Quantum Drive | 7.7 | 22 | 350.0 | 326 |
| 322 | Anvil Asgard | Sojourn | B | Quantum Drive | 7.7 | 22 | 350.0 | 262 |
| 323 | Anvil Asgard | Flash | B | Quantum Drive | 7.7 | 22 | 350.0 | 290 |
| 324 | Anvil Asgard | SparkFire | C | Quantum Drive | 7.7 | 22 | 350.0 | 301 |
| 325 | Anvil Asgard | Torrent | C | Quantum Drive | 7.7 | 22 | 350.0 | 263 |
| 326 | Anvil Asgard | Cascade | D | Quantum Drive | 7.7 | 22 | 350.0 | 237 |
| 327 | Anvil Asgard | Quest | D | Quantum Drive | 7.7 | 22 | 350.0 | 214 |
| 328 | Anvil Asgard | SunFire | B | Quantum Drive | 7.7 | 22 | 350.0 | 331 |
| 329 | Anvil Asgard | Aither | B | Quantum Drive | 7.7 | 22 | 350.0 | 276 |
| 330 | Anvil Valkyrie | Odyssey ★ | C | Quantum Drive | 7.7 | 22 | 350.0 | 238 |
| 331 | Anvil Valkyrie | Khaos | C | Quantum Drive | 7.7 | 22 | 350.0 | 251 |
| 332 | Anvil Valkyrie | Hemera | A | Quantum Drive | 7.7 | 22 | 350.0 | 326 |
| 333 | Anvil Valkyrie | Sojourn | B | Quantum Drive | 7.7 | 22 | 350.0 | 262 |
| 334 | Anvil Valkyrie | Flash | B | Quantum Drive | 7.7 | 22 | 350.0 | 290 |
| 335 | Anvil Valkyrie | SparkFire | C | Quantum Drive | 7.7 | 22 | 350.0 | 301 |
| 336 | Anvil Valkyrie | Torrent | C | Quantum Drive | 7.7 | 22 | 350.0 | 263 |
| 337 | Anvil Valkyrie | Cascade | D | Quantum Drive | 7.7 | 22 | 350.0 | 237 |
| 338 | Anvil Valkyrie | Quest | D | Quantum Drive | 7.7 | 22 | 350.0 | 214 |
| 339 | Anvil Valkyrie | SunFire | B | Quantum Drive | 7.7 | 22 | 350.0 | 331 |
| 340 | Anvil Valkyrie | Aither | B | Quantum Drive | 7.7 | 22 | 350.0 | 276 |
| 341 | RSI Constellation Mk IV Phoenix | Huracan | B | Quantum Drive | 7.0 | 20 | 350.0 | 304 |
| 342 | RSI Constellation Mk IV Phoenix | Yaluk | D | Quantum Drive | 7.0 | 20 | 350.0 | 248 |
| 343 | RSI Constellation Mk IV Phoenix | Bolon ★ | C | Quantum Drive | 7.0 | 20 | 350.0 | 276 |
| 344 | RSI Constellation Mk IV Taurus | Odyssey | C | Quantum Drive | 7.7 | 22 | 350.0 | 238 |
| 345 | RSI Constellation Mk IV Taurus | Khaos | C | Quantum Drive | 7.7 | 22 | 350.0 | 251 |
| 346 | RSI Constellation Mk IV Taurus | Hemera | A | Quantum Drive | 7.7 | 22 | 350.0 | 326 |
| 347 | RSI Constellation Mk IV Taurus | Sojourn | B | Quantum Drive | 7.7 | 22 | 350.0 | 262 |
| 348 | RSI Constellation Mk IV Taurus | Flash | B | Quantum Drive | 7.7 | 22 | 350.0 | 290 |
| 349 | RSI Constellation Mk IV Taurus | SparkFire | C | Quantum Drive | 7.7 | 22 | 350.0 | 301 |
| 350 | RSI Constellation Mk IV Taurus | Torrent | C | Quantum Drive | 7.7 | 22 | 350.0 | 263 |
| 351 | RSI Constellation Mk IV Taurus | Cascade | D | Quantum Drive | 7.7 | 22 | 350.0 | 237 |
| 352 | RSI Constellation Mk IV Taurus | Quest | D | Quantum Drive | 7.7 | 22 | 350.0 | 214 |
| 353 | RSI Constellation Mk IV Taurus | SunFire | B | Quantum Drive | 7.7 | 22 | 350.0 | 331 |
| 354 | RSI Constellation Mk IV Taurus | Aither | B | Quantum Drive | 7.7 | 22 | 350.0 | 276 |
| 355 | Argo RAFT | Yeager | B | Quantum Drive | 7.2 | 21 | 342.9 | 224 |
| 356 | Argo RAFT | Crossfield | C | Quantum Drive | 7.2 | 21 | 342.9 | 203 |
| 357 | Argo RAFT | XL-1 | A | Quantum Drive | 7.2 | 21 | 342.9 | 264 |
| 358 | Drake Cutlass Steel | Yeager | B | Quantum Drive | 7.2 | 21 | 342.9 | 224 |
| 359 | Drake Cutlass Steel | Crossfield ★ | C | Quantum Drive | 7.2 | 21 | 342.9 | 203 |
| 360 | Drake Cutlass Steel | XL-1 | A | Quantum Drive | 7.2 | 21 | 342.9 | 264 |
| 361 | Esperia Prowler Utility | Odyssey | C | Quantum Drive | 7.5 | 22 | 340.9 | 238 |
| 362 | Esperia Prowler Utility | Khaos | C | Quantum Drive | 7.5 | 22 | 340.9 | 251 |
| 363 | Esperia Prowler Utility | Hemera | A | Quantum Drive | 7.5 | 22 | 340.9 | 326 |
| 364 | Esperia Prowler Utility | Sojourn | B | Quantum Drive | 7.5 | 22 | 340.9 | 262 |
| 365 | Esperia Prowler Utility | Flash | B | Quantum Drive | 7.5 | 22 | 340.9 | 290 |
| 366 | Esperia Prowler Utility | SparkFire | C | Quantum Drive | 7.5 | 22 | 340.9 | 301 |
| 367 | Esperia Prowler Utility | Torrent | C | Quantum Drive | 7.5 | 22 | 340.9 | 263 |
| 368 | Esperia Prowler Utility | Cascade | D | Quantum Drive | 7.5 | 22 | 340.9 | 237 |
| 369 | Esperia Prowler Utility | Quest | D | Quantum Drive | 7.5 | 22 | 340.9 | 214 |
| 370 | Esperia Prowler Utility | SunFire | B | Quantum Drive | 7.5 | 22 | 340.9 | 331 |
| 371 | Esperia Prowler Utility | Aither | B | Quantum Drive | 7.5 | 22 | 340.9 | 276 |
| 372 | MISC Freelancer DUR | Huracan | B | Quantum Drive | 6.7 | 20 | 335.0 | 304 |
| 373 | MISC Freelancer DUR | Yaluk | D | Quantum Drive | 6.7 | 20 | 335.0 | 248 |
| 374 | MISC Freelancer DUR | Bolon | C | Quantum Drive | 6.7 | 20 | 335.0 | 276 |
| 375 | RSI Zeus Mk II ES | Huracan | B | Quantum Drive | 6.7 | 20 | 335.0 | 304 |
| 376 | RSI Zeus Mk II ES | Yaluk | D | Quantum Drive | 6.7 | 20 | 335.0 | 248 |
| 377 | RSI Zeus Mk II ES | Bolon | C | Quantum Drive | 6.7 | 20 | 335.0 | 276 |
| 378 | Aegis Retaliator | Yeager | B | Quantum Drive | 7.0 | 21 | 333.3 | 224 |
| 379 | Aegis Retaliator | Crossfield ★ | C | Quantum Drive | 7.0 | 21 | 333.3 | 203 |
| 380 | Aegis Retaliator | XL-1 | A | Quantum Drive | 7.0 | 21 | 333.3 | 264 |
| 381 | RSI Constellation Mk IV Phoenix | Yeager | B | Quantum Drive | 7.0 | 21 | 333.3 | 224 |
| 382 | RSI Constellation Mk IV Phoenix | Crossfield | C | Quantum Drive | 7.0 | 21 | 333.3 | 203 |
| 383 | RSI Constellation Mk IV Phoenix | XL-1 | A | Quantum Drive | 7.0 | 21 | 333.3 | 264 |
| 384 | Crusader A1 Spirit | Nova | C | Quantum Drive | 5.9 | 18 | 327.8 | 211 |
| 385 | Crusader A1 Spirit | Spicule | A | Quantum Drive | 5.9 | 18 | 327.8 | 274 |
| 386 | Crusader A1 Spirit | Bolt | B | Quantum Drive | 5.9 | 18 | 327.8 | 232 |
| 387 | Crusader Ares Star Fighter Inferno | Nova | C | Quantum Drive | 5.9 | 18 | 327.8 | 211 |
| 388 | Crusader Ares Star Fighter Inferno | Spicule | A | Quantum Drive | 5.9 | 18 | 327.8 | 274 |
| 389 | Crusader Ares Star Fighter Inferno | Bolt | B | Quantum Drive | 5.9 | 18 | 327.8 | 232 |
| 390 | Crusader Ares Star Fighter Ion | Nova | C | Quantum Drive | 5.9 | 18 | 327.8 | 211 |
| 391 | Crusader Ares Star Fighter Ion | Spicule | A | Quantum Drive | 5.9 | 18 | 327.8 | 274 |
| 392 | Crusader Ares Star Fighter Ion | Bolt | B | Quantum Drive | 5.9 | 18 | 327.8 | 232 |
| 393 | Crusader C1 Spirit | Nova | C | Quantum Drive | 5.9 | 18 | 327.8 | 211 |
| 394 | Crusader C1 Spirit | Spicule | A | Quantum Drive | 5.9 | 18 | 327.8 | 274 |
| 395 | Crusader C1 Spirit | Bolt | B | Quantum Drive | 5.9 | 18 | 327.8 | 232 |
| 396 | MISC Freelancer | Nova | C | Quantum Drive | 5.9 | 18 | 327.8 | 211 |
| 397 | MISC Freelancer | Spicule | A | Quantum Drive | 5.9 | 18 | 327.8 | 274 |
| 398 | MISC Freelancer | Bolt | B | Quantum Drive | 5.9 | 18 | 327.8 | 232 |
| 399 | MISC Freelancer MIS | Nova | C | Quantum Drive | 5.9 | 18 | 327.8 | 211 |
| 400 | MISC Freelancer MIS | Spicule | A | Quantum Drive | 5.9 | 18 | 327.8 | 274 |
| 401 | MISC Freelancer MIS | Bolt | B | Quantum Drive | 5.9 | 18 | 327.8 | 232 |
| 402 | Argo RAFT | Odyssey | C | Quantum Drive | 7.2 | 22 | 327.3 | 238 |
| 403 | Argo RAFT | Khaos | C | Quantum Drive | 7.2 | 22 | 327.3 | 251 |
| 404 | Argo RAFT | Hemera | A | Quantum Drive | 7.2 | 22 | 327.3 | 326 |
| 405 | Argo RAFT | Sojourn | B | Quantum Drive | 7.2 | 22 | 327.3 | 262 |
| 406 | Argo RAFT | Flash | B | Quantum Drive | 7.2 | 22 | 327.3 | 290 |
| 407 | Argo RAFT | SparkFire | C | Quantum Drive | 7.2 | 22 | 327.3 | 301 |
| 408 | Argo RAFT | Torrent | C | Quantum Drive | 7.2 | 22 | 327.3 | 263 |
| 409 | Argo RAFT | Cascade | D | Quantum Drive | 7.2 | 22 | 327.3 | 237 |
| 410 | Argo RAFT | Quest | D | Quantum Drive | 7.2 | 22 | 327.3 | 214 |
| 411 | Argo RAFT | SunFire | B | Quantum Drive | 7.2 | 22 | 327.3 | 331 |
| 412 | Argo RAFT | Aither | B | Quantum Drive | 7.2 | 22 | 327.3 | 276 |
| 413 | Drake Cutlass Steel | Odyssey | C | Quantum Drive | 7.2 | 22 | 327.3 | 238 |
| 414 | Drake Cutlass Steel | Khaos | C | Quantum Drive | 7.2 | 22 | 327.3 | 251 |
| 415 | Drake Cutlass Steel | Hemera | A | Quantum Drive | 7.2 | 22 | 327.3 | 326 |
| 416 | Drake Cutlass Steel | Sojourn | B | Quantum Drive | 7.2 | 22 | 327.3 | 262 |
| 417 | Drake Cutlass Steel | Flash | B | Quantum Drive | 7.2 | 22 | 327.3 | 290 |
| 418 | Drake Cutlass Steel | SparkFire | C | Quantum Drive | 7.2 | 22 | 327.3 | 301 |
| 419 | Drake Cutlass Steel | Torrent | C | Quantum Drive | 7.2 | 22 | 327.3 | 263 |
| 420 | Drake Cutlass Steel | Cascade | D | Quantum Drive | 7.2 | 22 | 327.3 | 237 |
| 421 | Drake Cutlass Steel | Quest | D | Quantum Drive | 7.2 | 22 | 327.3 | 214 |
| 422 | Drake Cutlass Steel | SunFire | B | Quantum Drive | 7.2 | 22 | 327.3 | 331 |
| 423 | Drake Cutlass Steel | Aither | B | Quantum Drive | 7.2 | 22 | 327.3 | 276 |
| 424 | Argo MOLE | Huracan ★ | B | Quantum Drive | 6.4 | 20 | 320.0 | 304 |
| 425 | Argo MOLE | Yaluk | D | Quantum Drive | 6.4 | 20 | 320.0 | 248 |
| 426 | Argo MOLE | Bolon | C | Quantum Drive | 6.4 | 20 | 320.0 | 276 |
| 427 | Argo MOTH | Huracan ★ | B | Quantum Drive | 6.4 | 20 | 320.0 | 304 |
| 428 | Argo MOTH | Yaluk | D | Quantum Drive | 6.4 | 20 | 320.0 | 248 |
| 429 | Argo MOTH | Bolon | C | Quantum Drive | 6.4 | 20 | 320.0 | 276 |
| 430 | Argo SRV | Huracan ★ | B | Quantum Drive | 6.4 | 20 | 320.0 | 304 |
| 431 | Argo SRV | Yaluk | D | Quantum Drive | 6.4 | 20 | 320.0 | 248 |
| 432 | Argo SRV | Bolon | C | Quantum Drive | 6.4 | 20 | 320.0 | 276 |
| 433 | MISC Freelancer MAX | Huracan | B | Quantum Drive | 6.4 | 20 | 320.0 | 304 |
| 434 | MISC Freelancer MAX | Yaluk | D | Quantum Drive | 6.4 | 20 | 320.0 | 248 |
| 435 | MISC Freelancer MAX | Bolon | C | Quantum Drive | 6.4 | 20 | 320.0 | 276 |
| 436 | MISC Freelancer DUR | Yeager | B | Quantum Drive | 6.7 | 21 | 319.0 | 224 |
| 437 | MISC Freelancer DUR | Crossfield | C | Quantum Drive | 6.7 | 21 | 319.0 | 203 |
| 438 | MISC Freelancer DUR | XL-1 | A | Quantum Drive | 6.7 | 21 | 319.0 | 264 |
| 439 | RSI Zeus Mk II ES | Yeager | B | Quantum Drive | 6.7 | 21 | 319.0 | 224 |
| 440 | RSI Zeus Mk II ES | Crossfield | C | Quantum Drive | 6.7 | 21 | 319.0 | 203 |
| 441 | RSI Zeus Mk II ES | XL-1 | A | Quantum Drive | 6.7 | 21 | 319.0 | 264 |
| 442 | Aegis Retaliator | Odyssey | C | Quantum Drive | 7.0 | 22 | 318.2 | 238 |
| 443 | Aegis Retaliator | Khaos | C | Quantum Drive | 7.0 | 22 | 318.2 | 251 |
| 444 | Aegis Retaliator | Hemera | A | Quantum Drive | 7.0 | 22 | 318.2 | 326 |
| 445 | Aegis Retaliator | Sojourn | B | Quantum Drive | 7.0 | 22 | 318.2 | 262 |
| 446 | Aegis Retaliator | Flash | B | Quantum Drive | 7.0 | 22 | 318.2 | 290 |
| 447 | Aegis Retaliator | SparkFire | C | Quantum Drive | 7.0 | 22 | 318.2 | 301 |
| 448 | Aegis Retaliator | Torrent | C | Quantum Drive | 7.0 | 22 | 318.2 | 263 |
| 449 | Aegis Retaliator | Cascade | D | Quantum Drive | 7.0 | 22 | 318.2 | 237 |
| 450 | Aegis Retaliator | Quest | D | Quantum Drive | 7.0 | 22 | 318.2 | 214 |
| 451 | Aegis Retaliator | SunFire | B | Quantum Drive | 7.0 | 22 | 318.2 | 331 |
| 452 | Aegis Retaliator | Aither | B | Quantum Drive | 7.0 | 22 | 318.2 | 276 |
| 453 | RSI Constellation Mk IV Phoenix | Odyssey | C | Quantum Drive | 7.0 | 22 | 318.2 | 238 |
| 454 | RSI Constellation Mk IV Phoenix | Khaos | C | Quantum Drive | 7.0 | 22 | 318.2 | 251 |
| 455 | RSI Constellation Mk IV Phoenix | Hemera | A | Quantum Drive | 7.0 | 22 | 318.2 | 326 |
| 456 | RSI Constellation Mk IV Phoenix | Sojourn | B | Quantum Drive | 7.0 | 22 | 318.2 | 262 |
| 457 | RSI Constellation Mk IV Phoenix | Flash | B | Quantum Drive | 7.0 | 22 | 318.2 | 290 |
| 458 | RSI Constellation Mk IV Phoenix | SparkFire | C | Quantum Drive | 7.0 | 22 | 318.2 | 301 |
| 459 | RSI Constellation Mk IV Phoenix | Torrent | C | Quantum Drive | 7.0 | 22 | 318.2 | 263 |
| 460 | RSI Constellation Mk IV Phoenix | Cascade | D | Quantum Drive | 7.0 | 22 | 318.2 | 237 |
| 461 | RSI Constellation Mk IV Phoenix | Quest | D | Quantum Drive | 7.0 | 22 | 318.2 | 214 |
| 462 | RSI Constellation Mk IV Phoenix | SunFire | B | Quantum Drive | 7.0 | 22 | 318.2 | 331 |
| 463 | RSI Constellation Mk IV Phoenix | Aither | B | Quantum Drive | 7.0 | 22 | 318.2 | 276 |
| 464 | Aegis Redeemer | Huracan | B | Quantum Drive | 6.3 | 20 | 315.0 | 304 |
| 465 | Aegis Redeemer | Yaluk | D | Quantum Drive | 6.3 | 20 | 315.0 | 248 |
| 466 | Aegis Redeemer | Bolon | C | Quantum Drive | 6.3 | 20 | 315.0 | 276 |
| 467 | Aegis Vanguard Harbinger | Nova | C | Quantum Drive | 5.5 | 18 | 305.6 | 211 |
| 468 | Aegis Vanguard Harbinger | Spicule | A | Quantum Drive | 5.5 | 18 | 305.6 | 274 |
| 469 | Aegis Vanguard Harbinger | Bolt | B | Quantum Drive | 5.5 | 18 | 305.6 | 232 |
| 470 | Aegis Vanguard Sentinel | Nova ★ | C | Quantum Drive | 5.5 | 18 | 305.6 | 211 |
| 471 | Aegis Vanguard Sentinel | Spicule | A | Quantum Drive | 5.5 | 18 | 305.6 | 274 |
| 472 | Aegis Vanguard Sentinel | Bolt | B | Quantum Drive | 5.5 | 18 | 305.6 | 232 |
| 473 | Aegis Vanguard Warden | Nova | C | Quantum Drive | 5.5 | 18 | 305.6 | 211 |
| 474 | Aegis Vanguard Warden | Spicule | A | Quantum Drive | 5.5 | 18 | 305.6 | 274 |
| 475 | Aegis Vanguard Warden | Bolt | B | Quantum Drive | 5.5 | 18 | 305.6 | 232 |
| 476 | Argo MOLE | Yeager | B | Quantum Drive | 6.4 | 21 | 304.8 | 224 |
| 477 | Argo MOLE | Crossfield | C | Quantum Drive | 6.4 | 21 | 304.8 | 203 |
| 478 | Argo MOLE | XL-1 | A | Quantum Drive | 6.4 | 21 | 304.8 | 264 |
| 479 | Argo MOTH | Yeager | B | Quantum Drive | 6.4 | 21 | 304.8 | 224 |
| 480 | Argo MOTH | Crossfield | C | Quantum Drive | 6.4 | 21 | 304.8 | 203 |
| 481 | Argo MOTH | XL-1 | A | Quantum Drive | 6.4 | 21 | 304.8 | 264 |
| 482 | Argo SRV | Yeager | B | Quantum Drive | 6.4 | 21 | 304.8 | 224 |
| 483 | Argo SRV | Crossfield | C | Quantum Drive | 6.4 | 21 | 304.8 | 203 |
| 484 | Argo SRV | XL-1 | A | Quantum Drive | 6.4 | 21 | 304.8 | 264 |
| 485 | MISC Freelancer MAX | Yeager | B | Quantum Drive | 6.4 | 21 | 304.8 | 224 |
| 486 | MISC Freelancer MAX | Crossfield | C | Quantum Drive | 6.4 | 21 | 304.8 | 203 |
| 487 | MISC Freelancer MAX | XL-1 | A | Quantum Drive | 6.4 | 21 | 304.8 | 264 |
| 488 | MISC Freelancer DUR | Odyssey ★ | C | Quantum Drive | 6.7 | 22 | 304.5 | 238 |
| 489 | MISC Freelancer DUR | Khaos | C | Quantum Drive | 6.7 | 22 | 304.5 | 251 |
| 490 | MISC Freelancer DUR | Hemera | A | Quantum Drive | 6.7 | 22 | 304.5 | 326 |
| 491 | MISC Freelancer DUR | Sojourn | B | Quantum Drive | 6.7 | 22 | 304.5 | 262 |
| 492 | MISC Freelancer DUR | Flash | B | Quantum Drive | 6.7 | 22 | 304.5 | 290 |
| 493 | MISC Freelancer DUR | SparkFire | C | Quantum Drive | 6.7 | 22 | 304.5 | 301 |
| 494 | MISC Freelancer DUR | Torrent | C | Quantum Drive | 6.7 | 22 | 304.5 | 263 |
| 495 | MISC Freelancer DUR | Cascade | D | Quantum Drive | 6.7 | 22 | 304.5 | 237 |
| 496 | MISC Freelancer DUR | Quest | D | Quantum Drive | 6.7 | 22 | 304.5 | 214 |
| 497 | MISC Freelancer DUR | SunFire | B | Quantum Drive | 6.7 | 22 | 304.5 | 331 |
| 498 | MISC Freelancer DUR | Aither | B | Quantum Drive | 6.7 | 22 | 304.5 | 276 |
| 499 | RSI Zeus Mk II ES | Odyssey | C | Quantum Drive | 6.7 | 22 | 304.5 | 238 |
| 500 | RSI Zeus Mk II ES | Khaos ★ | C | Quantum Drive | 6.7 | 22 | 304.5 | 251 |
| 501 | RSI Zeus Mk II ES | Hemera | A | Quantum Drive | 6.7 | 22 | 304.5 | 326 |
| 502 | RSI Zeus Mk II ES | Sojourn | B | Quantum Drive | 6.7 | 22 | 304.5 | 262 |
| 503 | RSI Zeus Mk II ES | Flash | B | Quantum Drive | 6.7 | 22 | 304.5 | 290 |
| 504 | RSI Zeus Mk II ES | SparkFire | C | Quantum Drive | 6.7 | 22 | 304.5 | 301 |
| 505 | RSI Zeus Mk II ES | Torrent | C | Quantum Drive | 6.7 | 22 | 304.5 | 263 |
| 506 | RSI Zeus Mk II ES | Cascade | D | Quantum Drive | 6.7 | 22 | 304.5 | 237 |
| 507 | RSI Zeus Mk II ES | Quest | D | Quantum Drive | 6.7 | 22 | 304.5 | 214 |
| 508 | RSI Zeus Mk II ES | SunFire | B | Quantum Drive | 6.7 | 22 | 304.5 | 331 |
| 509 | RSI Zeus Mk II ES | Aither | B | Quantum Drive | 6.7 | 22 | 304.5 | 276 |
| 510 | Aegis Redeemer | Yeager | B | Quantum Drive | 6.3 | 21 | 300.0 | 224 |
| 511 | Aegis Redeemer | Crossfield ★ | C | Quantum Drive | 6.3 | 21 | 300.0 | 203 |
| 512 | Aegis Redeemer | XL-1 | A | Quantum Drive | 6.3 | 21 | 300.0 | 264 |
| 513 | Crusader A1 Spirit | Huracan | B | Quantum Drive | 5.9 | 20 | 295.0 | 304 |
| 514 | Crusader A1 Spirit | Yaluk | D | Quantum Drive | 5.9 | 20 | 295.0 | 248 |
| 515 | Crusader A1 Spirit | Bolon | C | Quantum Drive | 5.9 | 20 | 295.0 | 276 |
| 516 | Crusader Ares Star Fighter Inferno | Huracan | B | Quantum Drive | 5.9 | 20 | 295.0 | 304 |
| 517 | Crusader Ares Star Fighter Inferno | Yaluk | D | Quantum Drive | 5.9 | 20 | 295.0 | 248 |
| 518 | Crusader Ares Star Fighter Inferno | Bolon | C | Quantum Drive | 5.9 | 20 | 295.0 | 276 |
| 519 | Crusader Ares Star Fighter Ion | Huracan | B | Quantum Drive | 5.9 | 20 | 295.0 | 304 |
| 520 | Crusader Ares Star Fighter Ion | Yaluk | D | Quantum Drive | 5.9 | 20 | 295.0 | 248 |
| 521 | Crusader Ares Star Fighter Ion | Bolon | C | Quantum Drive | 5.9 | 20 | 295.0 | 276 |
| 522 | Crusader C1 Spirit | Huracan | B | Quantum Drive | 5.9 | 20 | 295.0 | 304 |
| 523 | Crusader C1 Spirit | Yaluk | D | Quantum Drive | 5.9 | 20 | 295.0 | 248 |
| 524 | Crusader C1 Spirit | Bolon | C | Quantum Drive | 5.9 | 20 | 295.0 | 276 |
| 525 | MISC Freelancer | Huracan | B | Quantum Drive | 5.9 | 20 | 295.0 | 304 |
| 526 | MISC Freelancer | Yaluk | D | Quantum Drive | 5.9 | 20 | 295.0 | 248 |
| 527 | MISC Freelancer | Bolon | C | Quantum Drive | 5.9 | 20 | 295.0 | 276 |
| 528 | MISC Freelancer MIS | Huracan | B | Quantum Drive | 5.9 | 20 | 295.0 | 304 |
| 529 | MISC Freelancer MIS | Yaluk | D | Quantum Drive | 5.9 | 20 | 295.0 | 248 |
| 530 | MISC Freelancer MIS | Bolon | C | Quantum Drive | 5.9 | 20 | 295.0 | 276 |
| 531 | Argo MOLE | Odyssey | C | Quantum Drive | 6.4 | 22 | 290.9 | 238 |
| 532 | Argo MOLE | Khaos | C | Quantum Drive | 6.4 | 22 | 290.9 | 251 |
| 533 | Argo MOLE | Hemera | A | Quantum Drive | 6.4 | 22 | 290.9 | 326 |
| 534 | Argo MOLE | Sojourn | B | Quantum Drive | 6.4 | 22 | 290.9 | 262 |
| 535 | Argo MOLE | Flash | B | Quantum Drive | 6.4 | 22 | 290.9 | 290 |
| 536 | Argo MOLE | SparkFire | C | Quantum Drive | 6.4 | 22 | 290.9 | 301 |
| 537 | Argo MOLE | Torrent | C | Quantum Drive | 6.4 | 22 | 290.9 | 263 |
| 538 | Argo MOLE | Cascade | D | Quantum Drive | 6.4 | 22 | 290.9 | 237 |
| 539 | Argo MOLE | Quest | D | Quantum Drive | 6.4 | 22 | 290.9 | 214 |
| 540 | Argo MOLE | SunFire | B | Quantum Drive | 6.4 | 22 | 290.9 | 331 |
| 541 | Argo MOLE | Aither | B | Quantum Drive | 6.4 | 22 | 290.9 | 276 |
| 542 | Argo MOTH | Odyssey | C | Quantum Drive | 6.4 | 22 | 290.9 | 238 |
| 543 | Argo MOTH | Khaos | C | Quantum Drive | 6.4 | 22 | 290.9 | 251 |
| 544 | Argo MOTH | Hemera | A | Quantum Drive | 6.4 | 22 | 290.9 | 326 |
| 545 | Argo MOTH | Sojourn | B | Quantum Drive | 6.4 | 22 | 290.9 | 262 |
| 546 | Argo MOTH | Flash | B | Quantum Drive | 6.4 | 22 | 290.9 | 290 |
| 547 | Argo MOTH | SparkFire | C | Quantum Drive | 6.4 | 22 | 290.9 | 301 |
| 548 | Argo MOTH | Torrent | C | Quantum Drive | 6.4 | 22 | 290.9 | 263 |
| 549 | Argo MOTH | Cascade | D | Quantum Drive | 6.4 | 22 | 290.9 | 237 |
| 550 | Argo MOTH | Quest | D | Quantum Drive | 6.4 | 22 | 290.9 | 214 |
| 551 | Argo MOTH | SunFire | B | Quantum Drive | 6.4 | 22 | 290.9 | 331 |
| 552 | Argo MOTH | Aither | B | Quantum Drive | 6.4 | 22 | 290.9 | 276 |
| 553 | Argo SRV | Odyssey | C | Quantum Drive | 6.4 | 22 | 290.9 | 238 |
| 554 | Argo SRV | Khaos | C | Quantum Drive | 6.4 | 22 | 290.9 | 251 |
| 555 | Argo SRV | Hemera | A | Quantum Drive | 6.4 | 22 | 290.9 | 326 |
| 556 | Argo SRV | Sojourn | B | Quantum Drive | 6.4 | 22 | 290.9 | 262 |
| 557 | Argo SRV | Flash | B | Quantum Drive | 6.4 | 22 | 290.9 | 290 |
| 558 | Argo SRV | SparkFire | C | Quantum Drive | 6.4 | 22 | 290.9 | 301 |
| 559 | Argo SRV | Torrent | C | Quantum Drive | 6.4 | 22 | 290.9 | 263 |
| 560 | Argo SRV | Cascade | D | Quantum Drive | 6.4 | 22 | 290.9 | 237 |
| 561 | Argo SRV | Quest | D | Quantum Drive | 6.4 | 22 | 290.9 | 214 |
| 562 | Argo SRV | SunFire | B | Quantum Drive | 6.4 | 22 | 290.9 | 331 |
| 563 | Argo SRV | Aither | B | Quantum Drive | 6.4 | 22 | 290.9 | 276 |
| 564 | MISC Freelancer MAX | Odyssey ★ | C | Quantum Drive | 6.4 | 22 | 290.9 | 238 |
| 565 | MISC Freelancer MAX | Khaos | C | Quantum Drive | 6.4 | 22 | 290.9 | 251 |
| 566 | MISC Freelancer MAX | Hemera | A | Quantum Drive | 6.4 | 22 | 290.9 | 326 |
| 567 | MISC Freelancer MAX | Sojourn | B | Quantum Drive | 6.4 | 22 | 290.9 | 262 |
| 568 | MISC Freelancer MAX | Flash | B | Quantum Drive | 6.4 | 22 | 290.9 | 290 |
| 569 | MISC Freelancer MAX | SparkFire | C | Quantum Drive | 6.4 | 22 | 290.9 | 301 |
| 570 | MISC Freelancer MAX | Torrent | C | Quantum Drive | 6.4 | 22 | 290.9 | 263 |
| 571 | MISC Freelancer MAX | Cascade | D | Quantum Drive | 6.4 | 22 | 290.9 | 237 |
| 572 | MISC Freelancer MAX | Quest | D | Quantum Drive | 6.4 | 22 | 290.9 | 214 |
| 573 | MISC Freelancer MAX | SunFire | B | Quantum Drive | 6.4 | 22 | 290.9 | 331 |
| 574 | MISC Freelancer MAX | Aither | B | Quantum Drive | 6.4 | 22 | 290.9 | 276 |
| 575 | Aegis Redeemer | Odyssey | C | Quantum Drive | 6.3 | 22 | 286.4 | 238 |
| 576 | Aegis Redeemer | Khaos | C | Quantum Drive | 6.3 | 22 | 286.4 | 251 |
| 577 | Aegis Redeemer | Hemera | A | Quantum Drive | 6.3 | 22 | 286.4 | 326 |
| 578 | Aegis Redeemer | Sojourn | B | Quantum Drive | 6.3 | 22 | 286.4 | 262 |
| 579 | Aegis Redeemer | Flash | B | Quantum Drive | 6.3 | 22 | 286.4 | 290 |
| 580 | Aegis Redeemer | SparkFire | C | Quantum Drive | 6.3 | 22 | 286.4 | 301 |
| 581 | Aegis Redeemer | Torrent | C | Quantum Drive | 6.3 | 22 | 286.4 | 263 |
| 582 | Aegis Redeemer | Cascade | D | Quantum Drive | 6.3 | 22 | 286.4 | 237 |
| 583 | Aegis Redeemer | Quest | D | Quantum Drive | 6.3 | 22 | 286.4 | 214 |
| 584 | Aegis Redeemer | SunFire | B | Quantum Drive | 6.3 | 22 | 286.4 | 331 |
| 585 | Aegis Redeemer | Aither | B | Quantum Drive | 6.3 | 22 | 286.4 | 276 |
| 586 | Aegis Vanguard Hoplite | Nova | C | Quantum Drive | 5.1 | 18 | 283.3 | 211 |
| 587 | Aegis Vanguard Hoplite | Spicule | A | Quantum Drive | 5.1 | 18 | 283.3 | 274 |
| 588 | Aegis Vanguard Hoplite | Bolt | B | Quantum Drive | 5.1 | 18 | 283.3 | 232 |
| 589 | Crusader A1 Spirit | Yeager ★ | B | Quantum Drive | 5.9 | 21 | 281.0 | 224 |
| 590 | Crusader A1 Spirit | Crossfield | C | Quantum Drive | 5.9 | 21 | 281.0 | 203 |
| 591 | Crusader A1 Spirit | XL-1 | A | Quantum Drive | 5.9 | 21 | 281.0 | 264 |
| 592 | Crusader Ares Star Fighter Inferno | Yeager | B | Quantum Drive | 5.9 | 21 | 281.0 | 224 |
| 593 | Crusader Ares Star Fighter Inferno | Crossfield ★ | C | Quantum Drive | 5.9 | 21 | 281.0 | 203 |
| 594 | Crusader Ares Star Fighter Inferno | XL-1 | A | Quantum Drive | 5.9 | 21 | 281.0 | 264 |
| 595 | Crusader Ares Star Fighter Ion | Yeager | B | Quantum Drive | 5.9 | 21 | 281.0 | 224 |
| 596 | Crusader Ares Star Fighter Ion | Crossfield ★ | C | Quantum Drive | 5.9 | 21 | 281.0 | 203 |
| 597 | Crusader Ares Star Fighter Ion | XL-1 | A | Quantum Drive | 5.9 | 21 | 281.0 | 264 |
| 598 | Crusader C1 Spirit | Yeager ★ | B | Quantum Drive | 5.9 | 21 | 281.0 | 224 |
| 599 | Crusader C1 Spirit | Crossfield | C | Quantum Drive | 5.9 | 21 | 281.0 | 203 |
| 600 | Crusader C1 Spirit | XL-1 | A | Quantum Drive | 5.9 | 21 | 281.0 | 264 |
| 601 | MISC Freelancer | Yeager | B | Quantum Drive | 5.9 | 21 | 281.0 | 224 |
| 602 | MISC Freelancer | Crossfield | C | Quantum Drive | 5.9 | 21 | 281.0 | 203 |
| 603 | MISC Freelancer | XL-1 | A | Quantum Drive | 5.9 | 21 | 281.0 | 264 |
| 604 | MISC Freelancer MIS | Yeager | B | Quantum Drive | 5.9 | 21 | 281.0 | 224 |
| 605 | MISC Freelancer MIS | Crossfield ★ | C | Quantum Drive | 5.9 | 21 | 281.0 | 203 |
| 606 | MISC Freelancer MIS | XL-1 | A | Quantum Drive | 5.9 | 21 | 281.0 | 264 |
| 607 | Aegis Vanguard Harbinger | Huracan | B | Quantum Drive | 5.5 | 20 | 275.0 | 304 |
| 608 | Aegis Vanguard Harbinger | Yaluk | D | Quantum Drive | 5.5 | 20 | 275.0 | 248 |
| 609 | Aegis Vanguard Harbinger | Bolon | C | Quantum Drive | 5.5 | 20 | 275.0 | 276 |
| 610 | Aegis Vanguard Sentinel | Huracan | B | Quantum Drive | 5.5 | 20 | 275.0 | 304 |
| 611 | Aegis Vanguard Sentinel | Yaluk | D | Quantum Drive | 5.5 | 20 | 275.0 | 248 |
| 612 | Aegis Vanguard Sentinel | Bolon | C | Quantum Drive | 5.5 | 20 | 275.0 | 276 |
| 613 | Aegis Vanguard Warden | Huracan | B | Quantum Drive | 5.5 | 20 | 275.0 | 304 |
| 614 | Aegis Vanguard Warden | Yaluk | D | Quantum Drive | 5.5 | 20 | 275.0 | 248 |
| 615 | Aegis Vanguard Warden | Bolon | C | Quantum Drive | 5.5 | 20 | 275.0 | 276 |
| 616 | Crusader A1 Spirit | Odyssey | C | Quantum Drive | 5.9 | 22 | 268.2 | 238 |
| 617 | Crusader A1 Spirit | Khaos | C | Quantum Drive | 5.9 | 22 | 268.2 | 251 |
| 618 | Crusader A1 Spirit | Hemera | A | Quantum Drive | 5.9 | 22 | 268.2 | 326 |
| 619 | Crusader A1 Spirit | Sojourn | B | Quantum Drive | 5.9 | 22 | 268.2 | 262 |
| 620 | Crusader A1 Spirit | Flash | B | Quantum Drive | 5.9 | 22 | 268.2 | 290 |
| 621 | Crusader A1 Spirit | SparkFire | C | Quantum Drive | 5.9 | 22 | 268.2 | 301 |
| 622 | Crusader A1 Spirit | Torrent | C | Quantum Drive | 5.9 | 22 | 268.2 | 263 |
| 623 | Crusader A1 Spirit | Cascade | D | Quantum Drive | 5.9 | 22 | 268.2 | 237 |
| 624 | Crusader A1 Spirit | Quest | D | Quantum Drive | 5.9 | 22 | 268.2 | 214 |
| 625 | Crusader A1 Spirit | SunFire | B | Quantum Drive | 5.9 | 22 | 268.2 | 331 |
| 626 | Crusader A1 Spirit | Aither | B | Quantum Drive | 5.9 | 22 | 268.2 | 276 |
| 627 | Crusader Ares Star Fighter Inferno | Odyssey | C | Quantum Drive | 5.9 | 22 | 268.2 | 238 |
| 628 | Crusader Ares Star Fighter Inferno | Khaos | C | Quantum Drive | 5.9 | 22 | 268.2 | 251 |
| 629 | Crusader Ares Star Fighter Inferno | Hemera | A | Quantum Drive | 5.9 | 22 | 268.2 | 326 |
| 630 | Crusader Ares Star Fighter Inferno | Sojourn | B | Quantum Drive | 5.9 | 22 | 268.2 | 262 |
| 631 | Crusader Ares Star Fighter Inferno | Flash | B | Quantum Drive | 5.9 | 22 | 268.2 | 290 |
| 632 | Crusader Ares Star Fighter Inferno | SparkFire | C | Quantum Drive | 5.9 | 22 | 268.2 | 301 |
| 633 | Crusader Ares Star Fighter Inferno | Torrent | C | Quantum Drive | 5.9 | 22 | 268.2 | 263 |
| 634 | Crusader Ares Star Fighter Inferno | Cascade | D | Quantum Drive | 5.9 | 22 | 268.2 | 237 |
| 635 | Crusader Ares Star Fighter Inferno | Quest | D | Quantum Drive | 5.9 | 22 | 268.2 | 214 |
| 636 | Crusader Ares Star Fighter Inferno | SunFire | B | Quantum Drive | 5.9 | 22 | 268.2 | 331 |
| 637 | Crusader Ares Star Fighter Inferno | Aither | B | Quantum Drive | 5.9 | 22 | 268.2 | 276 |
| 638 | Crusader Ares Star Fighter Ion | Odyssey | C | Quantum Drive | 5.9 | 22 | 268.2 | 238 |
| 639 | Crusader Ares Star Fighter Ion | Khaos | C | Quantum Drive | 5.9 | 22 | 268.2 | 251 |
| 640 | Crusader Ares Star Fighter Ion | Hemera | A | Quantum Drive | 5.9 | 22 | 268.2 | 326 |
| 641 | Crusader Ares Star Fighter Ion | Sojourn | B | Quantum Drive | 5.9 | 22 | 268.2 | 262 |
| 642 | Crusader Ares Star Fighter Ion | Flash | B | Quantum Drive | 5.9 | 22 | 268.2 | 290 |
| 643 | Crusader Ares Star Fighter Ion | SparkFire | C | Quantum Drive | 5.9 | 22 | 268.2 | 301 |
| 644 | Crusader Ares Star Fighter Ion | Torrent | C | Quantum Drive | 5.9 | 22 | 268.2 | 263 |
| 645 | Crusader Ares Star Fighter Ion | Cascade | D | Quantum Drive | 5.9 | 22 | 268.2 | 237 |
| 646 | Crusader Ares Star Fighter Ion | Quest | D | Quantum Drive | 5.9 | 22 | 268.2 | 214 |
| 647 | Crusader Ares Star Fighter Ion | SunFire | B | Quantum Drive | 5.9 | 22 | 268.2 | 331 |
| 648 | Crusader Ares Star Fighter Ion | Aither | B | Quantum Drive | 5.9 | 22 | 268.2 | 276 |
| 649 | Crusader C1 Spirit | Odyssey | C | Quantum Drive | 5.9 | 22 | 268.2 | 238 |
| 650 | Crusader C1 Spirit | Khaos | C | Quantum Drive | 5.9 | 22 | 268.2 | 251 |
| 651 | Crusader C1 Spirit | Hemera | A | Quantum Drive | 5.9 | 22 | 268.2 | 326 |
| 652 | Crusader C1 Spirit | Sojourn | B | Quantum Drive | 5.9 | 22 | 268.2 | 262 |
| 653 | Crusader C1 Spirit | Flash | B | Quantum Drive | 5.9 | 22 | 268.2 | 290 |
| 654 | Crusader C1 Spirit | SparkFire | C | Quantum Drive | 5.9 | 22 | 268.2 | 301 |
| 655 | Crusader C1 Spirit | Torrent | C | Quantum Drive | 5.9 | 22 | 268.2 | 263 |
| 656 | Crusader C1 Spirit | Cascade | D | Quantum Drive | 5.9 | 22 | 268.2 | 237 |
| 657 | Crusader C1 Spirit | Quest | D | Quantum Drive | 5.9 | 22 | 268.2 | 214 |
| 658 | Crusader C1 Spirit | SunFire | B | Quantum Drive | 5.9 | 22 | 268.2 | 331 |
| 659 | Crusader C1 Spirit | Aither | B | Quantum Drive | 5.9 | 22 | 268.2 | 276 |
| 660 | MISC Freelancer | Odyssey ★ | C | Quantum Drive | 5.9 | 22 | 268.2 | 238 |
| 661 | MISC Freelancer | Khaos | C | Quantum Drive | 5.9 | 22 | 268.2 | 251 |
| 662 | MISC Freelancer | Hemera | A | Quantum Drive | 5.9 | 22 | 268.2 | 326 |
| 663 | MISC Freelancer | Sojourn | B | Quantum Drive | 5.9 | 22 | 268.2 | 262 |
| 664 | MISC Freelancer | Flash | B | Quantum Drive | 5.9 | 22 | 268.2 | 290 |
| 665 | MISC Freelancer | SparkFire | C | Quantum Drive | 5.9 | 22 | 268.2 | 301 |
| 666 | MISC Freelancer | Torrent | C | Quantum Drive | 5.9 | 22 | 268.2 | 263 |
| 667 | MISC Freelancer | Cascade | D | Quantum Drive | 5.9 | 22 | 268.2 | 237 |
| 668 | MISC Freelancer | Quest | D | Quantum Drive | 5.9 | 22 | 268.2 | 214 |
| 669 | MISC Freelancer | SunFire | B | Quantum Drive | 5.9 | 22 | 268.2 | 331 |
| 670 | MISC Freelancer | Aither | B | Quantum Drive | 5.9 | 22 | 268.2 | 276 |
| 671 | MISC Freelancer MIS | Odyssey | C | Quantum Drive | 5.9 | 22 | 268.2 | 238 |
| 672 | MISC Freelancer MIS | Khaos | C | Quantum Drive | 5.9 | 22 | 268.2 | 251 |
| 673 | MISC Freelancer MIS | Hemera | A | Quantum Drive | 5.9 | 22 | 268.2 | 326 |
| 674 | MISC Freelancer MIS | Sojourn | B | Quantum Drive | 5.9 | 22 | 268.2 | 262 |
| 675 | MISC Freelancer MIS | Flash | B | Quantum Drive | 5.9 | 22 | 268.2 | 290 |
| 676 | MISC Freelancer MIS | SparkFire | C | Quantum Drive | 5.9 | 22 | 268.2 | 301 |
| 677 | MISC Freelancer MIS | Torrent | C | Quantum Drive | 5.9 | 22 | 268.2 | 263 |
| 678 | MISC Freelancer MIS | Cascade | D | Quantum Drive | 5.9 | 22 | 268.2 | 237 |
| 679 | MISC Freelancer MIS | Quest | D | Quantum Drive | 5.9 | 22 | 268.2 | 214 |
| 680 | MISC Freelancer MIS | SunFire | B | Quantum Drive | 5.9 | 22 | 268.2 | 331 |
| 681 | MISC Freelancer MIS | Aither | B | Quantum Drive | 5.9 | 22 | 268.2 | 276 |
| 682 | Aegis Vanguard Harbinger | Yeager ★ | B | Quantum Drive | 5.5 | 21 | 261.9 | 224 |
| 683 | Aegis Vanguard Harbinger | Crossfield | C | Quantum Drive | 5.5 | 21 | 261.9 | 203 |
| 684 | Aegis Vanguard Harbinger | XL-1 | A | Quantum Drive | 5.5 | 21 | 261.9 | 264 |
| 685 | Aegis Vanguard Sentinel | Yeager | B | Quantum Drive | 5.5 | 21 | 261.9 | 224 |
| 686 | Aegis Vanguard Sentinel | Crossfield | C | Quantum Drive | 5.5 | 21 | 261.9 | 203 |
| 687 | Aegis Vanguard Sentinel | XL-1 | A | Quantum Drive | 5.5 | 21 | 261.9 | 264 |
| 688 | Aegis Vanguard Warden | Yeager | B | Quantum Drive | 5.5 | 21 | 261.9 | 224 |
| 689 | Aegis Vanguard Warden | Crossfield ★ | C | Quantum Drive | 5.5 | 21 | 261.9 | 203 |
| 690 | Aegis Vanguard Warden | XL-1 | A | Quantum Drive | 5.5 | 21 | 261.9 | 264 |
| 691 | Drake Cutlass Black | Nova | C | Quantum Drive | 4.6 | 18 | 255.6 | 211 |
| 692 | Drake Cutlass Black | Spicule | A | Quantum Drive | 4.6 | 18 | 255.6 | 274 |
| 693 | Drake Cutlass Black | Bolt | B | Quantum Drive | 4.6 | 18 | 255.6 | 232 |
| 694 | Drake Cutlass Blue | Nova | C | Quantum Drive | 4.6 | 18 | 255.6 | 211 |
| 695 | Drake Cutlass Blue | Spicule | A | Quantum Drive | 4.6 | 18 | 255.6 | 274 |
| 696 | Drake Cutlass Blue | Bolt | B | Quantum Drive | 4.6 | 18 | 255.6 | 232 |
| 697 | Drake Cutlass Red | Nova | C | Quantum Drive | 4.6 | 18 | 255.6 | 211 |
| 698 | Drake Cutlass Red | Spicule | A | Quantum Drive | 4.6 | 18 | 255.6 | 274 |
| 699 | Drake Cutlass Red | Bolt | B | Quantum Drive | 4.6 | 18 | 255.6 | 232 |
| 700 | Esperia Stinger | Nova | C | Quantum Drive | 4.6 | 18 | 255.6 | 211 |
| 701 | Esperia Stinger | Spicule | A | Quantum Drive | 4.6 | 18 | 255.6 | 274 |
| 702 | Esperia Stinger | Bolt | B | Quantum Drive | 4.6 | 18 | 255.6 | 232 |
| 703 | Mirai Guardian | Nova | C | Quantum Drive | 4.6 | 18 | 255.6 | 211 |
| 704 | Mirai Guardian | Spicule | A | Quantum Drive | 4.6 | 18 | 255.6 | 274 |
| 705 | Mirai Guardian | Bolt | B | Quantum Drive | 4.6 | 18 | 255.6 | 232 |
| 706 | Mirai Guardian MX | Nova | C | Quantum Drive | 4.6 | 18 | 255.6 | 211 |
| 707 | Mirai Guardian MX | Spicule | A | Quantum Drive | 4.6 | 18 | 255.6 | 274 |
| 708 | Mirai Guardian MX | Bolt | B | Quantum Drive | 4.6 | 18 | 255.6 | 232 |
| 709 | Aegis Vanguard Hoplite | Huracan | B | Quantum Drive | 5.1 | 20 | 255.0 | 304 |
| 710 | Aegis Vanguard Hoplite | Yaluk | D | Quantum Drive | 5.1 | 20 | 255.0 | 248 |
| 711 | Aegis Vanguard Hoplite | Bolon | C | Quantum Drive | 5.1 | 20 | 255.0 | 276 |
| 712 | Aegis Vanguard Harbinger | Odyssey | C | Quantum Drive | 5.5 | 22 | 250.0 | 238 |
| 713 | Aegis Vanguard Harbinger | Khaos | C | Quantum Drive | 5.5 | 22 | 250.0 | 251 |
| 714 | Aegis Vanguard Harbinger | Hemera | A | Quantum Drive | 5.5 | 22 | 250.0 | 326 |
| 715 | Aegis Vanguard Harbinger | Sojourn | B | Quantum Drive | 5.5 | 22 | 250.0 | 262 |
| 716 | Aegis Vanguard Harbinger | Flash | B | Quantum Drive | 5.5 | 22 | 250.0 | 290 |
| 717 | Aegis Vanguard Harbinger | SparkFire | C | Quantum Drive | 5.5 | 22 | 250.0 | 301 |
| 718 | Aegis Vanguard Harbinger | Torrent | C | Quantum Drive | 5.5 | 22 | 250.0 | 263 |
| 719 | Aegis Vanguard Harbinger | Cascade | D | Quantum Drive | 5.5 | 22 | 250.0 | 237 |
| 720 | Aegis Vanguard Harbinger | Quest | D | Quantum Drive | 5.5 | 22 | 250.0 | 214 |
| 721 | Aegis Vanguard Harbinger | SunFire | B | Quantum Drive | 5.5 | 22 | 250.0 | 331 |
| 722 | Aegis Vanguard Harbinger | Aither | B | Quantum Drive | 5.5 | 22 | 250.0 | 276 |
| 723 | Aegis Vanguard Sentinel | Odyssey | C | Quantum Drive | 5.5 | 22 | 250.0 | 238 |
| 724 | Aegis Vanguard Sentinel | Khaos | C | Quantum Drive | 5.5 | 22 | 250.0 | 251 |
| 725 | Aegis Vanguard Sentinel | Hemera | A | Quantum Drive | 5.5 | 22 | 250.0 | 326 |
| 726 | Aegis Vanguard Sentinel | Sojourn | B | Quantum Drive | 5.5 | 22 | 250.0 | 262 |
| 727 | Aegis Vanguard Sentinel | Flash | B | Quantum Drive | 5.5 | 22 | 250.0 | 290 |
| 728 | Aegis Vanguard Sentinel | SparkFire | C | Quantum Drive | 5.5 | 22 | 250.0 | 301 |
| 729 | Aegis Vanguard Sentinel | Torrent | C | Quantum Drive | 5.5 | 22 | 250.0 | 263 |
| 730 | Aegis Vanguard Sentinel | Cascade | D | Quantum Drive | 5.5 | 22 | 250.0 | 237 |
| 731 | Aegis Vanguard Sentinel | Quest | D | Quantum Drive | 5.5 | 22 | 250.0 | 214 |
| 732 | Aegis Vanguard Sentinel | SunFire | B | Quantum Drive | 5.5 | 22 | 250.0 | 331 |
| 733 | Aegis Vanguard Sentinel | Aither | B | Quantum Drive | 5.5 | 22 | 250.0 | 276 |
| 734 | Aegis Vanguard Warden | Odyssey | C | Quantum Drive | 5.5 | 22 | 250.0 | 238 |
| 735 | Aegis Vanguard Warden | Khaos | C | Quantum Drive | 5.5 | 22 | 250.0 | 251 |
| 736 | Aegis Vanguard Warden | Hemera | A | Quantum Drive | 5.5 | 22 | 250.0 | 326 |
| 737 | Aegis Vanguard Warden | Sojourn | B | Quantum Drive | 5.5 | 22 | 250.0 | 262 |
| 738 | Aegis Vanguard Warden | Flash | B | Quantum Drive | 5.5 | 22 | 250.0 | 290 |
| 739 | Aegis Vanguard Warden | SparkFire | C | Quantum Drive | 5.5 | 22 | 250.0 | 301 |
| 740 | Aegis Vanguard Warden | Torrent | C | Quantum Drive | 5.5 | 22 | 250.0 | 263 |
| 741 | Aegis Vanguard Warden | Cascade | D | Quantum Drive | 5.5 | 22 | 250.0 | 237 |
| 742 | Aegis Vanguard Warden | Quest | D | Quantum Drive | 5.5 | 22 | 250.0 | 214 |
| 743 | Aegis Vanguard Warden | SunFire | B | Quantum Drive | 5.5 | 22 | 250.0 | 331 |
| 744 | Aegis Vanguard Warden | Aither | B | Quantum Drive | 5.5 | 22 | 250.0 | 276 |
| 745 | Aegis Vanguard Hoplite | Yeager | B | Quantum Drive | 5.1 | 21 | 242.9 | 224 |
| 746 | Aegis Vanguard Hoplite | Crossfield ★ | C | Quantum Drive | 5.1 | 21 | 242.9 | 203 |
| 747 | Aegis Vanguard Hoplite | XL-1 | A | Quantum Drive | 5.1 | 21 | 242.9 | 264 |
| 748 | Aegis Vanguard Hoplite | Odyssey | C | Quantum Drive | 5.1 | 22 | 231.8 | 238 |
| 749 | Aegis Vanguard Hoplite | Khaos | C | Quantum Drive | 5.1 | 22 | 231.8 | 251 |
| 750 | Aegis Vanguard Hoplite | Hemera | A | Quantum Drive | 5.1 | 22 | 231.8 | 326 |
| 751 | Aegis Vanguard Hoplite | Sojourn | B | Quantum Drive | 5.1 | 22 | 231.8 | 262 |
| 752 | Aegis Vanguard Hoplite | Flash | B | Quantum Drive | 5.1 | 22 | 231.8 | 290 |
| 753 | Aegis Vanguard Hoplite | SparkFire | C | Quantum Drive | 5.1 | 22 | 231.8 | 301 |
| 754 | Aegis Vanguard Hoplite | Torrent | C | Quantum Drive | 5.1 | 22 | 231.8 | 263 |
| 755 | Aegis Vanguard Hoplite | Cascade | D | Quantum Drive | 5.1 | 22 | 231.8 | 237 |
| 756 | Aegis Vanguard Hoplite | Quest | D | Quantum Drive | 5.1 | 22 | 231.8 | 214 |
| 757 | Aegis Vanguard Hoplite | SunFire | B | Quantum Drive | 5.1 | 22 | 231.8 | 331 |
| 758 | Aegis Vanguard Hoplite | Aither | B | Quantum Drive | 5.1 | 22 | 231.8 | 276 |
| 759 | Drake Cutlass Black | Huracan | B | Quantum Drive | 4.6 | 20 | 230.0 | 304 |
| 760 | Drake Cutlass Black | Yaluk | D | Quantum Drive | 4.6 | 20 | 230.0 | 248 |
| 761 | Drake Cutlass Black | Bolon | C | Quantum Drive | 4.6 | 20 | 230.0 | 276 |
| 762 | Drake Cutlass Blue | Huracan | B | Quantum Drive | 4.6 | 20 | 230.0 | 304 |
| 763 | Drake Cutlass Blue | Yaluk | D | Quantum Drive | 4.6 | 20 | 230.0 | 248 |
| 764 | Drake Cutlass Blue | Bolon ★ | C | Quantum Drive | 4.6 | 20 | 230.0 | 276 |
| 765 | Drake Cutlass Red | Huracan | B | Quantum Drive | 4.6 | 20 | 230.0 | 304 |
| 766 | Drake Cutlass Red | Yaluk | D | Quantum Drive | 4.6 | 20 | 230.0 | 248 |
| 767 | Drake Cutlass Red | Bolon ★ | C | Quantum Drive | 4.6 | 20 | 230.0 | 276 |
| 768 | Esperia Stinger | Huracan | B | Quantum Drive | 4.6 | 20 | 230.0 | 304 |
| 769 | Esperia Stinger | Yaluk | D | Quantum Drive | 4.6 | 20 | 230.0 | 248 |
| 770 | Esperia Stinger | Bolon ★ | C | Quantum Drive | 4.6 | 20 | 230.0 | 276 |
| 771 | Mirai Guardian | Huracan | B | Quantum Drive | 4.6 | 20 | 230.0 | 304 |
| 772 | Mirai Guardian | Yaluk | D | Quantum Drive | 4.6 | 20 | 230.0 | 248 |
| 773 | Mirai Guardian | Bolon | C | Quantum Drive | 4.6 | 20 | 230.0 | 276 |
| 774 | Mirai Guardian MX | Huracan | B | Quantum Drive | 4.6 | 20 | 230.0 | 304 |
| 775 | Mirai Guardian MX | Yaluk | D | Quantum Drive | 4.6 | 20 | 230.0 | 248 |
| 776 | Mirai Guardian MX | Bolon | C | Quantum Drive | 4.6 | 20 | 230.0 | 276 |
| 777 | Grey's Shiv | Nova | C | Quantum Drive | 4.1 | 18 | 227.8 | 211 |
| 778 | Grey's Shiv | Spicule | A | Quantum Drive | 4.1 | 18 | 227.8 | 274 |
| 779 | Grey's Shiv | Bolt | B | Quantum Drive | 4.1 | 18 | 227.8 | 232 |
| 780 | Drake Cutlass Black | Yeager | B | Quantum Drive | 4.6 | 21 | 219.0 | 224 |
| 781 | Drake Cutlass Black | Crossfield | C | Quantum Drive | 4.6 | 21 | 219.0 | 203 |
| 782 | Drake Cutlass Black | XL-1 | A | Quantum Drive | 4.6 | 21 | 219.0 | 264 |
| 783 | Drake Cutlass Blue | Yeager | B | Quantum Drive | 4.6 | 21 | 219.0 | 224 |
| 784 | Drake Cutlass Blue | Crossfield | C | Quantum Drive | 4.6 | 21 | 219.0 | 203 |
| 785 | Drake Cutlass Blue | XL-1 | A | Quantum Drive | 4.6 | 21 | 219.0 | 264 |
| 786 | Drake Cutlass Red | Yeager | B | Quantum Drive | 4.6 | 21 | 219.0 | 224 |
| 787 | Drake Cutlass Red | Crossfield | C | Quantum Drive | 4.6 | 21 | 219.0 | 203 |
| 788 | Drake Cutlass Red | XL-1 | A | Quantum Drive | 4.6 | 21 | 219.0 | 264 |
| 789 | Esperia Stinger | Yeager | B | Quantum Drive | 4.6 | 21 | 219.0 | 224 |
| 790 | Esperia Stinger | Crossfield | C | Quantum Drive | 4.6 | 21 | 219.0 | 203 |
| 791 | Esperia Stinger | XL-1 | A | Quantum Drive | 4.6 | 21 | 219.0 | 264 |
| 792 | Mirai Guardian | Yeager | B | Quantum Drive | 4.6 | 21 | 219.0 | 224 |
| 793 | Mirai Guardian | Crossfield ★ | C | Quantum Drive | 4.6 | 21 | 219.0 | 203 |
| 794 | Mirai Guardian | XL-1 | A | Quantum Drive | 4.6 | 21 | 219.0 | 264 |
| 795 | Mirai Guardian MX | Yeager | B | Quantum Drive | 4.6 | 21 | 219.0 | 224 |
| 796 | Mirai Guardian MX | Crossfield ★ | C | Quantum Drive | 4.6 | 21 | 219.0 | 203 |
| 797 | Mirai Guardian MX | XL-1 | A | Quantum Drive | 4.6 | 21 | 219.0 | 264 |
| 798 | Drake Cutlass Black | Odyssey ★ | C | Quantum Drive | 4.6 | 22 | 209.1 | 238 |
| 799 | Drake Cutlass Black | Khaos | C | Quantum Drive | 4.6 | 22 | 209.1 | 251 |
| 800 | Drake Cutlass Black | Hemera | A | Quantum Drive | 4.6 | 22 | 209.1 | 326 |
| 801 | Drake Cutlass Black | Sojourn | B | Quantum Drive | 4.6 | 22 | 209.1 | 262 |
| 802 | Drake Cutlass Black | Flash | B | Quantum Drive | 4.6 | 22 | 209.1 | 290 |
| 803 | Drake Cutlass Black | SparkFire | C | Quantum Drive | 4.6 | 22 | 209.1 | 301 |
| 804 | Drake Cutlass Black | Torrent | C | Quantum Drive | 4.6 | 22 | 209.1 | 263 |
| 805 | Drake Cutlass Black | Cascade | D | Quantum Drive | 4.6 | 22 | 209.1 | 237 |
| 806 | Drake Cutlass Black | Quest | D | Quantum Drive | 4.6 | 22 | 209.1 | 214 |
| 807 | Drake Cutlass Black | SunFire | B | Quantum Drive | 4.6 | 22 | 209.1 | 331 |
| 808 | Drake Cutlass Black | Aither | B | Quantum Drive | 4.6 | 22 | 209.1 | 276 |
| 809 | Drake Cutlass Blue | Odyssey | C | Quantum Drive | 4.6 | 22 | 209.1 | 238 |
| 810 | Drake Cutlass Blue | Khaos | C | Quantum Drive | 4.6 | 22 | 209.1 | 251 |
| 811 | Drake Cutlass Blue | Hemera | A | Quantum Drive | 4.6 | 22 | 209.1 | 326 |
| 812 | Drake Cutlass Blue | Sojourn | B | Quantum Drive | 4.6 | 22 | 209.1 | 262 |
| 813 | Drake Cutlass Blue | Flash | B | Quantum Drive | 4.6 | 22 | 209.1 | 290 |
| 814 | Drake Cutlass Blue | SparkFire | C | Quantum Drive | 4.6 | 22 | 209.1 | 301 |
| 815 | Drake Cutlass Blue | Torrent | C | Quantum Drive | 4.6 | 22 | 209.1 | 263 |
| 816 | Drake Cutlass Blue | Cascade | D | Quantum Drive | 4.6 | 22 | 209.1 | 237 |
| 817 | Drake Cutlass Blue | Quest | D | Quantum Drive | 4.6 | 22 | 209.1 | 214 |
| 818 | Drake Cutlass Blue | SunFire | B | Quantum Drive | 4.6 | 22 | 209.1 | 331 |
| 819 | Drake Cutlass Blue | Aither | B | Quantum Drive | 4.6 | 22 | 209.1 | 276 |
| 820 | Drake Cutlass Red | Odyssey | C | Quantum Drive | 4.6 | 22 | 209.1 | 238 |
| 821 | Drake Cutlass Red | Khaos | C | Quantum Drive | 4.6 | 22 | 209.1 | 251 |
| 822 | Drake Cutlass Red | Hemera | A | Quantum Drive | 4.6 | 22 | 209.1 | 326 |
| 823 | Drake Cutlass Red | Sojourn | B | Quantum Drive | 4.6 | 22 | 209.1 | 262 |
| 824 | Drake Cutlass Red | Flash | B | Quantum Drive | 4.6 | 22 | 209.1 | 290 |
| 825 | Drake Cutlass Red | SparkFire | C | Quantum Drive | 4.6 | 22 | 209.1 | 301 |
| 826 | Drake Cutlass Red | Torrent | C | Quantum Drive | 4.6 | 22 | 209.1 | 263 |
| 827 | Drake Cutlass Red | Cascade | D | Quantum Drive | 4.6 | 22 | 209.1 | 237 |
| 828 | Drake Cutlass Red | Quest | D | Quantum Drive | 4.6 | 22 | 209.1 | 214 |
| 829 | Drake Cutlass Red | SunFire | B | Quantum Drive | 4.6 | 22 | 209.1 | 331 |
| 830 | Drake Cutlass Red | Aither | B | Quantum Drive | 4.6 | 22 | 209.1 | 276 |
| 831 | Esperia Stinger | Odyssey | C | Quantum Drive | 4.6 | 22 | 209.1 | 238 |
| 832 | Esperia Stinger | Khaos | C | Quantum Drive | 4.6 | 22 | 209.1 | 251 |
| 833 | Esperia Stinger | Hemera | A | Quantum Drive | 4.6 | 22 | 209.1 | 326 |
| 834 | Esperia Stinger | Sojourn | B | Quantum Drive | 4.6 | 22 | 209.1 | 262 |
| 835 | Esperia Stinger | Flash | B | Quantum Drive | 4.6 | 22 | 209.1 | 290 |
| 836 | Esperia Stinger | SparkFire | C | Quantum Drive | 4.6 | 22 | 209.1 | 301 |
| 837 | Esperia Stinger | Torrent | C | Quantum Drive | 4.6 | 22 | 209.1 | 263 |
| 838 | Esperia Stinger | Cascade | D | Quantum Drive | 4.6 | 22 | 209.1 | 237 |
| 839 | Esperia Stinger | Quest | D | Quantum Drive | 4.6 | 22 | 209.1 | 214 |
| 840 | Esperia Stinger | SunFire | B | Quantum Drive | 4.6 | 22 | 209.1 | 331 |
| 841 | Esperia Stinger | Aither | B | Quantum Drive | 4.6 | 22 | 209.1 | 276 |
| 842 | Mirai Guardian | Odyssey | C | Quantum Drive | 4.6 | 22 | 209.1 | 238 |
| 843 | Mirai Guardian | Khaos | C | Quantum Drive | 4.6 | 22 | 209.1 | 251 |
| 844 | Mirai Guardian | Hemera | A | Quantum Drive | 4.6 | 22 | 209.1 | 326 |
| 845 | Mirai Guardian | Sojourn | B | Quantum Drive | 4.6 | 22 | 209.1 | 262 |
| 846 | Mirai Guardian | Flash | B | Quantum Drive | 4.6 | 22 | 209.1 | 290 |
| 847 | Mirai Guardian | SparkFire | C | Quantum Drive | 4.6 | 22 | 209.1 | 301 |
| 848 | Mirai Guardian | Torrent | C | Quantum Drive | 4.6 | 22 | 209.1 | 263 |
| 849 | Mirai Guardian | Cascade | D | Quantum Drive | 4.6 | 22 | 209.1 | 237 |
| 850 | Mirai Guardian | Quest | D | Quantum Drive | 4.6 | 22 | 209.1 | 214 |
| 851 | Mirai Guardian | SunFire | B | Quantum Drive | 4.6 | 22 | 209.1 | 331 |
| 852 | Mirai Guardian | Aither | B | Quantum Drive | 4.6 | 22 | 209.1 | 276 |
| 853 | Mirai Guardian MX | Odyssey | C | Quantum Drive | 4.6 | 22 | 209.1 | 238 |
| 854 | Mirai Guardian MX | Khaos | C | Quantum Drive | 4.6 | 22 | 209.1 | 251 |
| 855 | Mirai Guardian MX | Hemera | A | Quantum Drive | 4.6 | 22 | 209.1 | 326 |
| 856 | Mirai Guardian MX | Sojourn | B | Quantum Drive | 4.6 | 22 | 209.1 | 262 |
| 857 | Mirai Guardian MX | Flash | B | Quantum Drive | 4.6 | 22 | 209.1 | 290 |
| 858 | Mirai Guardian MX | SparkFire | C | Quantum Drive | 4.6 | 22 | 209.1 | 301 |
| 859 | Mirai Guardian MX | Torrent | C | Quantum Drive | 4.6 | 22 | 209.1 | 263 |
| 860 | Mirai Guardian MX | Cascade | D | Quantum Drive | 4.6 | 22 | 209.1 | 237 |
| 861 | Mirai Guardian MX | Quest | D | Quantum Drive | 4.6 | 22 | 209.1 | 214 |
| 862 | Mirai Guardian MX | SunFire | B | Quantum Drive | 4.6 | 22 | 209.1 | 331 |
| 863 | Mirai Guardian MX | Aither | B | Quantum Drive | 4.6 | 22 | 209.1 | 276 |
| 864 | Grey's Shiv | Huracan | B | Quantum Drive | 4.1 | 20 | 205.0 | 304 |
| 865 | Grey's Shiv | Yaluk | D | Quantum Drive | 4.1 | 20 | 205.0 | 248 |
| 866 | Grey's Shiv | Bolon | C | Quantum Drive | 4.1 | 20 | 205.0 | 276 |
| 867 | Grey's Shiv | Yeager | B | Quantum Drive | 4.1 | 21 | 195.2 | 224 |
| 868 | Grey's Shiv | Crossfield | C | Quantum Drive | 4.1 | 21 | 195.2 | 203 |
| 869 | Grey's Shiv | XL-1 | A | Quantum Drive | 4.1 | 21 | 195.2 | 264 |
| 870 | Grey's Shiv | Odyssey ★ | C | Quantum Drive | 4.1 | 22 | 186.4 | 238 |
| 871 | Grey's Shiv | Khaos | C | Quantum Drive | 4.1 | 22 | 186.4 | 251 |
| 872 | Grey's Shiv | Hemera | A | Quantum Drive | 4.1 | 22 | 186.4 | 326 |
| 873 | Grey's Shiv | Sojourn | B | Quantum Drive | 4.1 | 22 | 186.4 | 262 |
| 874 | Grey's Shiv | Flash | B | Quantum Drive | 4.1 | 22 | 186.4 | 290 |
| 875 | Grey's Shiv | SparkFire | C | Quantum Drive | 4.1 | 22 | 186.4 | 301 |
| 876 | Grey's Shiv | Torrent | C | Quantum Drive | 4.1 | 22 | 186.4 | 263 |
| 877 | Grey's Shiv | Cascade | D | Quantum Drive | 4.1 | 22 | 186.4 | 237 |
| 878 | Grey's Shiv | Quest | D | Quantum Drive | 4.1 | 22 | 186.4 | 214 |
| 879 | Grey's Shiv | SunFire | B | Quantum Drive | 4.1 | 22 | 186.4 | 331 |
| 880 | Grey's Shiv | Aither | B | Quantum Drive | 4.1 | 22 | 186.4 | 276 |

## Quantum drive size 3 (12 ships, 180 combinations)

| # | Ship | Quantum drive | Grade | Class | Tank SCU | mSCU/Gm | Range Gm | Speed Mm/s |
|--|--|--|--|--|--|--|--|--|
| 1 | Aegis Reclaimer | Agni | B | Quantum Drive | 21.8 | 36 | 605.6 | 586 |
| 2 | Aegis Reclaimer | Vesta | D | Quantum Drive | 21.8 | 36 | 605.6 | 479 |
| 3 | Aegis Reclaimer | Kama ★ | C | Quantum Drive | 21.8 | 36 | 605.6 | 532 |
| 4 | Anvil Carrack | Agni | B | Quantum Drive | 20.9 | 36 | 580.6 | 586 |
| 5 | Anvil Carrack | Vesta | D | Quantum Drive | 20.9 | 36 | 580.6 | 479 |
| 6 | Anvil Carrack | Kama ★ | C | Quantum Drive | 20.9 | 36 | 580.6 | 532 |
| 7 | Crusader A2 Hercules Starlifter | Agni | B | Quantum Drive | 20.9 | 36 | 580.6 | 586 |
| 8 | Crusader A2 Hercules Starlifter | Vesta | D | Quantum Drive | 20.9 | 36 | 580.6 | 479 |
| 9 | Crusader A2 Hercules Starlifter | Kama | C | Quantum Drive | 20.9 | 36 | 580.6 | 532 |
| 10 | Crusader C2 Hercules Starlifter | Agni | B | Quantum Drive | 20.9 | 36 | 580.6 | 586 |
| 11 | Crusader C2 Hercules Starlifter | Vesta | D | Quantum Drive | 20.9 | 36 | 580.6 | 479 |
| 12 | Crusader C2 Hercules Starlifter | Kama ★ | C | Quantum Drive | 20.9 | 36 | 580.6 | 532 |
| 13 | Crusader M2 Hercules Starlifter | Agni | B | Quantum Drive | 20.9 | 36 | 580.6 | 586 |
| 14 | Crusader M2 Hercules Starlifter | Vesta | D | Quantum Drive | 20.9 | 36 | 580.6 | 479 |
| 15 | Crusader M2 Hercules Starlifter | Kama | C | Quantum Drive | 20.9 | 36 | 580.6 | 532 |
| 16 | Drake Ironclad | Agni | B | Quantum Drive | 20.9 | 36 | 580.6 | 586 |
| 17 | Drake Ironclad | Vesta | D | Quantum Drive | 20.9 | 36 | 580.6 | 479 |
| 18 | Drake Ironclad | Kama ★ | C | Quantum Drive | 20.9 | 36 | 580.6 | 532 |
| 19 | Drake Ironclad Assault | Agni | B | Quantum Drive | 20.9 | 36 | 580.6 | 586 |
| 20 | Drake Ironclad Assault | Vesta | D | Quantum Drive | 20.9 | 36 | 580.6 | 479 |
| 21 | Drake Ironclad Assault | Kama ★ | C | Quantum Drive | 20.9 | 36 | 580.6 | 532 |
| 22 | Aegis Reclaimer | Pontes | C | Quantum Drive | 21.8 | 38 | 573.7 | 392 |
| 23 | Aegis Reclaimer | TS-2 | A | Quantum Drive | 21.8 | 38 | 573.7 | 510 |
| 24 | Aegis Reclaimer | Balandin | B | Quantum Drive | 21.8 | 38 | 573.7 | 431 |
| 25 | Aegis Reclaimer | Drifter | D | Quantum Drive | 21.8 | 39 | 559.0 | 414 |
| 26 | Aegis Reclaimer | Ranger | B | Quantum Drive | 21.8 | 39 | 559.0 | 506 |
| 27 | Aegis Reclaimer | Erebos | A | Quantum Drive | 21.8 | 39 | 559.0 | 629 |
| 28 | Aegis Reclaimer | Fissure | C | Quantum Drive | 21.8 | 39 | 559.0 | 508 |
| 29 | Aegis Reclaimer | Tyche | B | Quantum Drive | 21.8 | 39 | 559.0 | 532 |
| 30 | Aegis Reclaimer | Echo | D | Quantum Drive | 21.8 | 39 | 559.0 | 457 |
| 31 | Aegis Reclaimer | Metis | C | Quantum Drive | 21.8 | 39 | 559.0 | 484 |
| 32 | Aegis Reclaimer | Wanderer | C | Quantum Drive | 21.8 | 39 | 559.0 | 460 |
| 33 | Aegis Reclaimer | Impulse | B | Quantum Drive | 21.8 | 39 | 559.0 | 559 |
| 34 | Anvil Carrack | Pontes | C | Quantum Drive | 20.9 | 38 | 550.0 | 392 |
| 35 | Anvil Carrack | TS-2 | A | Quantum Drive | 20.9 | 38 | 550.0 | 510 |
| 36 | Anvil Carrack | Balandin | B | Quantum Drive | 20.9 | 38 | 550.0 | 431 |
| 37 | Crusader A2 Hercules Starlifter | Pontes ★ | C | Quantum Drive | 20.9 | 38 | 550.0 | 392 |
| 38 | Crusader A2 Hercules Starlifter | TS-2 | A | Quantum Drive | 20.9 | 38 | 550.0 | 510 |
| 39 | Crusader A2 Hercules Starlifter | Balandin | B | Quantum Drive | 20.9 | 38 | 550.0 | 431 |
| 40 | Crusader C2 Hercules Starlifter | Pontes | C | Quantum Drive | 20.9 | 38 | 550.0 | 392 |
| 41 | Crusader C2 Hercules Starlifter | TS-2 | A | Quantum Drive | 20.9 | 38 | 550.0 | 510 |
| 42 | Crusader C2 Hercules Starlifter | Balandin | B | Quantum Drive | 20.9 | 38 | 550.0 | 431 |
| 43 | Crusader M2 Hercules Starlifter | Pontes ★ | C | Quantum Drive | 20.9 | 38 | 550.0 | 392 |
| 44 | Crusader M2 Hercules Starlifter | TS-2 | A | Quantum Drive | 20.9 | 38 | 550.0 | 510 |
| 45 | Crusader M2 Hercules Starlifter | Balandin | B | Quantum Drive | 20.9 | 38 | 550.0 | 431 |
| 46 | Drake Ironclad | Pontes | C | Quantum Drive | 20.9 | 38 | 550.0 | 392 |
| 47 | Drake Ironclad | TS-2 | A | Quantum Drive | 20.9 | 38 | 550.0 | 510 |
| 48 | Drake Ironclad | Balandin | B | Quantum Drive | 20.9 | 38 | 550.0 | 431 |
| 49 | Drake Ironclad Assault | Pontes | C | Quantum Drive | 20.9 | 38 | 550.0 | 392 |
| 50 | Drake Ironclad Assault | TS-2 | A | Quantum Drive | 20.9 | 38 | 550.0 | 510 |
| 51 | Drake Ironclad Assault | Balandin | B | Quantum Drive | 20.9 | 38 | 550.0 | 431 |
| 52 | RSI Perseus | Agni | B | Quantum Drive | 19.8 | 36 | 550.0 | 586 |
| 53 | RSI Perseus | Vesta | D | Quantum Drive | 19.8 | 36 | 550.0 | 479 |
| 54 | RSI Perseus | Kama | C | Quantum Drive | 19.8 | 36 | 550.0 | 532 |
| 55 | Anvil Carrack | Drifter | D | Quantum Drive | 20.9 | 39 | 535.9 | 414 |
| 56 | Anvil Carrack | Ranger | B | Quantum Drive | 20.9 | 39 | 535.9 | 506 |
| 57 | Anvil Carrack | Erebos | A | Quantum Drive | 20.9 | 39 | 535.9 | 629 |
| 58 | Anvil Carrack | Fissure | C | Quantum Drive | 20.9 | 39 | 535.9 | 508 |
| 59 | Anvil Carrack | Tyche | B | Quantum Drive | 20.9 | 39 | 535.9 | 532 |
| 60 | Anvil Carrack | Echo | D | Quantum Drive | 20.9 | 39 | 535.9 | 457 |
| 61 | Anvil Carrack | Metis | C | Quantum Drive | 20.9 | 39 | 535.9 | 484 |
| 62 | Anvil Carrack | Wanderer | C | Quantum Drive | 20.9 | 39 | 535.9 | 460 |
| 63 | Anvil Carrack | Impulse | B | Quantum Drive | 20.9 | 39 | 535.9 | 559 |
| 64 | Crusader A2 Hercules Starlifter | Drifter | D | Quantum Drive | 20.9 | 39 | 535.9 | 414 |
| 65 | Crusader A2 Hercules Starlifter | Ranger | B | Quantum Drive | 20.9 | 39 | 535.9 | 506 |
| 66 | Crusader A2 Hercules Starlifter | Erebos | A | Quantum Drive | 20.9 | 39 | 535.9 | 629 |
| 67 | Crusader A2 Hercules Starlifter | Fissure | C | Quantum Drive | 20.9 | 39 | 535.9 | 508 |
| 68 | Crusader A2 Hercules Starlifter | Tyche | B | Quantum Drive | 20.9 | 39 | 535.9 | 532 |
| 69 | Crusader A2 Hercules Starlifter | Echo | D | Quantum Drive | 20.9 | 39 | 535.9 | 457 |
| 70 | Crusader A2 Hercules Starlifter | Metis | C | Quantum Drive | 20.9 | 39 | 535.9 | 484 |
| 71 | Crusader A2 Hercules Starlifter | Wanderer | C | Quantum Drive | 20.9 | 39 | 535.9 | 460 |
| 72 | Crusader A2 Hercules Starlifter | Impulse | B | Quantum Drive | 20.9 | 39 | 535.9 | 559 |
| 73 | Crusader C2 Hercules Starlifter | Drifter | D | Quantum Drive | 20.9 | 39 | 535.9 | 414 |
| 74 | Crusader C2 Hercules Starlifter | Ranger | B | Quantum Drive | 20.9 | 39 | 535.9 | 506 |
| 75 | Crusader C2 Hercules Starlifter | Erebos | A | Quantum Drive | 20.9 | 39 | 535.9 | 629 |
| 76 | Crusader C2 Hercules Starlifter | Fissure | C | Quantum Drive | 20.9 | 39 | 535.9 | 508 |
| 77 | Crusader C2 Hercules Starlifter | Tyche | B | Quantum Drive | 20.9 | 39 | 535.9 | 532 |
| 78 | Crusader C2 Hercules Starlifter | Echo | D | Quantum Drive | 20.9 | 39 | 535.9 | 457 |
| 79 | Crusader C2 Hercules Starlifter | Metis | C | Quantum Drive | 20.9 | 39 | 535.9 | 484 |
| 80 | Crusader C2 Hercules Starlifter | Wanderer | C | Quantum Drive | 20.9 | 39 | 535.9 | 460 |
| 81 | Crusader C2 Hercules Starlifter | Impulse | B | Quantum Drive | 20.9 | 39 | 535.9 | 559 |
| 82 | Crusader M2 Hercules Starlifter | Drifter | D | Quantum Drive | 20.9 | 39 | 535.9 | 414 |
| 83 | Crusader M2 Hercules Starlifter | Ranger | B | Quantum Drive | 20.9 | 39 | 535.9 | 506 |
| 84 | Crusader M2 Hercules Starlifter | Erebos | A | Quantum Drive | 20.9 | 39 | 535.9 | 629 |
| 85 | Crusader M2 Hercules Starlifter | Fissure | C | Quantum Drive | 20.9 | 39 | 535.9 | 508 |
| 86 | Crusader M2 Hercules Starlifter | Tyche | B | Quantum Drive | 20.9 | 39 | 535.9 | 532 |
| 87 | Crusader M2 Hercules Starlifter | Echo | D | Quantum Drive | 20.9 | 39 | 535.9 | 457 |
| 88 | Crusader M2 Hercules Starlifter | Metis | C | Quantum Drive | 20.9 | 39 | 535.9 | 484 |
| 89 | Crusader M2 Hercules Starlifter | Wanderer | C | Quantum Drive | 20.9 | 39 | 535.9 | 460 |
| 90 | Crusader M2 Hercules Starlifter | Impulse | B | Quantum Drive | 20.9 | 39 | 535.9 | 559 |
| 91 | Drake Ironclad | Drifter | D | Quantum Drive | 20.9 | 39 | 535.9 | 414 |
| 92 | Drake Ironclad | Ranger | B | Quantum Drive | 20.9 | 39 | 535.9 | 506 |
| 93 | Drake Ironclad | Erebos | A | Quantum Drive | 20.9 | 39 | 535.9 | 629 |
| 94 | Drake Ironclad | Fissure | C | Quantum Drive | 20.9 | 39 | 535.9 | 508 |
| 95 | Drake Ironclad | Tyche | B | Quantum Drive | 20.9 | 39 | 535.9 | 532 |
| 96 | Drake Ironclad | Echo | D | Quantum Drive | 20.9 | 39 | 535.9 | 457 |
| 97 | Drake Ironclad | Metis | C | Quantum Drive | 20.9 | 39 | 535.9 | 484 |
| 98 | Drake Ironclad | Wanderer | C | Quantum Drive | 20.9 | 39 | 535.9 | 460 |
| 99 | Drake Ironclad | Impulse | B | Quantum Drive | 20.9 | 39 | 535.9 | 559 |
| 100 | Drake Ironclad Assault | Drifter | D | Quantum Drive | 20.9 | 39 | 535.9 | 414 |
| 101 | Drake Ironclad Assault | Ranger | B | Quantum Drive | 20.9 | 39 | 535.9 | 506 |
| 102 | Drake Ironclad Assault | Erebos | A | Quantum Drive | 20.9 | 39 | 535.9 | 629 |
| 103 | Drake Ironclad Assault | Fissure | C | Quantum Drive | 20.9 | 39 | 535.9 | 508 |
| 104 | Drake Ironclad Assault | Tyche | B | Quantum Drive | 20.9 | 39 | 535.9 | 532 |
| 105 | Drake Ironclad Assault | Echo | D | Quantum Drive | 20.9 | 39 | 535.9 | 457 |
| 106 | Drake Ironclad Assault | Metis | C | Quantum Drive | 20.9 | 39 | 535.9 | 484 |
| 107 | Drake Ironclad Assault | Wanderer | C | Quantum Drive | 20.9 | 39 | 535.9 | 460 |
| 108 | Drake Ironclad Assault | Impulse | B | Quantum Drive | 20.9 | 39 | 535.9 | 559 |
| 109 | Aegis Tiburon | Agni | B | Quantum Drive | 19.0 | 36 | 527.8 | 586 |
| 110 | Aegis Tiburon | Vesta | D | Quantum Drive | 19.0 | 36 | 527.8 | 479 |
| 111 | Aegis Tiburon | Kama | C | Quantum Drive | 19.0 | 36 | 527.8 | 532 |
| 112 | MISC Starfarer | Agni | B | Quantum Drive | 19.0 | 36 | 527.8 | 586 |
| 113 | MISC Starfarer | Vesta | D | Quantum Drive | 19.0 | 36 | 527.8 | 479 |
| 114 | MISC Starfarer | Kama ★ | C | Quantum Drive | 19.0 | 36 | 527.8 | 532 |
| 115 | MISC Starfarer Gemini | Agni | B | Quantum Drive | 19.0 | 36 | 527.8 | 586 |
| 116 | MISC Starfarer Gemini | Vesta | D | Quantum Drive | 19.0 | 36 | 527.8 | 479 |
| 117 | MISC Starfarer Gemini | Kama | C | Quantum Drive | 19.0 | 36 | 527.8 | 532 |
| 118 | Drake Caterpillar | Agni | B | Quantum Drive | 18.8 | 36 | 522.2 | 586 |
| 119 | Drake Caterpillar | Vesta | D | Quantum Drive | 18.8 | 36 | 522.2 | 479 |
| 120 | Drake Caterpillar | Kama | C | Quantum Drive | 18.8 | 36 | 522.2 | 532 |
| 121 | RSI Perseus | Pontes ★ | C | Quantum Drive | 19.8 | 38 | 521.1 | 392 |
| 122 | RSI Perseus | TS-2 | A | Quantum Drive | 19.8 | 38 | 521.1 | 510 |
| 123 | RSI Perseus | Balandin | B | Quantum Drive | 19.8 | 38 | 521.1 | 431 |
| 124 | RSI Perseus | Drifter | D | Quantum Drive | 19.8 | 39 | 507.7 | 414 |
| 125 | RSI Perseus | Ranger | B | Quantum Drive | 19.8 | 39 | 507.7 | 506 |
| 126 | RSI Perseus | Erebos | A | Quantum Drive | 19.8 | 39 | 507.7 | 629 |
| 127 | RSI Perseus | Fissure | C | Quantum Drive | 19.8 | 39 | 507.7 | 508 |
| 128 | RSI Perseus | Tyche | B | Quantum Drive | 19.8 | 39 | 507.7 | 532 |
| 129 | RSI Perseus | Echo | D | Quantum Drive | 19.8 | 39 | 507.7 | 457 |
| 130 | RSI Perseus | Metis | C | Quantum Drive | 19.8 | 39 | 507.7 | 484 |
| 131 | RSI Perseus | Wanderer | C | Quantum Drive | 19.8 | 39 | 507.7 | 460 |
| 132 | RSI Perseus | Impulse | B | Quantum Drive | 19.8 | 39 | 507.7 | 559 |
| 133 | Aegis Tiburon | Pontes ★ | C | Quantum Drive | 19.0 | 38 | 500.0 | 392 |
| 134 | Aegis Tiburon | TS-2 | A | Quantum Drive | 19.0 | 38 | 500.0 | 510 |
| 135 | Aegis Tiburon | Balandin | B | Quantum Drive | 19.0 | 38 | 500.0 | 431 |
| 136 | MISC Starfarer | Pontes | C | Quantum Drive | 19.0 | 38 | 500.0 | 392 |
| 137 | MISC Starfarer | TS-2 | A | Quantum Drive | 19.0 | 38 | 500.0 | 510 |
| 138 | MISC Starfarer | Balandin | B | Quantum Drive | 19.0 | 38 | 500.0 | 431 |
| 139 | MISC Starfarer Gemini | Pontes ★ | C | Quantum Drive | 19.0 | 38 | 500.0 | 392 |
| 140 | MISC Starfarer Gemini | TS-2 | A | Quantum Drive | 19.0 | 38 | 500.0 | 510 |
| 141 | MISC Starfarer Gemini | Balandin | B | Quantum Drive | 19.0 | 38 | 500.0 | 431 |
| 142 | Drake Caterpillar | Pontes ★ | C | Quantum Drive | 18.8 | 38 | 494.7 | 392 |
| 143 | Drake Caterpillar | TS-2 | A | Quantum Drive | 18.8 | 38 | 494.7 | 510 |
| 144 | Drake Caterpillar | Balandin | B | Quantum Drive | 18.8 | 38 | 494.7 | 431 |
| 145 | Aegis Tiburon | Drifter | D | Quantum Drive | 19.0 | 39 | 487.2 | 414 |
| 146 | Aegis Tiburon | Ranger | B | Quantum Drive | 19.0 | 39 | 487.2 | 506 |
| 147 | Aegis Tiburon | Erebos | A | Quantum Drive | 19.0 | 39 | 487.2 | 629 |
| 148 | Aegis Tiburon | Fissure | C | Quantum Drive | 19.0 | 39 | 487.2 | 508 |
| 149 | Aegis Tiburon | Tyche | B | Quantum Drive | 19.0 | 39 | 487.2 | 532 |
| 150 | Aegis Tiburon | Echo | D | Quantum Drive | 19.0 | 39 | 487.2 | 457 |
| 151 | Aegis Tiburon | Metis | C | Quantum Drive | 19.0 | 39 | 487.2 | 484 |
| 152 | Aegis Tiburon | Wanderer | C | Quantum Drive | 19.0 | 39 | 487.2 | 460 |
| 153 | Aegis Tiburon | Impulse | B | Quantum Drive | 19.0 | 39 | 487.2 | 559 |
| 154 | MISC Starfarer | Drifter | D | Quantum Drive | 19.0 | 39 | 487.2 | 414 |
| 155 | MISC Starfarer | Ranger | B | Quantum Drive | 19.0 | 39 | 487.2 | 506 |
| 156 | MISC Starfarer | Erebos | A | Quantum Drive | 19.0 | 39 | 487.2 | 629 |
| 157 | MISC Starfarer | Fissure | C | Quantum Drive | 19.0 | 39 | 487.2 | 508 |
| 158 | MISC Starfarer | Tyche | B | Quantum Drive | 19.0 | 39 | 487.2 | 532 |
| 159 | MISC Starfarer | Echo | D | Quantum Drive | 19.0 | 39 | 487.2 | 457 |
| 160 | MISC Starfarer | Metis | C | Quantum Drive | 19.0 | 39 | 487.2 | 484 |
| 161 | MISC Starfarer | Wanderer | C | Quantum Drive | 19.0 | 39 | 487.2 | 460 |
| 162 | MISC Starfarer | Impulse | B | Quantum Drive | 19.0 | 39 | 487.2 | 559 |
| 163 | MISC Starfarer Gemini | Drifter | D | Quantum Drive | 19.0 | 39 | 487.2 | 414 |
| 164 | MISC Starfarer Gemini | Ranger | B | Quantum Drive | 19.0 | 39 | 487.2 | 506 |
| 165 | MISC Starfarer Gemini | Erebos | A | Quantum Drive | 19.0 | 39 | 487.2 | 629 |
| 166 | MISC Starfarer Gemini | Fissure | C | Quantum Drive | 19.0 | 39 | 487.2 | 508 |
| 167 | MISC Starfarer Gemini | Tyche | B | Quantum Drive | 19.0 | 39 | 487.2 | 532 |
| 168 | MISC Starfarer Gemini | Echo | D | Quantum Drive | 19.0 | 39 | 487.2 | 457 |
| 169 | MISC Starfarer Gemini | Metis | C | Quantum Drive | 19.0 | 39 | 487.2 | 484 |
| 170 | MISC Starfarer Gemini | Wanderer | C | Quantum Drive | 19.0 | 39 | 487.2 | 460 |
| 171 | MISC Starfarer Gemini | Impulse | B | Quantum Drive | 19.0 | 39 | 487.2 | 559 |
| 172 | Drake Caterpillar | Drifter | D | Quantum Drive | 18.8 | 39 | 482.1 | 414 |
| 173 | Drake Caterpillar | Ranger | B | Quantum Drive | 18.8 | 39 | 482.1 | 506 |
| 174 | Drake Caterpillar | Erebos | A | Quantum Drive | 18.8 | 39 | 482.1 | 629 |
| 175 | Drake Caterpillar | Fissure | C | Quantum Drive | 18.8 | 39 | 482.1 | 508 |
| 176 | Drake Caterpillar | Tyche | B | Quantum Drive | 18.8 | 39 | 482.1 | 532 |
| 177 | Drake Caterpillar | Echo | D | Quantum Drive | 18.8 | 39 | 482.1 | 457 |
| 178 | Drake Caterpillar | Metis | C | Quantum Drive | 18.8 | 39 | 482.1 | 484 |
| 179 | Drake Caterpillar | Wanderer | C | Quantum Drive | 18.8 | 39 | 482.1 | 460 |
| 180 | Drake Caterpillar | Impulse | B | Quantum Drive | 18.8 | 39 | 482.1 | 559 |

## Quantum drive size 4 (1 ships, 2 combinations)

| # | Ship | Quantum drive | Grade | Class | Tank SCU | mSCU/Gm | Range Gm | Speed Mm/s |
|--|--|--|--|--|--|--|--|--|
| 1 | Origin 890 Jump | Frontline | A | Quantum Drive | 33.1 | 53 | 624.5 | 974 |
| 2 | Origin 890 Jump | Allegro ★ | A | Quantum Drive | 33.1 | 55 | 601.8 | 1263 |
