# Star Citizen 4.10.3-LIVE – Quantum range per ship × quantum drive

Formula: **range (Gm) = QT tank (SCU) × 1,000 / QuantumFuel consumption (mSCU/Gm)**, using the `ItemResourceDeltaConsumption` QuantumFuel value in the Travelling state. Only drives of matching size are combined. Only purchasable ships (UEX purchase price). Size and tank come from the stock loadout. ★ = stock drive.

Sources: local ship and drive records from the Star Citizen Wiki API or `database.json`; the API resource network and database imports provide the QuantumFuel consumption rate. Placeholder drives and the Mauler drive are excluded.

When neither source provides the raw QuantumFuel value, `quantum_fuel_requirement` is converted to mSCU/Gm as a compatibility fallback.


## Quantum drive size 1 (61 ships, 1220 combinations)

| # | Ship | Quantum drive | Grade | Class | Tank SCU | mSCU/Gm | Range Gm | Speed Mm/s |
|--|--|--|--|--|--|--|--|--|
| 1 | Anvil Terrapin | Spectre | A | Quantum Drive | 1.6 | 4 | 400.0 | 218 |
| 2 | Anvil Terrapin | Zephyr | B | Quantum Drive | 1.6 | 4 | 400.0 | 184 |
| 3 | Anvil Terrapin | Drift | C | Quantum Drive | 1.6 | 4 | 400.0 | 167 |
| 4 | Anvil Terrapin Medic | Spectre | A | Quantum Drive | 1.4 | 4 | 350.0 | 218 |
| 5 | Anvil Terrapin Medic | Zephyr | B | Quantum Drive | 1.4 | 4 | 350.0 | 184 |
| 6 | Anvil Terrapin Medic | Drift | C | Quantum Drive | 1.4 | 4 | 350.0 | 167 |
| 7 | Anvil Terrapin | Goliath | C | Quantum Drive | 1.6 | 5 | 320.0 | 219 |
| 8 | Anvil Terrapin | Siren | B | Quantum Drive | 1.6 | 5 | 320.0 | 178 |
| 9 | Anvil Terrapin | Voyage | B | Quantum Drive | 1.6 | 5 | 320.0 | 208 |
| 10 | Anvil Terrapin | Eos ★ | C | Quantum Drive | 1.6 | 5 | 320.0 | 199 |
| 11 | Anvil Terrapin | Flood | D | Quantum Drive | 1.6 | 5 | 320.0 | 188 |
| 12 | Anvil Terrapin | LightFire | C | Quantum Drive | 1.6 | 5 | 320.0 | 239 |
| 13 | Anvil Terrapin | Hyperion | B | Quantum Drive | 1.6 | 5 | 320.0 | 219 |
| 14 | Anvil Terrapin | Atlas | A | Quantum Drive | 1.6 | 5 | 320.0 | 259 |
| 15 | Anvil Terrapin | FoxFire | B | Quantum Drive | 1.6 | 5 | 320.0 | 263 |
| 16 | Anvil Terrapin | Burst | B | Quantum Drive | 1.6 | 5 | 320.0 | 230 |
| 17 | Anvil Terrapin | Beacon | C | Quantum Drive | 1.6 | 5 | 320.0 | 161 |
| 18 | Anvil Terrapin | Colossus | B | Quantum Drive | 1.6 | 5 | 320.0 | 241 |
| 19 | Anvil Terrapin | VK-00 | A | Quantum Drive | 1.6 | 5 | 320.0 | 210 |
| 20 | Anvil Terrapin | Vulcan | D | Quantum Drive | 1.6 | 5 | 320.0 | 197 |
| 21 | Anvil Terrapin | Wayfare | D | Quantum Drive | 1.6 | 5 | 320.0 | 170 |
| 22 | Anvil Terrapin | Expedition | C | Quantum Drive | 1.6 | 5 | 320.0 | 189 |
| 23 | Anvil Terrapin | Rush | C | Quantum Drive | 1.6 | 5 | 320.0 | 209 |
| 24 | Anvil Terrapin Medic | Goliath | C | Quantum Drive | 1.4 | 5 | 280.0 | 219 |
| 25 | Anvil Terrapin Medic | Siren | B | Quantum Drive | 1.4 | 5 | 280.0 | 178 |
| 26 | Anvil Terrapin Medic | Voyage | B | Quantum Drive | 1.4 | 5 | 280.0 | 208 |
| 27 | Anvil Terrapin Medic | Eos ★ | C | Quantum Drive | 1.4 | 5 | 280.0 | 199 |
| 28 | Anvil Terrapin Medic | Flood | D | Quantum Drive | 1.4 | 5 | 280.0 | 188 |
| 29 | Anvil Terrapin Medic | LightFire | C | Quantum Drive | 1.4 | 5 | 280.0 | 239 |
| 30 | Anvil Terrapin Medic | Hyperion | B | Quantum Drive | 1.4 | 5 | 280.0 | 219 |
| 31 | Anvil Terrapin Medic | Atlas | A | Quantum Drive | 1.4 | 5 | 280.0 | 259 |
| 32 | Anvil Terrapin Medic | FoxFire | B | Quantum Drive | 1.4 | 5 | 280.0 | 263 |
| 33 | Anvil Terrapin Medic | Burst | B | Quantum Drive | 1.4 | 5 | 280.0 | 230 |
| 34 | Anvil Terrapin Medic | Beacon | C | Quantum Drive | 1.4 | 5 | 280.0 | 161 |
| 35 | Anvil Terrapin Medic | Colossus | B | Quantum Drive | 1.4 | 5 | 280.0 | 241 |
| 36 | Anvil Terrapin Medic | VK-00 | A | Quantum Drive | 1.4 | 5 | 280.0 | 210 |
| 37 | Anvil Terrapin Medic | Vulcan | D | Quantum Drive | 1.4 | 5 | 280.0 | 197 |
| 38 | Anvil Terrapin Medic | Wayfare | D | Quantum Drive | 1.4 | 5 | 280.0 | 170 |
| 39 | Anvil Terrapin Medic | Expedition | C | Quantum Drive | 1.4 | 5 | 280.0 | 189 |
| 40 | Anvil Terrapin Medic | Rush | C | Quantum Drive | 1.4 | 5 | 280.0 | 209 |
| 41 | Anvil Gladiator | Spectre | A | Quantum Drive | 1.1 | 4 | 275.0 | 218 |
| 42 | Anvil Gladiator | Zephyr | B | Quantum Drive | 1.1 | 4 | 275.0 | 184 |
| 43 | Anvil Gladiator | Drift | C | Quantum Drive | 1.1 | 4 | 275.0 | 167 |
| 44 | Banu Defender | Spectre | A | Quantum Drive | 1.1 | 4 | 275.0 | 218 |
| 45 | Banu Defender | Zephyr | B | Quantum Drive | 1.1 | 4 | 275.0 | 184 |
| 46 | Banu Defender | Drift | C | Quantum Drive | 1.1 | 4 | 275.0 | 167 |
| 47 | C.O. Nomad | Spectre | A | Quantum Drive | 1.0 | 4 | 250.0 | 218 |
| 48 | C.O. Nomad | Zephyr | B | Quantum Drive | 1.0 | 4 | 250.0 | 184 |
| 49 | C.O. Nomad | Drift | C | Quantum Drive | 1.0 | 4 | 250.0 | 167 |
| 50 | Drake Herald | Spectre | A | Quantum Drive | 1.0 | 4 | 250.0 | 218 |
| 51 | Drake Herald | Zephyr | B | Quantum Drive | 1.0 | 4 | 250.0 | 184 |
| 52 | Drake Herald | Drift | C | Quantum Drive | 1.0 | 4 | 250.0 | 167 |
| 53 | MISC Starlite | Spectre | A | Quantum Drive | 1.0 | 4 | 250.0 | 218 |
| 54 | MISC Starlite | Zephyr | B | Quantum Drive | 1.0 | 4 | 250.0 | 184 |
| 55 | MISC Starlite | Drift | C | Quantum Drive | 1.0 | 4 | 250.0 | 167 |
| 56 | Aegis Eclipse | Spectre | A | Quantum Drive | 0.9 | 4 | 225.0 | 218 |
| 57 | Aegis Eclipse | Zephyr | B | Quantum Drive | 0.9 | 4 | 225.0 | 184 |
| 58 | Aegis Eclipse | Drift ★ | C | Quantum Drive | 0.9 | 4 | 225.0 | 167 |
| 59 | Aegis Sabre | Spectre | A | Quantum Drive | 0.9 | 4 | 225.0 | 218 |
| 60 | Aegis Sabre | Zephyr | B | Quantum Drive | 0.9 | 4 | 225.0 | 184 |
| 61 | Aegis Sabre | Drift ★ | C | Quantum Drive | 0.9 | 4 | 225.0 | 167 |
| 62 | Aegis Sabre Comet | Spectre | A | Quantum Drive | 0.9 | 4 | 225.0 | 218 |
| 63 | Aegis Sabre Comet | Zephyr | B | Quantum Drive | 0.9 | 4 | 225.0 | 184 |
| 64 | Aegis Sabre Comet | Drift ★ | C | Quantum Drive | 0.9 | 4 | 225.0 | 167 |
| 65 | Aegis Sabre Firebird | Spectre | A | Quantum Drive | 0.9 | 4 | 225.0 | 218 |
| 66 | Aegis Sabre Firebird | Zephyr | B | Quantum Drive | 0.9 | 4 | 225.0 | 184 |
| 67 | Aegis Sabre Firebird | Drift ★ | C | Quantum Drive | 0.9 | 4 | 225.0 | 167 |
| 68 | Aegis Sabre Peregrine | Spectre | A | Quantum Drive | 0.9 | 4 | 225.0 | 218 |
| 69 | Aegis Sabre Peregrine | Zephyr | B | Quantum Drive | 0.9 | 4 | 225.0 | 184 |
| 70 | Aegis Sabre Peregrine | Drift ★ | C | Quantum Drive | 0.9 | 4 | 225.0 | 167 |
| 71 | Anvil C8 Pisces | Spectre | A | Quantum Drive | 0.9 | 4 | 225.0 | 218 |
| 72 | Anvil C8 Pisces | Zephyr | B | Quantum Drive | 0.9 | 4 | 225.0 | 184 |
| 73 | Anvil C8 Pisces | Drift | C | Quantum Drive | 0.9 | 4 | 225.0 | 167 |
| 74 | Anvil C8R Pisces Rescue | Spectre | A | Quantum Drive | 0.9 | 4 | 225.0 | 218 |
| 75 | Anvil C8R Pisces Rescue | Zephyr | B | Quantum Drive | 0.9 | 4 | 225.0 | 184 |
| 76 | Anvil C8R Pisces Rescue | Drift | C | Quantum Drive | 0.9 | 4 | 225.0 | 167 |
| 77 | Anvil C8X Pisces Expedition | Spectre | A | Quantum Drive | 0.9 | 4 | 225.0 | 218 |
| 78 | Anvil C8X Pisces Expedition | Zephyr | B | Quantum Drive | 0.9 | 4 | 225.0 | 184 |
| 79 | Anvil C8X Pisces Expedition | Drift | C | Quantum Drive | 0.9 | 4 | 225.0 | 167 |
| 80 | Anvil F7C Hornet Mk II | Spectre | A | Quantum Drive | 0.9 | 4 | 225.0 | 218 |
| 81 | Anvil F7C Hornet Mk II | Zephyr | B | Quantum Drive | 0.9 | 4 | 225.0 | 184 |
| 82 | Anvil F7C Hornet Mk II | Drift | C | Quantum Drive | 0.9 | 4 | 225.0 | 167 |
| 83 | Anvil F7C-R Hornet Tracker Mk II | Spectre | A | Quantum Drive | 0.9 | 4 | 225.0 | 218 |
| 84 | Anvil F7C-R Hornet Tracker Mk II | Zephyr | B | Quantum Drive | 0.9 | 4 | 225.0 | 184 |
| 85 | Anvil F7C-R Hornet Tracker Mk II | Drift | C | Quantum Drive | 0.9 | 4 | 225.0 | 167 |
| 86 | Anvil F7C-S Hornet Ghost Mk II | Spectre | A | Quantum Drive | 0.9 | 4 | 225.0 | 218 |
| 87 | Anvil F7C-S Hornet Ghost Mk II | Zephyr | B | Quantum Drive | 0.9 | 4 | 225.0 | 184 |
| 88 | Anvil F7C-S Hornet Ghost Mk II | Drift ★ | C | Quantum Drive | 0.9 | 4 | 225.0 | 167 |
| 89 | Anvil Hurricane | Spectre | A | Quantum Drive | 0.9 | 4 | 225.0 | 218 |
| 90 | Anvil Hurricane | Zephyr | B | Quantum Drive | 0.9 | 4 | 225.0 | 184 |
| 91 | Anvil Hurricane | Drift | C | Quantum Drive | 0.9 | 4 | 225.0 | 167 |
| 92 | Aopoa San'tok.yāi | Spectre | A | Quantum Drive | 0.9 | 4 | 225.0 | 218 |
| 93 | Aopoa San'tok.yāi | Zephyr | B | Quantum Drive | 0.9 | 4 | 225.0 | 184 |
| 94 | Aopoa San'tok.yāi | Drift | C | Quantum Drive | 0.9 | 4 | 225.0 | 167 |
| 95 | Drake Vulture | Spectre | A | Quantum Drive | 0.9 | 4 | 225.0 | 218 |
| 96 | Drake Vulture | Zephyr | B | Quantum Drive | 0.9 | 4 | 225.0 | 184 |
| 97 | Drake Vulture | Drift | C | Quantum Drive | 0.9 | 4 | 225.0 | 167 |
| 98 | MISC Fortune | Spectre | A | Quantum Drive | 0.9 | 4 | 225.0 | 218 |
| 99 | MISC Fortune | Zephyr | B | Quantum Drive | 0.9 | 4 | 225.0 | 184 |
| 100 | MISC Fortune | Drift | C | Quantum Drive | 0.9 | 4 | 225.0 | 167 |
| 101 | MISC Prospector | Spectre | A | Quantum Drive | 0.9 | 4 | 225.0 | 218 |
| 102 | MISC Prospector | Zephyr | B | Quantum Drive | 0.9 | 4 | 225.0 | 184 |
| 103 | MISC Prospector | Drift | C | Quantum Drive | 0.9 | 4 | 225.0 | 167 |
| 104 | Origin 100i | Spectre | A | Quantum Drive | 0.9 | 4 | 225.0 | 218 |
| 105 | Origin 100i | Zephyr | B | Quantum Drive | 0.9 | 4 | 225.0 | 184 |
| 106 | Origin 100i | Drift | C | Quantum Drive | 0.9 | 4 | 225.0 | 167 |
| 107 | Origin 125a | Spectre | A | Quantum Drive | 0.9 | 4 | 225.0 | 218 |
| 108 | Origin 125a | Zephyr | B | Quantum Drive | 0.9 | 4 | 225.0 | 184 |
| 109 | Origin 125a | Drift | C | Quantum Drive | 0.9 | 4 | 225.0 | 167 |
| 110 | Origin 135c | Spectre | A | Quantum Drive | 0.9 | 4 | 225.0 | 218 |
| 111 | Origin 135c | Zephyr | B | Quantum Drive | 0.9 | 4 | 225.0 | 184 |
| 112 | Origin 135c | Drift | C | Quantum Drive | 0.9 | 4 | 225.0 | 167 |
| 113 | Origin 315p | Spectre | A | Quantum Drive | 0.9 | 4 | 225.0 | 218 |
| 114 | Origin 315p | Zephyr | B | Quantum Drive | 0.9 | 4 | 225.0 | 184 |
| 115 | Origin 315p | Drift | C | Quantum Drive | 0.9 | 4 | 225.0 | 167 |
| 116 | RSI Aurora Mk II | Spectre | A | Quantum Drive | 0.9 | 4 | 225.0 | 218 |
| 117 | RSI Aurora Mk II | Zephyr | B | Quantum Drive | 0.9 | 4 | 225.0 | 184 |
| 118 | RSI Aurora Mk II | Drift | C | Quantum Drive | 0.9 | 4 | 225.0 | 167 |
| 119 | RSI Mantis | Spectre | A | Quantum Drive | 0.9 | 4 | 225.0 | 218 |
| 120 | RSI Mantis | Zephyr | B | Quantum Drive | 0.9 | 4 | 225.0 | 184 |
| 121 | RSI Mantis | Drift | C | Quantum Drive | 0.9 | 4 | 225.0 | 167 |
| 122 | RSI Meteor | Spectre | A | Quantum Drive | 0.9 | 4 | 225.0 | 218 |
| 123 | RSI Meteor | Zephyr | B | Quantum Drive | 0.9 | 4 | 225.0 | 184 |
| 124 | RSI Meteor | Drift | C | Quantum Drive | 0.9 | 4 | 225.0 | 167 |
| 125 | RSI Scorpius | Spectre | A | Quantum Drive | 0.9 | 4 | 225.0 | 218 |
| 126 | RSI Scorpius | Zephyr | B | Quantum Drive | 0.9 | 4 | 225.0 | 184 |
| 127 | RSI Scorpius | Drift | C | Quantum Drive | 0.9 | 4 | 225.0 | 167 |
| 128 | RSI Scorpius Antares | Spectre | A | Quantum Drive | 0.9 | 4 | 225.0 | 218 |
| 129 | RSI Scorpius Antares | Zephyr | B | Quantum Drive | 0.9 | 4 | 225.0 | 184 |
| 130 | RSI Scorpius Antares | Drift | C | Quantum Drive | 0.9 | 4 | 225.0 | 167 |
| 131 | Anvil Gladiator | Goliath | C | Quantum Drive | 1.1 | 5 | 220.0 | 219 |
| 132 | Anvil Gladiator | Siren | B | Quantum Drive | 1.1 | 5 | 220.0 | 178 |
| 133 | Anvil Gladiator | Voyage | B | Quantum Drive | 1.1 | 5 | 220.0 | 208 |
| 134 | Anvil Gladiator | Eos | C | Quantum Drive | 1.1 | 5 | 220.0 | 199 |
| 135 | Anvil Gladiator | Flood | D | Quantum Drive | 1.1 | 5 | 220.0 | 188 |
| 136 | Anvil Gladiator | LightFire | C | Quantum Drive | 1.1 | 5 | 220.0 | 239 |
| 137 | Anvil Gladiator | Hyperion | B | Quantum Drive | 1.1 | 5 | 220.0 | 219 |
| 138 | Anvil Gladiator | Atlas | A | Quantum Drive | 1.1 | 5 | 220.0 | 259 |
| 139 | Anvil Gladiator | FoxFire | B | Quantum Drive | 1.1 | 5 | 220.0 | 263 |
| 140 | Anvil Gladiator | Burst | B | Quantum Drive | 1.1 | 5 | 220.0 | 230 |
| 141 | Anvil Gladiator | Beacon ★ | C | Quantum Drive | 1.1 | 5 | 220.0 | 161 |
| 142 | Anvil Gladiator | Colossus | B | Quantum Drive | 1.1 | 5 | 220.0 | 241 |
| 143 | Anvil Gladiator | VK-00 | A | Quantum Drive | 1.1 | 5 | 220.0 | 210 |
| 144 | Anvil Gladiator | Vulcan | D | Quantum Drive | 1.1 | 5 | 220.0 | 197 |
| 145 | Anvil Gladiator | Wayfare | D | Quantum Drive | 1.1 | 5 | 220.0 | 170 |
| 146 | Anvil Gladiator | Expedition | C | Quantum Drive | 1.1 | 5 | 220.0 | 189 |
| 147 | Anvil Gladiator | Rush | C | Quantum Drive | 1.1 | 5 | 220.0 | 209 |
| 148 | Banu Defender | Goliath | C | Quantum Drive | 1.1 | 5 | 220.0 | 219 |
| 149 | Banu Defender | Siren | B | Quantum Drive | 1.1 | 5 | 220.0 | 178 |
| 150 | Banu Defender | Voyage | B | Quantum Drive | 1.1 | 5 | 220.0 | 208 |
| 151 | Banu Defender | Eos | C | Quantum Drive | 1.1 | 5 | 220.0 | 199 |
| 152 | Banu Defender | Flood | D | Quantum Drive | 1.1 | 5 | 220.0 | 188 |
| 153 | Banu Defender | LightFire | C | Quantum Drive | 1.1 | 5 | 220.0 | 239 |
| 154 | Banu Defender | Hyperion | B | Quantum Drive | 1.1 | 5 | 220.0 | 219 |
| 155 | Banu Defender | Atlas | A | Quantum Drive | 1.1 | 5 | 220.0 | 259 |
| 156 | Banu Defender | FoxFire | B | Quantum Drive | 1.1 | 5 | 220.0 | 263 |
| 157 | Banu Defender | Burst | B | Quantum Drive | 1.1 | 5 | 220.0 | 230 |
| 158 | Banu Defender | Beacon ★ | C | Quantum Drive | 1.1 | 5 | 220.0 | 161 |
| 159 | Banu Defender | Colossus | B | Quantum Drive | 1.1 | 5 | 220.0 | 241 |
| 160 | Banu Defender | VK-00 | A | Quantum Drive | 1.1 | 5 | 220.0 | 210 |
| 161 | Banu Defender | Vulcan | D | Quantum Drive | 1.1 | 5 | 220.0 | 197 |
| 162 | Banu Defender | Wayfare | D | Quantum Drive | 1.1 | 5 | 220.0 | 170 |
| 163 | Banu Defender | Expedition | C | Quantum Drive | 1.1 | 5 | 220.0 | 189 |
| 164 | Banu Defender | Rush | C | Quantum Drive | 1.1 | 5 | 220.0 | 209 |
| 165 | C.O. Nomad | Goliath | C | Quantum Drive | 1.0 | 5 | 200.0 | 219 |
| 166 | C.O. Nomad | Siren | B | Quantum Drive | 1.0 | 5 | 200.0 | 178 |
| 167 | C.O. Nomad | Voyage | B | Quantum Drive | 1.0 | 5 | 200.0 | 208 |
| 168 | C.O. Nomad | Eos | C | Quantum Drive | 1.0 | 5 | 200.0 | 199 |
| 169 | C.O. Nomad | Flood | D | Quantum Drive | 1.0 | 5 | 200.0 | 188 |
| 170 | C.O. Nomad | LightFire | C | Quantum Drive | 1.0 | 5 | 200.0 | 239 |
| 171 | C.O. Nomad | Hyperion | B | Quantum Drive | 1.0 | 5 | 200.0 | 219 |
| 172 | C.O. Nomad | Atlas | A | Quantum Drive | 1.0 | 5 | 200.0 | 259 |
| 173 | C.O. Nomad | FoxFire | B | Quantum Drive | 1.0 | 5 | 200.0 | 263 |
| 174 | C.O. Nomad | Burst | B | Quantum Drive | 1.0 | 5 | 200.0 | 230 |
| 175 | C.O. Nomad | Beacon | C | Quantum Drive | 1.0 | 5 | 200.0 | 161 |
| 176 | C.O. Nomad | Colossus | B | Quantum Drive | 1.0 | 5 | 200.0 | 241 |
| 177 | C.O. Nomad | VK-00 | A | Quantum Drive | 1.0 | 5 | 200.0 | 210 |
| 178 | C.O. Nomad | Vulcan | D | Quantum Drive | 1.0 | 5 | 200.0 | 197 |
| 179 | C.O. Nomad | Wayfare | D | Quantum Drive | 1.0 | 5 | 200.0 | 170 |
| 180 | C.O. Nomad | Expedition ★ | C | Quantum Drive | 1.0 | 5 | 200.0 | 189 |
| 181 | C.O. Nomad | Rush | C | Quantum Drive | 1.0 | 5 | 200.0 | 209 |
| 182 | Drake Herald | Goliath | C | Quantum Drive | 1.0 | 5 | 200.0 | 219 |
| 183 | Drake Herald | Siren | B | Quantum Drive | 1.0 | 5 | 200.0 | 178 |
| 184 | Drake Herald | Voyage | B | Quantum Drive | 1.0 | 5 | 200.0 | 208 |
| 185 | Drake Herald | Eos | C | Quantum Drive | 1.0 | 5 | 200.0 | 199 |
| 186 | Drake Herald | Flood | D | Quantum Drive | 1.0 | 5 | 200.0 | 188 |
| 187 | Drake Herald | LightFire | C | Quantum Drive | 1.0 | 5 | 200.0 | 239 |
| 188 | Drake Herald | Hyperion | B | Quantum Drive | 1.0 | 5 | 200.0 | 219 |
| 189 | Drake Herald | Atlas | A | Quantum Drive | 1.0 | 5 | 200.0 | 259 |
| 190 | Drake Herald | FoxFire | B | Quantum Drive | 1.0 | 5 | 200.0 | 263 |
| 191 | Drake Herald | Burst | B | Quantum Drive | 1.0 | 5 | 200.0 | 230 |
| 192 | Drake Herald | Beacon | C | Quantum Drive | 1.0 | 5 | 200.0 | 161 |
| 193 | Drake Herald | Colossus | B | Quantum Drive | 1.0 | 5 | 200.0 | 241 |
| 194 | Drake Herald | VK-00 | A | Quantum Drive | 1.0 | 5 | 200.0 | 210 |
| 195 | Drake Herald | Vulcan | D | Quantum Drive | 1.0 | 5 | 200.0 | 197 |
| 196 | Drake Herald | Wayfare | D | Quantum Drive | 1.0 | 5 | 200.0 | 170 |
| 197 | Drake Herald | Expedition ★ | C | Quantum Drive | 1.0 | 5 | 200.0 | 189 |
| 198 | Drake Herald | Rush | C | Quantum Drive | 1.0 | 5 | 200.0 | 209 |
| 199 | MISC Reliant Sen | Spectre | A | Quantum Drive | 0.8 | 4 | 200.0 | 218 |
| 200 | MISC Reliant Sen | Zephyr | B | Quantum Drive | 0.8 | 4 | 200.0 | 184 |
| 201 | MISC Reliant Sen | Drift | C | Quantum Drive | 0.8 | 4 | 200.0 | 167 |
| 202 | MISC Starlite | Goliath ★ | C | Quantum Drive | 1.0 | 5 | 200.0 | 219 |
| 203 | MISC Starlite | Siren | B | Quantum Drive | 1.0 | 5 | 200.0 | 178 |
| 204 | MISC Starlite | Voyage | B | Quantum Drive | 1.0 | 5 | 200.0 | 208 |
| 205 | MISC Starlite | Eos | C | Quantum Drive | 1.0 | 5 | 200.0 | 199 |
| 206 | MISC Starlite | Flood | D | Quantum Drive | 1.0 | 5 | 200.0 | 188 |
| 207 | MISC Starlite | LightFire | C | Quantum Drive | 1.0 | 5 | 200.0 | 239 |
| 208 | MISC Starlite | Hyperion | B | Quantum Drive | 1.0 | 5 | 200.0 | 219 |
| 209 | MISC Starlite | Atlas | A | Quantum Drive | 1.0 | 5 | 200.0 | 259 |
| 210 | MISC Starlite | FoxFire | B | Quantum Drive | 1.0 | 5 | 200.0 | 263 |
| 211 | MISC Starlite | Burst | B | Quantum Drive | 1.0 | 5 | 200.0 | 230 |
| 212 | MISC Starlite | Beacon | C | Quantum Drive | 1.0 | 5 | 200.0 | 161 |
| 213 | MISC Starlite | Colossus | B | Quantum Drive | 1.0 | 5 | 200.0 | 241 |
| 214 | MISC Starlite | VK-00 | A | Quantum Drive | 1.0 | 5 | 200.0 | 210 |
| 215 | MISC Starlite | Vulcan | D | Quantum Drive | 1.0 | 5 | 200.0 | 197 |
| 216 | MISC Starlite | Wayfare | D | Quantum Drive | 1.0 | 5 | 200.0 | 170 |
| 217 | MISC Starlite | Expedition | C | Quantum Drive | 1.0 | 5 | 200.0 | 189 |
| 218 | MISC Starlite | Rush | C | Quantum Drive | 1.0 | 5 | 200.0 | 209 |
| 219 | Aegis Eclipse | Goliath | C | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 220 | Aegis Eclipse | Siren | B | Quantum Drive | 0.9 | 5 | 180.0 | 178 |
| 221 | Aegis Eclipse | Voyage | B | Quantum Drive | 0.9 | 5 | 180.0 | 208 |
| 222 | Aegis Eclipse | Eos | C | Quantum Drive | 0.9 | 5 | 180.0 | 199 |
| 223 | Aegis Eclipse | Flood | D | Quantum Drive | 0.9 | 5 | 180.0 | 188 |
| 224 | Aegis Eclipse | LightFire | C | Quantum Drive | 0.9 | 5 | 180.0 | 239 |
| 225 | Aegis Eclipse | Hyperion | B | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 226 | Aegis Eclipse | Atlas | A | Quantum Drive | 0.9 | 5 | 180.0 | 259 |
| 227 | Aegis Eclipse | FoxFire | B | Quantum Drive | 0.9 | 5 | 180.0 | 263 |
| 228 | Aegis Eclipse | Burst | B | Quantum Drive | 0.9 | 5 | 180.0 | 230 |
| 229 | Aegis Eclipse | Beacon | C | Quantum Drive | 0.9 | 5 | 180.0 | 161 |
| 230 | Aegis Eclipse | Colossus | B | Quantum Drive | 0.9 | 5 | 180.0 | 241 |
| 231 | Aegis Eclipse | VK-00 | A | Quantum Drive | 0.9 | 5 | 180.0 | 210 |
| 232 | Aegis Eclipse | Vulcan | D | Quantum Drive | 0.9 | 5 | 180.0 | 197 |
| 233 | Aegis Eclipse | Wayfare | D | Quantum Drive | 0.9 | 5 | 180.0 | 170 |
| 234 | Aegis Eclipse | Expedition | C | Quantum Drive | 0.9 | 5 | 180.0 | 189 |
| 235 | Aegis Eclipse | Rush | C | Quantum Drive | 0.9 | 5 | 180.0 | 209 |
| 236 | Aegis Sabre | Goliath | C | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 237 | Aegis Sabre | Siren | B | Quantum Drive | 0.9 | 5 | 180.0 | 178 |
| 238 | Aegis Sabre | Voyage | B | Quantum Drive | 0.9 | 5 | 180.0 | 208 |
| 239 | Aegis Sabre | Eos | C | Quantum Drive | 0.9 | 5 | 180.0 | 199 |
| 240 | Aegis Sabre | Flood | D | Quantum Drive | 0.9 | 5 | 180.0 | 188 |
| 241 | Aegis Sabre | LightFire | C | Quantum Drive | 0.9 | 5 | 180.0 | 239 |
| 242 | Aegis Sabre | Hyperion | B | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 243 | Aegis Sabre | Atlas | A | Quantum Drive | 0.9 | 5 | 180.0 | 259 |
| 244 | Aegis Sabre | FoxFire | B | Quantum Drive | 0.9 | 5 | 180.0 | 263 |
| 245 | Aegis Sabre | Burst | B | Quantum Drive | 0.9 | 5 | 180.0 | 230 |
| 246 | Aegis Sabre | Beacon | C | Quantum Drive | 0.9 | 5 | 180.0 | 161 |
| 247 | Aegis Sabre | Colossus | B | Quantum Drive | 0.9 | 5 | 180.0 | 241 |
| 248 | Aegis Sabre | VK-00 | A | Quantum Drive | 0.9 | 5 | 180.0 | 210 |
| 249 | Aegis Sabre | Vulcan | D | Quantum Drive | 0.9 | 5 | 180.0 | 197 |
| 250 | Aegis Sabre | Wayfare | D | Quantum Drive | 0.9 | 5 | 180.0 | 170 |
| 251 | Aegis Sabre | Expedition | C | Quantum Drive | 0.9 | 5 | 180.0 | 189 |
| 252 | Aegis Sabre | Rush | C | Quantum Drive | 0.9 | 5 | 180.0 | 209 |
| 253 | Aegis Sabre Comet | Goliath | C | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 254 | Aegis Sabre Comet | Siren | B | Quantum Drive | 0.9 | 5 | 180.0 | 178 |
| 255 | Aegis Sabre Comet | Voyage | B | Quantum Drive | 0.9 | 5 | 180.0 | 208 |
| 256 | Aegis Sabre Comet | Eos | C | Quantum Drive | 0.9 | 5 | 180.0 | 199 |
| 257 | Aegis Sabre Comet | Flood | D | Quantum Drive | 0.9 | 5 | 180.0 | 188 |
| 258 | Aegis Sabre Comet | LightFire | C | Quantum Drive | 0.9 | 5 | 180.0 | 239 |
| 259 | Aegis Sabre Comet | Hyperion | B | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 260 | Aegis Sabre Comet | Atlas | A | Quantum Drive | 0.9 | 5 | 180.0 | 259 |
| 261 | Aegis Sabre Comet | FoxFire | B | Quantum Drive | 0.9 | 5 | 180.0 | 263 |
| 262 | Aegis Sabre Comet | Burst | B | Quantum Drive | 0.9 | 5 | 180.0 | 230 |
| 263 | Aegis Sabre Comet | Beacon | C | Quantum Drive | 0.9 | 5 | 180.0 | 161 |
| 264 | Aegis Sabre Comet | Colossus | B | Quantum Drive | 0.9 | 5 | 180.0 | 241 |
| 265 | Aegis Sabre Comet | VK-00 | A | Quantum Drive | 0.9 | 5 | 180.0 | 210 |
| 266 | Aegis Sabre Comet | Vulcan | D | Quantum Drive | 0.9 | 5 | 180.0 | 197 |
| 267 | Aegis Sabre Comet | Wayfare | D | Quantum Drive | 0.9 | 5 | 180.0 | 170 |
| 268 | Aegis Sabre Comet | Expedition | C | Quantum Drive | 0.9 | 5 | 180.0 | 189 |
| 269 | Aegis Sabre Comet | Rush | C | Quantum Drive | 0.9 | 5 | 180.0 | 209 |
| 270 | Aegis Sabre Firebird | Goliath | C | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 271 | Aegis Sabre Firebird | Siren | B | Quantum Drive | 0.9 | 5 | 180.0 | 178 |
| 272 | Aegis Sabre Firebird | Voyage | B | Quantum Drive | 0.9 | 5 | 180.0 | 208 |
| 273 | Aegis Sabre Firebird | Eos | C | Quantum Drive | 0.9 | 5 | 180.0 | 199 |
| 274 | Aegis Sabre Firebird | Flood | D | Quantum Drive | 0.9 | 5 | 180.0 | 188 |
| 275 | Aegis Sabre Firebird | LightFire | C | Quantum Drive | 0.9 | 5 | 180.0 | 239 |
| 276 | Aegis Sabre Firebird | Hyperion | B | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 277 | Aegis Sabre Firebird | Atlas | A | Quantum Drive | 0.9 | 5 | 180.0 | 259 |
| 278 | Aegis Sabre Firebird | FoxFire | B | Quantum Drive | 0.9 | 5 | 180.0 | 263 |
| 279 | Aegis Sabre Firebird | Burst | B | Quantum Drive | 0.9 | 5 | 180.0 | 230 |
| 280 | Aegis Sabre Firebird | Beacon | C | Quantum Drive | 0.9 | 5 | 180.0 | 161 |
| 281 | Aegis Sabre Firebird | Colossus | B | Quantum Drive | 0.9 | 5 | 180.0 | 241 |
| 282 | Aegis Sabre Firebird | VK-00 | A | Quantum Drive | 0.9 | 5 | 180.0 | 210 |
| 283 | Aegis Sabre Firebird | Vulcan | D | Quantum Drive | 0.9 | 5 | 180.0 | 197 |
| 284 | Aegis Sabre Firebird | Wayfare | D | Quantum Drive | 0.9 | 5 | 180.0 | 170 |
| 285 | Aegis Sabre Firebird | Expedition | C | Quantum Drive | 0.9 | 5 | 180.0 | 189 |
| 286 | Aegis Sabre Firebird | Rush | C | Quantum Drive | 0.9 | 5 | 180.0 | 209 |
| 287 | Aegis Sabre Peregrine | Goliath | C | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 288 | Aegis Sabre Peregrine | Siren | B | Quantum Drive | 0.9 | 5 | 180.0 | 178 |
| 289 | Aegis Sabre Peregrine | Voyage | B | Quantum Drive | 0.9 | 5 | 180.0 | 208 |
| 290 | Aegis Sabre Peregrine | Eos | C | Quantum Drive | 0.9 | 5 | 180.0 | 199 |
| 291 | Aegis Sabre Peregrine | Flood | D | Quantum Drive | 0.9 | 5 | 180.0 | 188 |
| 292 | Aegis Sabre Peregrine | LightFire | C | Quantum Drive | 0.9 | 5 | 180.0 | 239 |
| 293 | Aegis Sabre Peregrine | Hyperion | B | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 294 | Aegis Sabre Peregrine | Atlas | A | Quantum Drive | 0.9 | 5 | 180.0 | 259 |
| 295 | Aegis Sabre Peregrine | FoxFire | B | Quantum Drive | 0.9 | 5 | 180.0 | 263 |
| 296 | Aegis Sabre Peregrine | Burst | B | Quantum Drive | 0.9 | 5 | 180.0 | 230 |
| 297 | Aegis Sabre Peregrine | Beacon | C | Quantum Drive | 0.9 | 5 | 180.0 | 161 |
| 298 | Aegis Sabre Peregrine | Colossus | B | Quantum Drive | 0.9 | 5 | 180.0 | 241 |
| 299 | Aegis Sabre Peregrine | VK-00 | A | Quantum Drive | 0.9 | 5 | 180.0 | 210 |
| 300 | Aegis Sabre Peregrine | Vulcan | D | Quantum Drive | 0.9 | 5 | 180.0 | 197 |
| 301 | Aegis Sabre Peregrine | Wayfare | D | Quantum Drive | 0.9 | 5 | 180.0 | 170 |
| 302 | Aegis Sabre Peregrine | Expedition | C | Quantum Drive | 0.9 | 5 | 180.0 | 189 |
| 303 | Aegis Sabre Peregrine | Rush | C | Quantum Drive | 0.9 | 5 | 180.0 | 209 |
| 304 | Anvil C8 Pisces | Goliath | C | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 305 | Anvil C8 Pisces | Siren | B | Quantum Drive | 0.9 | 5 | 180.0 | 178 |
| 306 | Anvil C8 Pisces | Voyage | B | Quantum Drive | 0.9 | 5 | 180.0 | 208 |
| 307 | Anvil C8 Pisces | Eos | C | Quantum Drive | 0.9 | 5 | 180.0 | 199 |
| 308 | Anvil C8 Pisces | Flood | D | Quantum Drive | 0.9 | 5 | 180.0 | 188 |
| 309 | Anvil C8 Pisces | LightFire | C | Quantum Drive | 0.9 | 5 | 180.0 | 239 |
| 310 | Anvil C8 Pisces | Hyperion | B | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 311 | Anvil C8 Pisces | Atlas | A | Quantum Drive | 0.9 | 5 | 180.0 | 259 |
| 312 | Anvil C8 Pisces | FoxFire | B | Quantum Drive | 0.9 | 5 | 180.0 | 263 |
| 313 | Anvil C8 Pisces | Burst | B | Quantum Drive | 0.9 | 5 | 180.0 | 230 |
| 314 | Anvil C8 Pisces | Beacon | C | Quantum Drive | 0.9 | 5 | 180.0 | 161 |
| 315 | Anvil C8 Pisces | Colossus | B | Quantum Drive | 0.9 | 5 | 180.0 | 241 |
| 316 | Anvil C8 Pisces | VK-00 | A | Quantum Drive | 0.9 | 5 | 180.0 | 210 |
| 317 | Anvil C8 Pisces | Vulcan | D | Quantum Drive | 0.9 | 5 | 180.0 | 197 |
| 318 | Anvil C8 Pisces | Wayfare | D | Quantum Drive | 0.9 | 5 | 180.0 | 170 |
| 319 | Anvil C8 Pisces | Expedition ★ | C | Quantum Drive | 0.9 | 5 | 180.0 | 189 |
| 320 | Anvil C8 Pisces | Rush | C | Quantum Drive | 0.9 | 5 | 180.0 | 209 |
| 321 | Anvil C8R Pisces Rescue | Goliath | C | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 322 | Anvil C8R Pisces Rescue | Siren | B | Quantum Drive | 0.9 | 5 | 180.0 | 178 |
| 323 | Anvil C8R Pisces Rescue | Voyage | B | Quantum Drive | 0.9 | 5 | 180.0 | 208 |
| 324 | Anvil C8R Pisces Rescue | Eos | C | Quantum Drive | 0.9 | 5 | 180.0 | 199 |
| 325 | Anvil C8R Pisces Rescue | Flood | D | Quantum Drive | 0.9 | 5 | 180.0 | 188 |
| 326 | Anvil C8R Pisces Rescue | LightFire | C | Quantum Drive | 0.9 | 5 | 180.0 | 239 |
| 327 | Anvil C8R Pisces Rescue | Hyperion | B | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 328 | Anvil C8R Pisces Rescue | Atlas | A | Quantum Drive | 0.9 | 5 | 180.0 | 259 |
| 329 | Anvil C8R Pisces Rescue | FoxFire | B | Quantum Drive | 0.9 | 5 | 180.0 | 263 |
| 330 | Anvil C8R Pisces Rescue | Burst | B | Quantum Drive | 0.9 | 5 | 180.0 | 230 |
| 331 | Anvil C8R Pisces Rescue | Beacon | C | Quantum Drive | 0.9 | 5 | 180.0 | 161 |
| 332 | Anvil C8R Pisces Rescue | Colossus | B | Quantum Drive | 0.9 | 5 | 180.0 | 241 |
| 333 | Anvil C8R Pisces Rescue | VK-00 | A | Quantum Drive | 0.9 | 5 | 180.0 | 210 |
| 334 | Anvil C8R Pisces Rescue | Vulcan | D | Quantum Drive | 0.9 | 5 | 180.0 | 197 |
| 335 | Anvil C8R Pisces Rescue | Wayfare | D | Quantum Drive | 0.9 | 5 | 180.0 | 170 |
| 336 | Anvil C8R Pisces Rescue | Expedition ★ | C | Quantum Drive | 0.9 | 5 | 180.0 | 189 |
| 337 | Anvil C8R Pisces Rescue | Rush | C | Quantum Drive | 0.9 | 5 | 180.0 | 209 |
| 338 | Anvil C8X Pisces Expedition | Goliath | C | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 339 | Anvil C8X Pisces Expedition | Siren | B | Quantum Drive | 0.9 | 5 | 180.0 | 178 |
| 340 | Anvil C8X Pisces Expedition | Voyage | B | Quantum Drive | 0.9 | 5 | 180.0 | 208 |
| 341 | Anvil C8X Pisces Expedition | Eos | C | Quantum Drive | 0.9 | 5 | 180.0 | 199 |
| 342 | Anvil C8X Pisces Expedition | Flood | D | Quantum Drive | 0.9 | 5 | 180.0 | 188 |
| 343 | Anvil C8X Pisces Expedition | LightFire | C | Quantum Drive | 0.9 | 5 | 180.0 | 239 |
| 344 | Anvil C8X Pisces Expedition | Hyperion | B | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 345 | Anvil C8X Pisces Expedition | Atlas | A | Quantum Drive | 0.9 | 5 | 180.0 | 259 |
| 346 | Anvil C8X Pisces Expedition | FoxFire | B | Quantum Drive | 0.9 | 5 | 180.0 | 263 |
| 347 | Anvil C8X Pisces Expedition | Burst | B | Quantum Drive | 0.9 | 5 | 180.0 | 230 |
| 348 | Anvil C8X Pisces Expedition | Beacon | C | Quantum Drive | 0.9 | 5 | 180.0 | 161 |
| 349 | Anvil C8X Pisces Expedition | Colossus | B | Quantum Drive | 0.9 | 5 | 180.0 | 241 |
| 350 | Anvil C8X Pisces Expedition | VK-00 | A | Quantum Drive | 0.9 | 5 | 180.0 | 210 |
| 351 | Anvil C8X Pisces Expedition | Vulcan | D | Quantum Drive | 0.9 | 5 | 180.0 | 197 |
| 352 | Anvil C8X Pisces Expedition | Wayfare | D | Quantum Drive | 0.9 | 5 | 180.0 | 170 |
| 353 | Anvil C8X Pisces Expedition | Expedition ★ | C | Quantum Drive | 0.9 | 5 | 180.0 | 189 |
| 354 | Anvil C8X Pisces Expedition | Rush | C | Quantum Drive | 0.9 | 5 | 180.0 | 209 |
| 355 | Anvil F7C Hornet Mk II | Goliath | C | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 356 | Anvil F7C Hornet Mk II | Siren | B | Quantum Drive | 0.9 | 5 | 180.0 | 178 |
| 357 | Anvil F7C Hornet Mk II | Voyage | B | Quantum Drive | 0.9 | 5 | 180.0 | 208 |
| 358 | Anvil F7C Hornet Mk II | Eos ★ | C | Quantum Drive | 0.9 | 5 | 180.0 | 199 |
| 359 | Anvil F7C Hornet Mk II | Flood | D | Quantum Drive | 0.9 | 5 | 180.0 | 188 |
| 360 | Anvil F7C Hornet Mk II | LightFire | C | Quantum Drive | 0.9 | 5 | 180.0 | 239 |
| 361 | Anvil F7C Hornet Mk II | Hyperion | B | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 362 | Anvil F7C Hornet Mk II | Atlas | A | Quantum Drive | 0.9 | 5 | 180.0 | 259 |
| 363 | Anvil F7C Hornet Mk II | FoxFire | B | Quantum Drive | 0.9 | 5 | 180.0 | 263 |
| 364 | Anvil F7C Hornet Mk II | Burst | B | Quantum Drive | 0.9 | 5 | 180.0 | 230 |
| 365 | Anvil F7C Hornet Mk II | Beacon | C | Quantum Drive | 0.9 | 5 | 180.0 | 161 |
| 366 | Anvil F7C Hornet Mk II | Colossus | B | Quantum Drive | 0.9 | 5 | 180.0 | 241 |
| 367 | Anvil F7C Hornet Mk II | VK-00 | A | Quantum Drive | 0.9 | 5 | 180.0 | 210 |
| 368 | Anvil F7C Hornet Mk II | Vulcan | D | Quantum Drive | 0.9 | 5 | 180.0 | 197 |
| 369 | Anvil F7C Hornet Mk II | Wayfare | D | Quantum Drive | 0.9 | 5 | 180.0 | 170 |
| 370 | Anvil F7C Hornet Mk II | Expedition | C | Quantum Drive | 0.9 | 5 | 180.0 | 189 |
| 371 | Anvil F7C Hornet Mk II | Rush | C | Quantum Drive | 0.9 | 5 | 180.0 | 209 |
| 372 | Anvil F7C-R Hornet Tracker Mk II | Goliath | C | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 373 | Anvil F7C-R Hornet Tracker Mk II | Siren | B | Quantum Drive | 0.9 | 5 | 180.0 | 178 |
| 374 | Anvil F7C-R Hornet Tracker Mk II | Voyage | B | Quantum Drive | 0.9 | 5 | 180.0 | 208 |
| 375 | Anvil F7C-R Hornet Tracker Mk II | Eos ★ | C | Quantum Drive | 0.9 | 5 | 180.0 | 199 |
| 376 | Anvil F7C-R Hornet Tracker Mk II | Flood | D | Quantum Drive | 0.9 | 5 | 180.0 | 188 |
| 377 | Anvil F7C-R Hornet Tracker Mk II | LightFire | C | Quantum Drive | 0.9 | 5 | 180.0 | 239 |
| 378 | Anvil F7C-R Hornet Tracker Mk II | Hyperion | B | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 379 | Anvil F7C-R Hornet Tracker Mk II | Atlas | A | Quantum Drive | 0.9 | 5 | 180.0 | 259 |
| 380 | Anvil F7C-R Hornet Tracker Mk II | FoxFire | B | Quantum Drive | 0.9 | 5 | 180.0 | 263 |
| 381 | Anvil F7C-R Hornet Tracker Mk II | Burst | B | Quantum Drive | 0.9 | 5 | 180.0 | 230 |
| 382 | Anvil F7C-R Hornet Tracker Mk II | Beacon | C | Quantum Drive | 0.9 | 5 | 180.0 | 161 |
| 383 | Anvil F7C-R Hornet Tracker Mk II | Colossus | B | Quantum Drive | 0.9 | 5 | 180.0 | 241 |
| 384 | Anvil F7C-R Hornet Tracker Mk II | VK-00 | A | Quantum Drive | 0.9 | 5 | 180.0 | 210 |
| 385 | Anvil F7C-R Hornet Tracker Mk II | Vulcan | D | Quantum Drive | 0.9 | 5 | 180.0 | 197 |
| 386 | Anvil F7C-R Hornet Tracker Mk II | Wayfare | D | Quantum Drive | 0.9 | 5 | 180.0 | 170 |
| 387 | Anvil F7C-R Hornet Tracker Mk II | Expedition | C | Quantum Drive | 0.9 | 5 | 180.0 | 189 |
| 388 | Anvil F7C-R Hornet Tracker Mk II | Rush | C | Quantum Drive | 0.9 | 5 | 180.0 | 209 |
| 389 | Anvil F7C-S Hornet Ghost Mk II | Goliath | C | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 390 | Anvil F7C-S Hornet Ghost Mk II | Siren | B | Quantum Drive | 0.9 | 5 | 180.0 | 178 |
| 391 | Anvil F7C-S Hornet Ghost Mk II | Voyage | B | Quantum Drive | 0.9 | 5 | 180.0 | 208 |
| 392 | Anvil F7C-S Hornet Ghost Mk II | Eos | C | Quantum Drive | 0.9 | 5 | 180.0 | 199 |
| 393 | Anvil F7C-S Hornet Ghost Mk II | Flood | D | Quantum Drive | 0.9 | 5 | 180.0 | 188 |
| 394 | Anvil F7C-S Hornet Ghost Mk II | LightFire | C | Quantum Drive | 0.9 | 5 | 180.0 | 239 |
| 395 | Anvil F7C-S Hornet Ghost Mk II | Hyperion | B | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 396 | Anvil F7C-S Hornet Ghost Mk II | Atlas | A | Quantum Drive | 0.9 | 5 | 180.0 | 259 |
| 397 | Anvil F7C-S Hornet Ghost Mk II | FoxFire | B | Quantum Drive | 0.9 | 5 | 180.0 | 263 |
| 398 | Anvil F7C-S Hornet Ghost Mk II | Burst | B | Quantum Drive | 0.9 | 5 | 180.0 | 230 |
| 399 | Anvil F7C-S Hornet Ghost Mk II | Beacon | C | Quantum Drive | 0.9 | 5 | 180.0 | 161 |
| 400 | Anvil F7C-S Hornet Ghost Mk II | Colossus | B | Quantum Drive | 0.9 | 5 | 180.0 | 241 |
| 401 | Anvil F7C-S Hornet Ghost Mk II | VK-00 | A | Quantum Drive | 0.9 | 5 | 180.0 | 210 |
| 402 | Anvil F7C-S Hornet Ghost Mk II | Vulcan | D | Quantum Drive | 0.9 | 5 | 180.0 | 197 |
| 403 | Anvil F7C-S Hornet Ghost Mk II | Wayfare | D | Quantum Drive | 0.9 | 5 | 180.0 | 170 |
| 404 | Anvil F7C-S Hornet Ghost Mk II | Expedition | C | Quantum Drive | 0.9 | 5 | 180.0 | 189 |
| 405 | Anvil F7C-S Hornet Ghost Mk II | Rush | C | Quantum Drive | 0.9 | 5 | 180.0 | 209 |
| 406 | Anvil Hurricane | Goliath | C | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 407 | Anvil Hurricane | Siren | B | Quantum Drive | 0.9 | 5 | 180.0 | 178 |
| 408 | Anvil Hurricane | Voyage | B | Quantum Drive | 0.9 | 5 | 180.0 | 208 |
| 409 | Anvil Hurricane | Eos | C | Quantum Drive | 0.9 | 5 | 180.0 | 199 |
| 410 | Anvil Hurricane | Flood | D | Quantum Drive | 0.9 | 5 | 180.0 | 188 |
| 411 | Anvil Hurricane | LightFire | C | Quantum Drive | 0.9 | 5 | 180.0 | 239 |
| 412 | Anvil Hurricane | Hyperion | B | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 413 | Anvil Hurricane | Atlas | A | Quantum Drive | 0.9 | 5 | 180.0 | 259 |
| 414 | Anvil Hurricane | FoxFire | B | Quantum Drive | 0.9 | 5 | 180.0 | 263 |
| 415 | Anvil Hurricane | Burst | B | Quantum Drive | 0.9 | 5 | 180.0 | 230 |
| 416 | Anvil Hurricane | Beacon | C | Quantum Drive | 0.9 | 5 | 180.0 | 161 |
| 417 | Anvil Hurricane | Colossus | B | Quantum Drive | 0.9 | 5 | 180.0 | 241 |
| 418 | Anvil Hurricane | VK-00 | A | Quantum Drive | 0.9 | 5 | 180.0 | 210 |
| 419 | Anvil Hurricane | Vulcan | D | Quantum Drive | 0.9 | 5 | 180.0 | 197 |
| 420 | Anvil Hurricane | Wayfare | D | Quantum Drive | 0.9 | 5 | 180.0 | 170 |
| 421 | Anvil Hurricane | Expedition ★ | C | Quantum Drive | 0.9 | 5 | 180.0 | 189 |
| 422 | Anvil Hurricane | Rush | C | Quantum Drive | 0.9 | 5 | 180.0 | 209 |
| 423 | Aopoa San'tok.yāi | Goliath | C | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 424 | Aopoa San'tok.yāi | Siren | B | Quantum Drive | 0.9 | 5 | 180.0 | 178 |
| 425 | Aopoa San'tok.yāi | Voyage | B | Quantum Drive | 0.9 | 5 | 180.0 | 208 |
| 426 | Aopoa San'tok.yāi | Eos | C | Quantum Drive | 0.9 | 5 | 180.0 | 199 |
| 427 | Aopoa San'tok.yāi | Flood | D | Quantum Drive | 0.9 | 5 | 180.0 | 188 |
| 428 | Aopoa San'tok.yāi | LightFire | C | Quantum Drive | 0.9 | 5 | 180.0 | 239 |
| 429 | Aopoa San'tok.yāi | Hyperion | B | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 430 | Aopoa San'tok.yāi | Atlas | A | Quantum Drive | 0.9 | 5 | 180.0 | 259 |
| 431 | Aopoa San'tok.yāi | FoxFire | B | Quantum Drive | 0.9 | 5 | 180.0 | 263 |
| 432 | Aopoa San'tok.yāi | Burst | B | Quantum Drive | 0.9 | 5 | 180.0 | 230 |
| 433 | Aopoa San'tok.yāi | Beacon ★ | C | Quantum Drive | 0.9 | 5 | 180.0 | 161 |
| 434 | Aopoa San'tok.yāi | Colossus | B | Quantum Drive | 0.9 | 5 | 180.0 | 241 |
| 435 | Aopoa San'tok.yāi | VK-00 | A | Quantum Drive | 0.9 | 5 | 180.0 | 210 |
| 436 | Aopoa San'tok.yāi | Vulcan | D | Quantum Drive | 0.9 | 5 | 180.0 | 197 |
| 437 | Aopoa San'tok.yāi | Wayfare | D | Quantum Drive | 0.9 | 5 | 180.0 | 170 |
| 438 | Aopoa San'tok.yāi | Expedition | C | Quantum Drive | 0.9 | 5 | 180.0 | 189 |
| 439 | Aopoa San'tok.yāi | Rush | C | Quantum Drive | 0.9 | 5 | 180.0 | 209 |
| 440 | Drake Vulture | Goliath ★ | C | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 441 | Drake Vulture | Siren | B | Quantum Drive | 0.9 | 5 | 180.0 | 178 |
| 442 | Drake Vulture | Voyage | B | Quantum Drive | 0.9 | 5 | 180.0 | 208 |
| 443 | Drake Vulture | Eos | C | Quantum Drive | 0.9 | 5 | 180.0 | 199 |
| 444 | Drake Vulture | Flood | D | Quantum Drive | 0.9 | 5 | 180.0 | 188 |
| 445 | Drake Vulture | LightFire | C | Quantum Drive | 0.9 | 5 | 180.0 | 239 |
| 446 | Drake Vulture | Hyperion | B | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 447 | Drake Vulture | Atlas | A | Quantum Drive | 0.9 | 5 | 180.0 | 259 |
| 448 | Drake Vulture | FoxFire | B | Quantum Drive | 0.9 | 5 | 180.0 | 263 |
| 449 | Drake Vulture | Burst | B | Quantum Drive | 0.9 | 5 | 180.0 | 230 |
| 450 | Drake Vulture | Beacon | C | Quantum Drive | 0.9 | 5 | 180.0 | 161 |
| 451 | Drake Vulture | Colossus | B | Quantum Drive | 0.9 | 5 | 180.0 | 241 |
| 452 | Drake Vulture | VK-00 | A | Quantum Drive | 0.9 | 5 | 180.0 | 210 |
| 453 | Drake Vulture | Vulcan | D | Quantum Drive | 0.9 | 5 | 180.0 | 197 |
| 454 | Drake Vulture | Wayfare | D | Quantum Drive | 0.9 | 5 | 180.0 | 170 |
| 455 | Drake Vulture | Expedition | C | Quantum Drive | 0.9 | 5 | 180.0 | 189 |
| 456 | Drake Vulture | Rush | C | Quantum Drive | 0.9 | 5 | 180.0 | 209 |
| 457 | MISC Fortune | Goliath ★ | C | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 458 | MISC Fortune | Siren | B | Quantum Drive | 0.9 | 5 | 180.0 | 178 |
| 459 | MISC Fortune | Voyage | B | Quantum Drive | 0.9 | 5 | 180.0 | 208 |
| 460 | MISC Fortune | Eos | C | Quantum Drive | 0.9 | 5 | 180.0 | 199 |
| 461 | MISC Fortune | Flood | D | Quantum Drive | 0.9 | 5 | 180.0 | 188 |
| 462 | MISC Fortune | LightFire | C | Quantum Drive | 0.9 | 5 | 180.0 | 239 |
| 463 | MISC Fortune | Hyperion | B | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 464 | MISC Fortune | Atlas | A | Quantum Drive | 0.9 | 5 | 180.0 | 259 |
| 465 | MISC Fortune | FoxFire | B | Quantum Drive | 0.9 | 5 | 180.0 | 263 |
| 466 | MISC Fortune | Burst | B | Quantum Drive | 0.9 | 5 | 180.0 | 230 |
| 467 | MISC Fortune | Beacon | C | Quantum Drive | 0.9 | 5 | 180.0 | 161 |
| 468 | MISC Fortune | Colossus | B | Quantum Drive | 0.9 | 5 | 180.0 | 241 |
| 469 | MISC Fortune | VK-00 | A | Quantum Drive | 0.9 | 5 | 180.0 | 210 |
| 470 | MISC Fortune | Vulcan | D | Quantum Drive | 0.9 | 5 | 180.0 | 197 |
| 471 | MISC Fortune | Wayfare | D | Quantum Drive | 0.9 | 5 | 180.0 | 170 |
| 472 | MISC Fortune | Expedition | C | Quantum Drive | 0.9 | 5 | 180.0 | 189 |
| 473 | MISC Fortune | Rush | C | Quantum Drive | 0.9 | 5 | 180.0 | 209 |
| 474 | MISC Prospector | Goliath ★ | C | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 475 | MISC Prospector | Siren | B | Quantum Drive | 0.9 | 5 | 180.0 | 178 |
| 476 | MISC Prospector | Voyage | B | Quantum Drive | 0.9 | 5 | 180.0 | 208 |
| 477 | MISC Prospector | Eos | C | Quantum Drive | 0.9 | 5 | 180.0 | 199 |
| 478 | MISC Prospector | Flood | D | Quantum Drive | 0.9 | 5 | 180.0 | 188 |
| 479 | MISC Prospector | LightFire | C | Quantum Drive | 0.9 | 5 | 180.0 | 239 |
| 480 | MISC Prospector | Hyperion | B | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 481 | MISC Prospector | Atlas | A | Quantum Drive | 0.9 | 5 | 180.0 | 259 |
| 482 | MISC Prospector | FoxFire | B | Quantum Drive | 0.9 | 5 | 180.0 | 263 |
| 483 | MISC Prospector | Burst | B | Quantum Drive | 0.9 | 5 | 180.0 | 230 |
| 484 | MISC Prospector | Beacon | C | Quantum Drive | 0.9 | 5 | 180.0 | 161 |
| 485 | MISC Prospector | Colossus | B | Quantum Drive | 0.9 | 5 | 180.0 | 241 |
| 486 | MISC Prospector | VK-00 | A | Quantum Drive | 0.9 | 5 | 180.0 | 210 |
| 487 | MISC Prospector | Vulcan | D | Quantum Drive | 0.9 | 5 | 180.0 | 197 |
| 488 | MISC Prospector | Wayfare | D | Quantum Drive | 0.9 | 5 | 180.0 | 170 |
| 489 | MISC Prospector | Expedition | C | Quantum Drive | 0.9 | 5 | 180.0 | 189 |
| 490 | MISC Prospector | Rush | C | Quantum Drive | 0.9 | 5 | 180.0 | 209 |
| 491 | Origin 100i | Goliath | C | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 492 | Origin 100i | Siren | B | Quantum Drive | 0.9 | 5 | 180.0 | 178 |
| 493 | Origin 100i | Voyage | B | Quantum Drive | 0.9 | 5 | 180.0 | 208 |
| 494 | Origin 100i | Eos | C | Quantum Drive | 0.9 | 5 | 180.0 | 199 |
| 495 | Origin 100i | Flood | D | Quantum Drive | 0.9 | 5 | 180.0 | 188 |
| 496 | Origin 100i | LightFire | C | Quantum Drive | 0.9 | 5 | 180.0 | 239 |
| 497 | Origin 100i | Hyperion | B | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 498 | Origin 100i | Atlas | A | Quantum Drive | 0.9 | 5 | 180.0 | 259 |
| 499 | Origin 100i | FoxFire | B | Quantum Drive | 0.9 | 5 | 180.0 | 263 |
| 500 | Origin 100i | Burst | B | Quantum Drive | 0.9 | 5 | 180.0 | 230 |
| 501 | Origin 100i | Beacon | C | Quantum Drive | 0.9 | 5 | 180.0 | 161 |
| 502 | Origin 100i | Colossus | B | Quantum Drive | 0.9 | 5 | 180.0 | 241 |
| 503 | Origin 100i | VK-00 | A | Quantum Drive | 0.9 | 5 | 180.0 | 210 |
| 504 | Origin 100i | Vulcan | D | Quantum Drive | 0.9 | 5 | 180.0 | 197 |
| 505 | Origin 100i | Wayfare | D | Quantum Drive | 0.9 | 5 | 180.0 | 170 |
| 506 | Origin 100i | Expedition ★ | C | Quantum Drive | 0.9 | 5 | 180.0 | 189 |
| 507 | Origin 100i | Rush | C | Quantum Drive | 0.9 | 5 | 180.0 | 209 |
| 508 | Origin 125a | Goliath | C | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 509 | Origin 125a | Siren | B | Quantum Drive | 0.9 | 5 | 180.0 | 178 |
| 510 | Origin 125a | Voyage | B | Quantum Drive | 0.9 | 5 | 180.0 | 208 |
| 511 | Origin 125a | Eos | C | Quantum Drive | 0.9 | 5 | 180.0 | 199 |
| 512 | Origin 125a | Flood | D | Quantum Drive | 0.9 | 5 | 180.0 | 188 |
| 513 | Origin 125a | LightFire | C | Quantum Drive | 0.9 | 5 | 180.0 | 239 |
| 514 | Origin 125a | Hyperion | B | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 515 | Origin 125a | Atlas | A | Quantum Drive | 0.9 | 5 | 180.0 | 259 |
| 516 | Origin 125a | FoxFire | B | Quantum Drive | 0.9 | 5 | 180.0 | 263 |
| 517 | Origin 125a | Burst | B | Quantum Drive | 0.9 | 5 | 180.0 | 230 |
| 518 | Origin 125a | Beacon | C | Quantum Drive | 0.9 | 5 | 180.0 | 161 |
| 519 | Origin 125a | Colossus | B | Quantum Drive | 0.9 | 5 | 180.0 | 241 |
| 520 | Origin 125a | VK-00 | A | Quantum Drive | 0.9 | 5 | 180.0 | 210 |
| 521 | Origin 125a | Vulcan | D | Quantum Drive | 0.9 | 5 | 180.0 | 197 |
| 522 | Origin 125a | Wayfare | D | Quantum Drive | 0.9 | 5 | 180.0 | 170 |
| 523 | Origin 125a | Expedition ★ | C | Quantum Drive | 0.9 | 5 | 180.0 | 189 |
| 524 | Origin 125a | Rush | C | Quantum Drive | 0.9 | 5 | 180.0 | 209 |
| 525 | Origin 135c | Goliath | C | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 526 | Origin 135c | Siren | B | Quantum Drive | 0.9 | 5 | 180.0 | 178 |
| 527 | Origin 135c | Voyage | B | Quantum Drive | 0.9 | 5 | 180.0 | 208 |
| 528 | Origin 135c | Eos | C | Quantum Drive | 0.9 | 5 | 180.0 | 199 |
| 529 | Origin 135c | Flood | D | Quantum Drive | 0.9 | 5 | 180.0 | 188 |
| 530 | Origin 135c | LightFire | C | Quantum Drive | 0.9 | 5 | 180.0 | 239 |
| 531 | Origin 135c | Hyperion | B | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 532 | Origin 135c | Atlas | A | Quantum Drive | 0.9 | 5 | 180.0 | 259 |
| 533 | Origin 135c | FoxFire | B | Quantum Drive | 0.9 | 5 | 180.0 | 263 |
| 534 | Origin 135c | Burst | B | Quantum Drive | 0.9 | 5 | 180.0 | 230 |
| 535 | Origin 135c | Beacon | C | Quantum Drive | 0.9 | 5 | 180.0 | 161 |
| 536 | Origin 135c | Colossus | B | Quantum Drive | 0.9 | 5 | 180.0 | 241 |
| 537 | Origin 135c | VK-00 | A | Quantum Drive | 0.9 | 5 | 180.0 | 210 |
| 538 | Origin 135c | Vulcan | D | Quantum Drive | 0.9 | 5 | 180.0 | 197 |
| 539 | Origin 135c | Wayfare | D | Quantum Drive | 0.9 | 5 | 180.0 | 170 |
| 540 | Origin 135c | Expedition ★ | C | Quantum Drive | 0.9 | 5 | 180.0 | 189 |
| 541 | Origin 135c | Rush | C | Quantum Drive | 0.9 | 5 | 180.0 | 209 |
| 542 | Origin 315p | Goliath ★ | C | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 543 | Origin 315p | Siren | B | Quantum Drive | 0.9 | 5 | 180.0 | 178 |
| 544 | Origin 315p | Voyage | B | Quantum Drive | 0.9 | 5 | 180.0 | 208 |
| 545 | Origin 315p | Eos | C | Quantum Drive | 0.9 | 5 | 180.0 | 199 |
| 546 | Origin 315p | Flood | D | Quantum Drive | 0.9 | 5 | 180.0 | 188 |
| 547 | Origin 315p | LightFire | C | Quantum Drive | 0.9 | 5 | 180.0 | 239 |
| 548 | Origin 315p | Hyperion | B | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 549 | Origin 315p | Atlas | A | Quantum Drive | 0.9 | 5 | 180.0 | 259 |
| 550 | Origin 315p | FoxFire | B | Quantum Drive | 0.9 | 5 | 180.0 | 263 |
| 551 | Origin 315p | Burst | B | Quantum Drive | 0.9 | 5 | 180.0 | 230 |
| 552 | Origin 315p | Beacon | C | Quantum Drive | 0.9 | 5 | 180.0 | 161 |
| 553 | Origin 315p | Colossus | B | Quantum Drive | 0.9 | 5 | 180.0 | 241 |
| 554 | Origin 315p | VK-00 | A | Quantum Drive | 0.9 | 5 | 180.0 | 210 |
| 555 | Origin 315p | Vulcan | D | Quantum Drive | 0.9 | 5 | 180.0 | 197 |
| 556 | Origin 315p | Wayfare | D | Quantum Drive | 0.9 | 5 | 180.0 | 170 |
| 557 | Origin 315p | Expedition | C | Quantum Drive | 0.9 | 5 | 180.0 | 189 |
| 558 | Origin 315p | Rush | C | Quantum Drive | 0.9 | 5 | 180.0 | 209 |
| 559 | RSI Aurora Mk II | Goliath | C | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 560 | RSI Aurora Mk II | Siren | B | Quantum Drive | 0.9 | 5 | 180.0 | 178 |
| 561 | RSI Aurora Mk II | Voyage | B | Quantum Drive | 0.9 | 5 | 180.0 | 208 |
| 562 | RSI Aurora Mk II | Eos ★ | C | Quantum Drive | 0.9 | 5 | 180.0 | 199 |
| 563 | RSI Aurora Mk II | Flood | D | Quantum Drive | 0.9 | 5 | 180.0 | 188 |
| 564 | RSI Aurora Mk II | LightFire | C | Quantum Drive | 0.9 | 5 | 180.0 | 239 |
| 565 | RSI Aurora Mk II | Hyperion | B | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 566 | RSI Aurora Mk II | Atlas | A | Quantum Drive | 0.9 | 5 | 180.0 | 259 |
| 567 | RSI Aurora Mk II | FoxFire | B | Quantum Drive | 0.9 | 5 | 180.0 | 263 |
| 568 | RSI Aurora Mk II | Burst | B | Quantum Drive | 0.9 | 5 | 180.0 | 230 |
| 569 | RSI Aurora Mk II | Beacon | C | Quantum Drive | 0.9 | 5 | 180.0 | 161 |
| 570 | RSI Aurora Mk II | Colossus | B | Quantum Drive | 0.9 | 5 | 180.0 | 241 |
| 571 | RSI Aurora Mk II | VK-00 | A | Quantum Drive | 0.9 | 5 | 180.0 | 210 |
| 572 | RSI Aurora Mk II | Vulcan | D | Quantum Drive | 0.9 | 5 | 180.0 | 197 |
| 573 | RSI Aurora Mk II | Wayfare | D | Quantum Drive | 0.9 | 5 | 180.0 | 170 |
| 574 | RSI Aurora Mk II | Expedition | C | Quantum Drive | 0.9 | 5 | 180.0 | 189 |
| 575 | RSI Aurora Mk II | Rush | C | Quantum Drive | 0.9 | 5 | 180.0 | 209 |
| 576 | RSI Mantis | Goliath | C | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 577 | RSI Mantis | Siren | B | Quantum Drive | 0.9 | 5 | 180.0 | 178 |
| 578 | RSI Mantis | Voyage | B | Quantum Drive | 0.9 | 5 | 180.0 | 208 |
| 579 | RSI Mantis | Eos | C | Quantum Drive | 0.9 | 5 | 180.0 | 199 |
| 580 | RSI Mantis | Flood | D | Quantum Drive | 0.9 | 5 | 180.0 | 188 |
| 581 | RSI Mantis | LightFire | C | Quantum Drive | 0.9 | 5 | 180.0 | 239 |
| 582 | RSI Mantis | Hyperion | B | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 583 | RSI Mantis | Atlas | A | Quantum Drive | 0.9 | 5 | 180.0 | 259 |
| 584 | RSI Mantis | FoxFire | B | Quantum Drive | 0.9 | 5 | 180.0 | 263 |
| 585 | RSI Mantis | Burst | B | Quantum Drive | 0.9 | 5 | 180.0 | 230 |
| 586 | RSI Mantis | Beacon ★ | C | Quantum Drive | 0.9 | 5 | 180.0 | 161 |
| 587 | RSI Mantis | Colossus | B | Quantum Drive | 0.9 | 5 | 180.0 | 241 |
| 588 | RSI Mantis | VK-00 | A | Quantum Drive | 0.9 | 5 | 180.0 | 210 |
| 589 | RSI Mantis | Vulcan | D | Quantum Drive | 0.9 | 5 | 180.0 | 197 |
| 590 | RSI Mantis | Wayfare | D | Quantum Drive | 0.9 | 5 | 180.0 | 170 |
| 591 | RSI Mantis | Expedition | C | Quantum Drive | 0.9 | 5 | 180.0 | 189 |
| 592 | RSI Mantis | Rush | C | Quantum Drive | 0.9 | 5 | 180.0 | 209 |
| 593 | RSI Meteor | Goliath | C | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 594 | RSI Meteor | Siren | B | Quantum Drive | 0.9 | 5 | 180.0 | 178 |
| 595 | RSI Meteor | Voyage | B | Quantum Drive | 0.9 | 5 | 180.0 | 208 |
| 596 | RSI Meteor | Eos | C | Quantum Drive | 0.9 | 5 | 180.0 | 199 |
| 597 | RSI Meteor | Flood | D | Quantum Drive | 0.9 | 5 | 180.0 | 188 |
| 598 | RSI Meteor | LightFire | C | Quantum Drive | 0.9 | 5 | 180.0 | 239 |
| 599 | RSI Meteor | Hyperion | B | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 600 | RSI Meteor | Atlas | A | Quantum Drive | 0.9 | 5 | 180.0 | 259 |
| 601 | RSI Meteor | FoxFire | B | Quantum Drive | 0.9 | 5 | 180.0 | 263 |
| 602 | RSI Meteor | Burst | B | Quantum Drive | 0.9 | 5 | 180.0 | 230 |
| 603 | RSI Meteor | Beacon ★ | C | Quantum Drive | 0.9 | 5 | 180.0 | 161 |
| 604 | RSI Meteor | Colossus | B | Quantum Drive | 0.9 | 5 | 180.0 | 241 |
| 605 | RSI Meteor | VK-00 | A | Quantum Drive | 0.9 | 5 | 180.0 | 210 |
| 606 | RSI Meteor | Vulcan | D | Quantum Drive | 0.9 | 5 | 180.0 | 197 |
| 607 | RSI Meteor | Wayfare | D | Quantum Drive | 0.9 | 5 | 180.0 | 170 |
| 608 | RSI Meteor | Expedition | C | Quantum Drive | 0.9 | 5 | 180.0 | 189 |
| 609 | RSI Meteor | Rush | C | Quantum Drive | 0.9 | 5 | 180.0 | 209 |
| 610 | RSI Scorpius | Goliath | C | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 611 | RSI Scorpius | Siren | B | Quantum Drive | 0.9 | 5 | 180.0 | 178 |
| 612 | RSI Scorpius | Voyage | B | Quantum Drive | 0.9 | 5 | 180.0 | 208 |
| 613 | RSI Scorpius | Eos ★ | C | Quantum Drive | 0.9 | 5 | 180.0 | 199 |
| 614 | RSI Scorpius | Flood | D | Quantum Drive | 0.9 | 5 | 180.0 | 188 |
| 615 | RSI Scorpius | LightFire | C | Quantum Drive | 0.9 | 5 | 180.0 | 239 |
| 616 | RSI Scorpius | Hyperion | B | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 617 | RSI Scorpius | Atlas | A | Quantum Drive | 0.9 | 5 | 180.0 | 259 |
| 618 | RSI Scorpius | FoxFire | B | Quantum Drive | 0.9 | 5 | 180.0 | 263 |
| 619 | RSI Scorpius | Burst | B | Quantum Drive | 0.9 | 5 | 180.0 | 230 |
| 620 | RSI Scorpius | Beacon | C | Quantum Drive | 0.9 | 5 | 180.0 | 161 |
| 621 | RSI Scorpius | Colossus | B | Quantum Drive | 0.9 | 5 | 180.0 | 241 |
| 622 | RSI Scorpius | VK-00 | A | Quantum Drive | 0.9 | 5 | 180.0 | 210 |
| 623 | RSI Scorpius | Vulcan | D | Quantum Drive | 0.9 | 5 | 180.0 | 197 |
| 624 | RSI Scorpius | Wayfare | D | Quantum Drive | 0.9 | 5 | 180.0 | 170 |
| 625 | RSI Scorpius | Expedition | C | Quantum Drive | 0.9 | 5 | 180.0 | 189 |
| 626 | RSI Scorpius | Rush | C | Quantum Drive | 0.9 | 5 | 180.0 | 209 |
| 627 | RSI Scorpius Antares | Goliath | C | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 628 | RSI Scorpius Antares | Siren | B | Quantum Drive | 0.9 | 5 | 180.0 | 178 |
| 629 | RSI Scorpius Antares | Voyage | B | Quantum Drive | 0.9 | 5 | 180.0 | 208 |
| 630 | RSI Scorpius Antares | Eos ★ | C | Quantum Drive | 0.9 | 5 | 180.0 | 199 |
| 631 | RSI Scorpius Antares | Flood | D | Quantum Drive | 0.9 | 5 | 180.0 | 188 |
| 632 | RSI Scorpius Antares | LightFire | C | Quantum Drive | 0.9 | 5 | 180.0 | 239 |
| 633 | RSI Scorpius Antares | Hyperion | B | Quantum Drive | 0.9 | 5 | 180.0 | 219 |
| 634 | RSI Scorpius Antares | Atlas | A | Quantum Drive | 0.9 | 5 | 180.0 | 259 |
| 635 | RSI Scorpius Antares | FoxFire | B | Quantum Drive | 0.9 | 5 | 180.0 | 263 |
| 636 | RSI Scorpius Antares | Burst | B | Quantum Drive | 0.9 | 5 | 180.0 | 230 |
| 637 | RSI Scorpius Antares | Beacon | C | Quantum Drive | 0.9 | 5 | 180.0 | 161 |
| 638 | RSI Scorpius Antares | Colossus | B | Quantum Drive | 0.9 | 5 | 180.0 | 241 |
| 639 | RSI Scorpius Antares | VK-00 | A | Quantum Drive | 0.9 | 5 | 180.0 | 210 |
| 640 | RSI Scorpius Antares | Vulcan | D | Quantum Drive | 0.9 | 5 | 180.0 | 197 |
| 641 | RSI Scorpius Antares | Wayfare | D | Quantum Drive | 0.9 | 5 | 180.0 | 170 |
| 642 | RSI Scorpius Antares | Expedition | C | Quantum Drive | 0.9 | 5 | 180.0 | 189 |
| 643 | RSI Scorpius Antares | Rush | C | Quantum Drive | 0.9 | 5 | 180.0 | 209 |
| 644 | C.O. Mustang Beta | Spectre | A | Quantum Drive | 0.7 | 4 | 175.0 | 218 |
| 645 | C.O. Mustang Beta | Zephyr | B | Quantum Drive | 0.7 | 4 | 175.0 | 184 |
| 646 | C.O. Mustang Beta | Drift | C | Quantum Drive | 0.7 | 4 | 175.0 | 167 |
| 647 | Drake Buccaneer | Spectre | A | Quantum Drive | 0.7 | 4 | 175.0 | 218 |
| 648 | Drake Buccaneer | Zephyr | B | Quantum Drive | 0.7 | 4 | 175.0 | 184 |
| 649 | Drake Buccaneer | Drift | C | Quantum Drive | 0.7 | 4 | 175.0 | 167 |
| 650 | MISC Reliant Kore | Spectre | A | Quantum Drive | 0.7 | 4 | 175.0 | 218 |
| 651 | MISC Reliant Kore | Zephyr | B | Quantum Drive | 0.7 | 4 | 175.0 | 184 |
| 652 | MISC Reliant Kore | Drift | C | Quantum Drive | 0.7 | 4 | 175.0 | 167 |
| 653 | MISC Reliant Mako | Spectre | A | Quantum Drive | 0.7 | 4 | 175.0 | 218 |
| 654 | MISC Reliant Mako | Zephyr | B | Quantum Drive | 0.7 | 4 | 175.0 | 184 |
| 655 | MISC Reliant Mako | Drift ★ | C | Quantum Drive | 0.7 | 4 | 175.0 | 167 |
| 656 | MISC Reliant Tana | Spectre | A | Quantum Drive | 0.7 | 4 | 175.0 | 218 |
| 657 | MISC Reliant Tana | Zephyr | B | Quantum Drive | 0.7 | 4 | 175.0 | 184 |
| 658 | MISC Reliant Tana | Drift | C | Quantum Drive | 0.7 | 4 | 175.0 | 167 |
| 659 | Origin 300i | Spectre | A | Quantum Drive | 0.7 | 4 | 175.0 | 218 |
| 660 | Origin 300i | Zephyr | B | Quantum Drive | 0.7 | 4 | 175.0 | 184 |
| 661 | Origin 300i | Drift | C | Quantum Drive | 0.7 | 4 | 175.0 | 167 |
| 662 | Origin 325a | Spectre | A | Quantum Drive | 0.7 | 4 | 175.0 | 218 |
| 663 | Origin 325a | Zephyr | B | Quantum Drive | 0.7 | 4 | 175.0 | 184 |
| 664 | Origin 325a | Drift | C | Quantum Drive | 0.7 | 4 | 175.0 | 167 |
| 665 | MISC Reliant Sen | Goliath ★ | C | Quantum Drive | 0.8 | 5 | 160.0 | 219 |
| 666 | MISC Reliant Sen | Siren | B | Quantum Drive | 0.8 | 5 | 160.0 | 178 |
| 667 | MISC Reliant Sen | Voyage | B | Quantum Drive | 0.8 | 5 | 160.0 | 208 |
| 668 | MISC Reliant Sen | Eos | C | Quantum Drive | 0.8 | 5 | 160.0 | 199 |
| 669 | MISC Reliant Sen | Flood | D | Quantum Drive | 0.8 | 5 | 160.0 | 188 |
| 670 | MISC Reliant Sen | LightFire | C | Quantum Drive | 0.8 | 5 | 160.0 | 239 |
| 671 | MISC Reliant Sen | Hyperion | B | Quantum Drive | 0.8 | 5 | 160.0 | 219 |
| 672 | MISC Reliant Sen | Atlas | A | Quantum Drive | 0.8 | 5 | 160.0 | 259 |
| 673 | MISC Reliant Sen | FoxFire | B | Quantum Drive | 0.8 | 5 | 160.0 | 263 |
| 674 | MISC Reliant Sen | Burst | B | Quantum Drive | 0.8 | 5 | 160.0 | 230 |
| 675 | MISC Reliant Sen | Beacon | C | Quantum Drive | 0.8 | 5 | 160.0 | 161 |
| 676 | MISC Reliant Sen | Colossus | B | Quantum Drive | 0.8 | 5 | 160.0 | 241 |
| 677 | MISC Reliant Sen | VK-00 | A | Quantum Drive | 0.8 | 5 | 160.0 | 210 |
| 678 | MISC Reliant Sen | Vulcan | D | Quantum Drive | 0.8 | 5 | 160.0 | 197 |
| 679 | MISC Reliant Sen | Wayfare | D | Quantum Drive | 0.8 | 5 | 160.0 | 170 |
| 680 | MISC Reliant Sen | Expedition | C | Quantum Drive | 0.8 | 5 | 160.0 | 189 |
| 681 | MISC Reliant Sen | Rush | C | Quantum Drive | 0.8 | 5 | 160.0 | 209 |
| 682 | Aegis Avenger Stalker | Spectre | A | Quantum Drive | 0.6 | 4 | 150.0 | 218 |
| 683 | Aegis Avenger Stalker | Zephyr | B | Quantum Drive | 0.6 | 4 | 150.0 | 184 |
| 684 | Aegis Avenger Stalker | Drift | C | Quantum Drive | 0.6 | 4 | 150.0 | 167 |
| 685 | Aegis Avenger Titan | Spectre | A | Quantum Drive | 0.6 | 4 | 150.0 | 218 |
| 686 | Aegis Avenger Titan | Zephyr | B | Quantum Drive | 0.6 | 4 | 150.0 | 184 |
| 687 | Aegis Avenger Titan | Drift | C | Quantum Drive | 0.6 | 4 | 150.0 | 167 |
| 688 | Aegis Avenger Titan Renegade | Spectre | A | Quantum Drive | 0.6 | 4 | 150.0 | 218 |
| 689 | Aegis Avenger Titan Renegade | Zephyr | B | Quantum Drive | 0.6 | 4 | 150.0 | 184 |
| 690 | Aegis Avenger Titan Renegade | Drift | C | Quantum Drive | 0.6 | 4 | 150.0 | 167 |
| 691 | Aegis Avenger Warlock | Spectre | A | Quantum Drive | 0.6 | 4 | 150.0 | 218 |
| 692 | Aegis Avenger Warlock | Zephyr | B | Quantum Drive | 0.6 | 4 | 150.0 | 184 |
| 693 | Aegis Avenger Warlock | Drift | C | Quantum Drive | 0.6 | 4 | 150.0 | 167 |
| 694 | Aegis Gladius | Spectre | A | Quantum Drive | 0.6 | 4 | 150.0 | 218 |
| 695 | Aegis Gladius | Zephyr | B | Quantum Drive | 0.6 | 4 | 150.0 | 184 |
| 696 | Aegis Gladius | Drift | C | Quantum Drive | 0.6 | 4 | 150.0 | 167 |
| 697 | Aegis Gladius Valiant | Spectre | A | Quantum Drive | 0.6 | 4 | 150.0 | 218 |
| 698 | Aegis Gladius Valiant | Zephyr | B | Quantum Drive | 0.6 | 4 | 150.0 | 184 |
| 699 | Aegis Gladius Valiant | Drift | C | Quantum Drive | 0.6 | 4 | 150.0 | 167 |
| 700 | Anvil Arrow | Spectre | A | Quantum Drive | 0.6 | 4 | 150.0 | 218 |
| 701 | Anvil Arrow | Zephyr | B | Quantum Drive | 0.6 | 4 | 150.0 | 184 |
| 702 | Anvil Arrow | Drift | C | Quantum Drive | 0.6 | 4 | 150.0 | 167 |
| 703 | Anvil Hawk | Spectre | A | Quantum Drive | 0.6 | 4 | 150.0 | 218 |
| 704 | Anvil Hawk | Zephyr | B | Quantum Drive | 0.6 | 4 | 150.0 | 184 |
| 705 | Anvil Hawk | Drift | C | Quantum Drive | 0.6 | 4 | 150.0 | 167 |
| 706 | Aopoa Khartu-al | Spectre | A | Quantum Drive | 0.6 | 4 | 150.0 | 218 |
| 707 | Aopoa Khartu-al | Zephyr | B | Quantum Drive | 0.6 | 4 | 150.0 | 184 |
| 708 | Aopoa Khartu-al | Drift | C | Quantum Drive | 0.6 | 4 | 150.0 | 167 |
| 709 | C.O. Mustang Alpha | Spectre | A | Quantum Drive | 0.6 | 4 | 150.0 | 218 |
| 710 | C.O. Mustang Alpha | Zephyr | B | Quantum Drive | 0.6 | 4 | 150.0 | 184 |
| 711 | C.O. Mustang Alpha | Drift | C | Quantum Drive | 0.6 | 4 | 150.0 | 167 |
| 712 | C.O. Mustang Delta | Spectre | A | Quantum Drive | 0.6 | 4 | 150.0 | 218 |
| 713 | C.O. Mustang Delta | Zephyr | B | Quantum Drive | 0.6 | 4 | 150.0 | 184 |
| 714 | C.O. Mustang Delta | Drift | C | Quantum Drive | 0.6 | 4 | 150.0 | 167 |
| 715 | C.O. Mustang Gamma | Spectre | A | Quantum Drive | 0.6 | 4 | 150.0 | 218 |
| 716 | C.O. Mustang Gamma | Zephyr | B | Quantum Drive | 0.6 | 4 | 150.0 | 184 |
| 717 | C.O. Mustang Gamma | Drift | C | Quantum Drive | 0.6 | 4 | 150.0 | 167 |
| 718 | Esperia Blade | Spectre | A | Quantum Drive | 0.6 | 4 | 150.0 | 218 |
| 719 | Esperia Blade | Zephyr | B | Quantum Drive | 0.6 | 4 | 150.0 | 184 |
| 720 | Esperia Blade | Drift | C | Quantum Drive | 0.6 | 4 | 150.0 | 167 |
| 721 | Esperia Talon | Spectre | A | Quantum Drive | 0.6 | 4 | 150.0 | 218 |
| 722 | Esperia Talon | Zephyr | B | Quantum Drive | 0.6 | 4 | 150.0 | 184 |
| 723 | Esperia Talon | Drift ★ | C | Quantum Drive | 0.6 | 4 | 150.0 | 167 |
| 724 | Esperia Talon Shrike | Spectre | A | Quantum Drive | 0.6 | 4 | 150.0 | 218 |
| 725 | Esperia Talon Shrike | Zephyr | B | Quantum Drive | 0.6 | 4 | 150.0 | 184 |
| 726 | Esperia Talon Shrike | Drift ★ | C | Quantum Drive | 0.6 | 4 | 150.0 | 167 |
| 727 | Grey's Basher | Spectre | A | Quantum Drive | 0.6 | 4 | 150.0 | 218 |
| 728 | Grey's Basher | Zephyr | B | Quantum Drive | 0.6 | 4 | 150.0 | 184 |
| 729 | Grey's Basher | Drift | C | Quantum Drive | 0.6 | 4 | 150.0 | 167 |
| 730 | Mirai Razor | Spectre | A | Quantum Drive | 0.6 | 4 | 150.0 | 218 |
| 731 | Mirai Razor | Zephyr | B | Quantum Drive | 0.6 | 4 | 150.0 | 184 |
| 732 | Mirai Razor | Drift | C | Quantum Drive | 0.6 | 4 | 150.0 | 167 |
| 733 | Mirai Razor EX | Spectre | A | Quantum Drive | 0.6 | 4 | 150.0 | 218 |
| 734 | Mirai Razor EX | Zephyr | B | Quantum Drive | 0.6 | 4 | 150.0 | 184 |
| 735 | Mirai Razor EX | Drift | C | Quantum Drive | 0.6 | 4 | 150.0 | 167 |
| 736 | Mirai Razor LX | Spectre | A | Quantum Drive | 0.6 | 4 | 150.0 | 218 |
| 737 | Mirai Razor LX | Zephyr | B | Quantum Drive | 0.6 | 4 | 150.0 | 184 |
| 738 | Mirai Razor LX | Drift | C | Quantum Drive | 0.6 | 4 | 150.0 | 167 |
| 739 | Origin 350r | Spectre | A | Quantum Drive | 0.6 | 4 | 150.0 | 218 |
| 740 | Origin 350r | Zephyr | B | Quantum Drive | 0.6 | 4 | 150.0 | 184 |
| 741 | Origin 350r | Drift | C | Quantum Drive | 0.6 | 4 | 150.0 | 167 |
| 742 | Origin M50 Interceptor | Spectre | A | Quantum Drive | 0.6 | 4 | 150.0 | 218 |
| 743 | Origin M50 Interceptor | Zephyr | B | Quantum Drive | 0.6 | 4 | 150.0 | 184 |
| 744 | Origin M50 Interceptor | Drift | C | Quantum Drive | 0.6 | 4 | 150.0 | 167 |
| 745 | C.O. Mustang Beta | Goliath | C | Quantum Drive | 0.7 | 5 | 140.0 | 219 |
| 746 | C.O. Mustang Beta | Siren | B | Quantum Drive | 0.7 | 5 | 140.0 | 178 |
| 747 | C.O. Mustang Beta | Voyage | B | Quantum Drive | 0.7 | 5 | 140.0 | 208 |
| 748 | C.O. Mustang Beta | Eos | C | Quantum Drive | 0.7 | 5 | 140.0 | 199 |
| 749 | C.O. Mustang Beta | Flood | D | Quantum Drive | 0.7 | 5 | 140.0 | 188 |
| 750 | C.O. Mustang Beta | LightFire | C | Quantum Drive | 0.7 | 5 | 140.0 | 239 |
| 751 | C.O. Mustang Beta | Hyperion | B | Quantum Drive | 0.7 | 5 | 140.0 | 219 |
| 752 | C.O. Mustang Beta | Atlas | A | Quantum Drive | 0.7 | 5 | 140.0 | 259 |
| 753 | C.O. Mustang Beta | FoxFire | B | Quantum Drive | 0.7 | 5 | 140.0 | 263 |
| 754 | C.O. Mustang Beta | Burst | B | Quantum Drive | 0.7 | 5 | 140.0 | 230 |
| 755 | C.O. Mustang Beta | Beacon | C | Quantum Drive | 0.7 | 5 | 140.0 | 161 |
| 756 | C.O. Mustang Beta | Colossus | B | Quantum Drive | 0.7 | 5 | 140.0 | 241 |
| 757 | C.O. Mustang Beta | VK-00 | A | Quantum Drive | 0.7 | 5 | 140.0 | 210 |
| 758 | C.O. Mustang Beta | Vulcan | D | Quantum Drive | 0.7 | 5 | 140.0 | 197 |
| 759 | C.O. Mustang Beta | Wayfare | D | Quantum Drive | 0.7 | 5 | 140.0 | 170 |
| 760 | C.O. Mustang Beta | Expedition | C | Quantum Drive | 0.7 | 5 | 140.0 | 189 |
| 761 | C.O. Mustang Beta | Rush ★ | C | Quantum Drive | 0.7 | 5 | 140.0 | 209 |
| 762 | Drake Buccaneer | Goliath | C | Quantum Drive | 0.7 | 5 | 140.0 | 219 |
| 763 | Drake Buccaneer | Siren | B | Quantum Drive | 0.7 | 5 | 140.0 | 178 |
| 764 | Drake Buccaneer | Voyage | B | Quantum Drive | 0.7 | 5 | 140.0 | 208 |
| 765 | Drake Buccaneer | Eos | C | Quantum Drive | 0.7 | 5 | 140.0 | 199 |
| 766 | Drake Buccaneer | Flood | D | Quantum Drive | 0.7 | 5 | 140.0 | 188 |
| 767 | Drake Buccaneer | LightFire | C | Quantum Drive | 0.7 | 5 | 140.0 | 239 |
| 768 | Drake Buccaneer | Hyperion | B | Quantum Drive | 0.7 | 5 | 140.0 | 219 |
| 769 | Drake Buccaneer | Atlas | A | Quantum Drive | 0.7 | 5 | 140.0 | 259 |
| 770 | Drake Buccaneer | FoxFire | B | Quantum Drive | 0.7 | 5 | 140.0 | 263 |
| 771 | Drake Buccaneer | Burst | B | Quantum Drive | 0.7 | 5 | 140.0 | 230 |
| 772 | Drake Buccaneer | Beacon | C | Quantum Drive | 0.7 | 5 | 140.0 | 161 |
| 773 | Drake Buccaneer | Colossus | B | Quantum Drive | 0.7 | 5 | 140.0 | 241 |
| 774 | Drake Buccaneer | VK-00 | A | Quantum Drive | 0.7 | 5 | 140.0 | 210 |
| 775 | Drake Buccaneer | Vulcan | D | Quantum Drive | 0.7 | 5 | 140.0 | 197 |
| 776 | Drake Buccaneer | Wayfare | D | Quantum Drive | 0.7 | 5 | 140.0 | 170 |
| 777 | Drake Buccaneer | Expedition | C | Quantum Drive | 0.7 | 5 | 140.0 | 189 |
| 778 | Drake Buccaneer | Rush ★ | C | Quantum Drive | 0.7 | 5 | 140.0 | 209 |
| 779 | MISC Reliant Kore | Goliath | C | Quantum Drive | 0.7 | 5 | 140.0 | 219 |
| 780 | MISC Reliant Kore | Siren | B | Quantum Drive | 0.7 | 5 | 140.0 | 178 |
| 781 | MISC Reliant Kore | Voyage | B | Quantum Drive | 0.7 | 5 | 140.0 | 208 |
| 782 | MISC Reliant Kore | Eos | C | Quantum Drive | 0.7 | 5 | 140.0 | 199 |
| 783 | MISC Reliant Kore | Flood | D | Quantum Drive | 0.7 | 5 | 140.0 | 188 |
| 784 | MISC Reliant Kore | LightFire | C | Quantum Drive | 0.7 | 5 | 140.0 | 239 |
| 785 | MISC Reliant Kore | Hyperion | B | Quantum Drive | 0.7 | 5 | 140.0 | 219 |
| 786 | MISC Reliant Kore | Atlas | A | Quantum Drive | 0.7 | 5 | 140.0 | 259 |
| 787 | MISC Reliant Kore | FoxFire | B | Quantum Drive | 0.7 | 5 | 140.0 | 263 |
| 788 | MISC Reliant Kore | Burst | B | Quantum Drive | 0.7 | 5 | 140.0 | 230 |
| 789 | MISC Reliant Kore | Beacon | C | Quantum Drive | 0.7 | 5 | 140.0 | 161 |
| 790 | MISC Reliant Kore | Colossus | B | Quantum Drive | 0.7 | 5 | 140.0 | 241 |
| 791 | MISC Reliant Kore | VK-00 | A | Quantum Drive | 0.7 | 5 | 140.0 | 210 |
| 792 | MISC Reliant Kore | Vulcan | D | Quantum Drive | 0.7 | 5 | 140.0 | 197 |
| 793 | MISC Reliant Kore | Wayfare | D | Quantum Drive | 0.7 | 5 | 140.0 | 170 |
| 794 | MISC Reliant Kore | Expedition | C | Quantum Drive | 0.7 | 5 | 140.0 | 189 |
| 795 | MISC Reliant Kore | Rush ★ | C | Quantum Drive | 0.7 | 5 | 140.0 | 209 |
| 796 | MISC Reliant Mako | Goliath | C | Quantum Drive | 0.7 | 5 | 140.0 | 219 |
| 797 | MISC Reliant Mako | Siren | B | Quantum Drive | 0.7 | 5 | 140.0 | 178 |
| 798 | MISC Reliant Mako | Voyage | B | Quantum Drive | 0.7 | 5 | 140.0 | 208 |
| 799 | MISC Reliant Mako | Eos | C | Quantum Drive | 0.7 | 5 | 140.0 | 199 |
| 800 | MISC Reliant Mako | Flood | D | Quantum Drive | 0.7 | 5 | 140.0 | 188 |
| 801 | MISC Reliant Mako | LightFire | C | Quantum Drive | 0.7 | 5 | 140.0 | 239 |
| 802 | MISC Reliant Mako | Hyperion | B | Quantum Drive | 0.7 | 5 | 140.0 | 219 |
| 803 | MISC Reliant Mako | Atlas | A | Quantum Drive | 0.7 | 5 | 140.0 | 259 |
| 804 | MISC Reliant Mako | FoxFire | B | Quantum Drive | 0.7 | 5 | 140.0 | 263 |
| 805 | MISC Reliant Mako | Burst | B | Quantum Drive | 0.7 | 5 | 140.0 | 230 |
| 806 | MISC Reliant Mako | Beacon | C | Quantum Drive | 0.7 | 5 | 140.0 | 161 |
| 807 | MISC Reliant Mako | Colossus | B | Quantum Drive | 0.7 | 5 | 140.0 | 241 |
| 808 | MISC Reliant Mako | VK-00 | A | Quantum Drive | 0.7 | 5 | 140.0 | 210 |
| 809 | MISC Reliant Mako | Vulcan | D | Quantum Drive | 0.7 | 5 | 140.0 | 197 |
| 810 | MISC Reliant Mako | Wayfare | D | Quantum Drive | 0.7 | 5 | 140.0 | 170 |
| 811 | MISC Reliant Mako | Expedition | C | Quantum Drive | 0.7 | 5 | 140.0 | 189 |
| 812 | MISC Reliant Mako | Rush | C | Quantum Drive | 0.7 | 5 | 140.0 | 209 |
| 813 | MISC Reliant Tana | Goliath | C | Quantum Drive | 0.7 | 5 | 140.0 | 219 |
| 814 | MISC Reliant Tana | Siren | B | Quantum Drive | 0.7 | 5 | 140.0 | 178 |
| 815 | MISC Reliant Tana | Voyage | B | Quantum Drive | 0.7 | 5 | 140.0 | 208 |
| 816 | MISC Reliant Tana | Eos | C | Quantum Drive | 0.7 | 5 | 140.0 | 199 |
| 817 | MISC Reliant Tana | Flood | D | Quantum Drive | 0.7 | 5 | 140.0 | 188 |
| 818 | MISC Reliant Tana | LightFire | C | Quantum Drive | 0.7 | 5 | 140.0 | 239 |
| 819 | MISC Reliant Tana | Hyperion | B | Quantum Drive | 0.7 | 5 | 140.0 | 219 |
| 820 | MISC Reliant Tana | Atlas | A | Quantum Drive | 0.7 | 5 | 140.0 | 259 |
| 821 | MISC Reliant Tana | FoxFire | B | Quantum Drive | 0.7 | 5 | 140.0 | 263 |
| 822 | MISC Reliant Tana | Burst | B | Quantum Drive | 0.7 | 5 | 140.0 | 230 |
| 823 | MISC Reliant Tana | Beacon ★ | C | Quantum Drive | 0.7 | 5 | 140.0 | 161 |
| 824 | MISC Reliant Tana | Colossus | B | Quantum Drive | 0.7 | 5 | 140.0 | 241 |
| 825 | MISC Reliant Tana | VK-00 | A | Quantum Drive | 0.7 | 5 | 140.0 | 210 |
| 826 | MISC Reliant Tana | Vulcan | D | Quantum Drive | 0.7 | 5 | 140.0 | 197 |
| 827 | MISC Reliant Tana | Wayfare | D | Quantum Drive | 0.7 | 5 | 140.0 | 170 |
| 828 | MISC Reliant Tana | Expedition | C | Quantum Drive | 0.7 | 5 | 140.0 | 189 |
| 829 | MISC Reliant Tana | Rush | C | Quantum Drive | 0.7 | 5 | 140.0 | 209 |
| 830 | Origin 300i | Goliath | C | Quantum Drive | 0.7 | 5 | 140.0 | 219 |
| 831 | Origin 300i | Siren | B | Quantum Drive | 0.7 | 5 | 140.0 | 178 |
| 832 | Origin 300i | Voyage | B | Quantum Drive | 0.7 | 5 | 140.0 | 208 |
| 833 | Origin 300i | Eos | C | Quantum Drive | 0.7 | 5 | 140.0 | 199 |
| 834 | Origin 300i | Flood | D | Quantum Drive | 0.7 | 5 | 140.0 | 188 |
| 835 | Origin 300i | LightFire | C | Quantum Drive | 0.7 | 5 | 140.0 | 239 |
| 836 | Origin 300i | Hyperion | B | Quantum Drive | 0.7 | 5 | 140.0 | 219 |
| 837 | Origin 300i | Atlas | A | Quantum Drive | 0.7 | 5 | 140.0 | 259 |
| 838 | Origin 300i | FoxFire | B | Quantum Drive | 0.7 | 5 | 140.0 | 263 |
| 839 | Origin 300i | Burst | B | Quantum Drive | 0.7 | 5 | 140.0 | 230 |
| 840 | Origin 300i | Beacon | C | Quantum Drive | 0.7 | 5 | 140.0 | 161 |
| 841 | Origin 300i | Colossus | B | Quantum Drive | 0.7 | 5 | 140.0 | 241 |
| 842 | Origin 300i | VK-00 | A | Quantum Drive | 0.7 | 5 | 140.0 | 210 |
| 843 | Origin 300i | Vulcan | D | Quantum Drive | 0.7 | 5 | 140.0 | 197 |
| 844 | Origin 300i | Wayfare | D | Quantum Drive | 0.7 | 5 | 140.0 | 170 |
| 845 | Origin 300i | Expedition ★ | C | Quantum Drive | 0.7 | 5 | 140.0 | 189 |
| 846 | Origin 300i | Rush | C | Quantum Drive | 0.7 | 5 | 140.0 | 209 |
| 847 | Origin 325a | Goliath | C | Quantum Drive | 0.7 | 5 | 140.0 | 219 |
| 848 | Origin 325a | Siren | B | Quantum Drive | 0.7 | 5 | 140.0 | 178 |
| 849 | Origin 325a | Voyage | B | Quantum Drive | 0.7 | 5 | 140.0 | 208 |
| 850 | Origin 325a | Eos | C | Quantum Drive | 0.7 | 5 | 140.0 | 199 |
| 851 | Origin 325a | Flood | D | Quantum Drive | 0.7 | 5 | 140.0 | 188 |
| 852 | Origin 325a | LightFire | C | Quantum Drive | 0.7 | 5 | 140.0 | 239 |
| 853 | Origin 325a | Hyperion | B | Quantum Drive | 0.7 | 5 | 140.0 | 219 |
| 854 | Origin 325a | Atlas | A | Quantum Drive | 0.7 | 5 | 140.0 | 259 |
| 855 | Origin 325a | FoxFire | B | Quantum Drive | 0.7 | 5 | 140.0 | 263 |
| 856 | Origin 325a | Burst | B | Quantum Drive | 0.7 | 5 | 140.0 | 230 |
| 857 | Origin 325a | Beacon ★ | C | Quantum Drive | 0.7 | 5 | 140.0 | 161 |
| 858 | Origin 325a | Colossus | B | Quantum Drive | 0.7 | 5 | 140.0 | 241 |
| 859 | Origin 325a | VK-00 | A | Quantum Drive | 0.7 | 5 | 140.0 | 210 |
| 860 | Origin 325a | Vulcan | D | Quantum Drive | 0.7 | 5 | 140.0 | 197 |
| 861 | Origin 325a | Wayfare | D | Quantum Drive | 0.7 | 5 | 140.0 | 170 |
| 862 | Origin 325a | Expedition | C | Quantum Drive | 0.7 | 5 | 140.0 | 189 |
| 863 | Origin 325a | Rush | C | Quantum Drive | 0.7 | 5 | 140.0 | 209 |
| 864 | Aegis Avenger Stalker | Goliath | C | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 865 | Aegis Avenger Stalker | Siren | B | Quantum Drive | 0.6 | 5 | 120.0 | 178 |
| 866 | Aegis Avenger Stalker | Voyage | B | Quantum Drive | 0.6 | 5 | 120.0 | 208 |
| 867 | Aegis Avenger Stalker | Eos | C | Quantum Drive | 0.6 | 5 | 120.0 | 199 |
| 868 | Aegis Avenger Stalker | Flood | D | Quantum Drive | 0.6 | 5 | 120.0 | 188 |
| 869 | Aegis Avenger Stalker | LightFire | C | Quantum Drive | 0.6 | 5 | 120.0 | 239 |
| 870 | Aegis Avenger Stalker | Hyperion | B | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 871 | Aegis Avenger Stalker | Atlas | A | Quantum Drive | 0.6 | 5 | 120.0 | 259 |
| 872 | Aegis Avenger Stalker | FoxFire | B | Quantum Drive | 0.6 | 5 | 120.0 | 263 |
| 873 | Aegis Avenger Stalker | Burst | B | Quantum Drive | 0.6 | 5 | 120.0 | 230 |
| 874 | Aegis Avenger Stalker | Beacon | C | Quantum Drive | 0.6 | 5 | 120.0 | 161 |
| 875 | Aegis Avenger Stalker | Colossus | B | Quantum Drive | 0.6 | 5 | 120.0 | 241 |
| 876 | Aegis Avenger Stalker | VK-00 | A | Quantum Drive | 0.6 | 5 | 120.0 | 210 |
| 877 | Aegis Avenger Stalker | Vulcan | D | Quantum Drive | 0.6 | 5 | 120.0 | 197 |
| 878 | Aegis Avenger Stalker | Wayfare | D | Quantum Drive | 0.6 | 5 | 120.0 | 170 |
| 879 | Aegis Avenger Stalker | Expedition ★ | C | Quantum Drive | 0.6 | 5 | 120.0 | 189 |
| 880 | Aegis Avenger Stalker | Rush | C | Quantum Drive | 0.6 | 5 | 120.0 | 209 |
| 881 | Aegis Avenger Titan | Goliath | C | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 882 | Aegis Avenger Titan | Siren | B | Quantum Drive | 0.6 | 5 | 120.0 | 178 |
| 883 | Aegis Avenger Titan | Voyage | B | Quantum Drive | 0.6 | 5 | 120.0 | 208 |
| 884 | Aegis Avenger Titan | Eos | C | Quantum Drive | 0.6 | 5 | 120.0 | 199 |
| 885 | Aegis Avenger Titan | Flood | D | Quantum Drive | 0.6 | 5 | 120.0 | 188 |
| 886 | Aegis Avenger Titan | LightFire | C | Quantum Drive | 0.6 | 5 | 120.0 | 239 |
| 887 | Aegis Avenger Titan | Hyperion | B | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 888 | Aegis Avenger Titan | Atlas | A | Quantum Drive | 0.6 | 5 | 120.0 | 259 |
| 889 | Aegis Avenger Titan | FoxFire | B | Quantum Drive | 0.6 | 5 | 120.0 | 263 |
| 890 | Aegis Avenger Titan | Burst | B | Quantum Drive | 0.6 | 5 | 120.0 | 230 |
| 891 | Aegis Avenger Titan | Beacon | C | Quantum Drive | 0.6 | 5 | 120.0 | 161 |
| 892 | Aegis Avenger Titan | Colossus | B | Quantum Drive | 0.6 | 5 | 120.0 | 241 |
| 893 | Aegis Avenger Titan | VK-00 | A | Quantum Drive | 0.6 | 5 | 120.0 | 210 |
| 894 | Aegis Avenger Titan | Vulcan | D | Quantum Drive | 0.6 | 5 | 120.0 | 197 |
| 895 | Aegis Avenger Titan | Wayfare | D | Quantum Drive | 0.6 | 5 | 120.0 | 170 |
| 896 | Aegis Avenger Titan | Expedition ★ | C | Quantum Drive | 0.6 | 5 | 120.0 | 189 |
| 897 | Aegis Avenger Titan | Rush | C | Quantum Drive | 0.6 | 5 | 120.0 | 209 |
| 898 | Aegis Avenger Titan Renegade | Goliath | C | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 899 | Aegis Avenger Titan Renegade | Siren | B | Quantum Drive | 0.6 | 5 | 120.0 | 178 |
| 900 | Aegis Avenger Titan Renegade | Voyage | B | Quantum Drive | 0.6 | 5 | 120.0 | 208 |
| 901 | Aegis Avenger Titan Renegade | Eos | C | Quantum Drive | 0.6 | 5 | 120.0 | 199 |
| 902 | Aegis Avenger Titan Renegade | Flood | D | Quantum Drive | 0.6 | 5 | 120.0 | 188 |
| 903 | Aegis Avenger Titan Renegade | LightFire | C | Quantum Drive | 0.6 | 5 | 120.0 | 239 |
| 904 | Aegis Avenger Titan Renegade | Hyperion | B | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 905 | Aegis Avenger Titan Renegade | Atlas | A | Quantum Drive | 0.6 | 5 | 120.0 | 259 |
| 906 | Aegis Avenger Titan Renegade | FoxFire | B | Quantum Drive | 0.6 | 5 | 120.0 | 263 |
| 907 | Aegis Avenger Titan Renegade | Burst | B | Quantum Drive | 0.6 | 5 | 120.0 | 230 |
| 908 | Aegis Avenger Titan Renegade | Beacon | C | Quantum Drive | 0.6 | 5 | 120.0 | 161 |
| 909 | Aegis Avenger Titan Renegade | Colossus | B | Quantum Drive | 0.6 | 5 | 120.0 | 241 |
| 910 | Aegis Avenger Titan Renegade | VK-00 | A | Quantum Drive | 0.6 | 5 | 120.0 | 210 |
| 911 | Aegis Avenger Titan Renegade | Vulcan | D | Quantum Drive | 0.6 | 5 | 120.0 | 197 |
| 912 | Aegis Avenger Titan Renegade | Wayfare | D | Quantum Drive | 0.6 | 5 | 120.0 | 170 |
| 913 | Aegis Avenger Titan Renegade | Expedition ★ | C | Quantum Drive | 0.6 | 5 | 120.0 | 189 |
| 914 | Aegis Avenger Titan Renegade | Rush | C | Quantum Drive | 0.6 | 5 | 120.0 | 209 |
| 915 | Aegis Avenger Warlock | Goliath | C | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 916 | Aegis Avenger Warlock | Siren | B | Quantum Drive | 0.6 | 5 | 120.0 | 178 |
| 917 | Aegis Avenger Warlock | Voyage | B | Quantum Drive | 0.6 | 5 | 120.0 | 208 |
| 918 | Aegis Avenger Warlock | Eos | C | Quantum Drive | 0.6 | 5 | 120.0 | 199 |
| 919 | Aegis Avenger Warlock | Flood | D | Quantum Drive | 0.6 | 5 | 120.0 | 188 |
| 920 | Aegis Avenger Warlock | LightFire | C | Quantum Drive | 0.6 | 5 | 120.0 | 239 |
| 921 | Aegis Avenger Warlock | Hyperion | B | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 922 | Aegis Avenger Warlock | Atlas | A | Quantum Drive | 0.6 | 5 | 120.0 | 259 |
| 923 | Aegis Avenger Warlock | FoxFire | B | Quantum Drive | 0.6 | 5 | 120.0 | 263 |
| 924 | Aegis Avenger Warlock | Burst | B | Quantum Drive | 0.6 | 5 | 120.0 | 230 |
| 925 | Aegis Avenger Warlock | Beacon | C | Quantum Drive | 0.6 | 5 | 120.0 | 161 |
| 926 | Aegis Avenger Warlock | Colossus | B | Quantum Drive | 0.6 | 5 | 120.0 | 241 |
| 927 | Aegis Avenger Warlock | VK-00 | A | Quantum Drive | 0.6 | 5 | 120.0 | 210 |
| 928 | Aegis Avenger Warlock | Vulcan | D | Quantum Drive | 0.6 | 5 | 120.0 | 197 |
| 929 | Aegis Avenger Warlock | Wayfare | D | Quantum Drive | 0.6 | 5 | 120.0 | 170 |
| 930 | Aegis Avenger Warlock | Expedition ★ | C | Quantum Drive | 0.6 | 5 | 120.0 | 189 |
| 931 | Aegis Avenger Warlock | Rush | C | Quantum Drive | 0.6 | 5 | 120.0 | 209 |
| 932 | Aegis Gladius | Goliath | C | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 933 | Aegis Gladius | Siren | B | Quantum Drive | 0.6 | 5 | 120.0 | 178 |
| 934 | Aegis Gladius | Voyage | B | Quantum Drive | 0.6 | 5 | 120.0 | 208 |
| 935 | Aegis Gladius | Eos | C | Quantum Drive | 0.6 | 5 | 120.0 | 199 |
| 936 | Aegis Gladius | Flood | D | Quantum Drive | 0.6 | 5 | 120.0 | 188 |
| 937 | Aegis Gladius | LightFire | C | Quantum Drive | 0.6 | 5 | 120.0 | 239 |
| 938 | Aegis Gladius | Hyperion | B | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 939 | Aegis Gladius | Atlas | A | Quantum Drive | 0.6 | 5 | 120.0 | 259 |
| 940 | Aegis Gladius | FoxFire | B | Quantum Drive | 0.6 | 5 | 120.0 | 263 |
| 941 | Aegis Gladius | Burst | B | Quantum Drive | 0.6 | 5 | 120.0 | 230 |
| 942 | Aegis Gladius | Beacon ★ | C | Quantum Drive | 0.6 | 5 | 120.0 | 161 |
| 943 | Aegis Gladius | Colossus | B | Quantum Drive | 0.6 | 5 | 120.0 | 241 |
| 944 | Aegis Gladius | VK-00 | A | Quantum Drive | 0.6 | 5 | 120.0 | 210 |
| 945 | Aegis Gladius | Vulcan | D | Quantum Drive | 0.6 | 5 | 120.0 | 197 |
| 946 | Aegis Gladius | Wayfare | D | Quantum Drive | 0.6 | 5 | 120.0 | 170 |
| 947 | Aegis Gladius | Expedition | C | Quantum Drive | 0.6 | 5 | 120.0 | 189 |
| 948 | Aegis Gladius | Rush | C | Quantum Drive | 0.6 | 5 | 120.0 | 209 |
| 949 | Aegis Gladius Valiant | Goliath | C | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 950 | Aegis Gladius Valiant | Siren | B | Quantum Drive | 0.6 | 5 | 120.0 | 178 |
| 951 | Aegis Gladius Valiant | Voyage | B | Quantum Drive | 0.6 | 5 | 120.0 | 208 |
| 952 | Aegis Gladius Valiant | Eos | C | Quantum Drive | 0.6 | 5 | 120.0 | 199 |
| 953 | Aegis Gladius Valiant | Flood | D | Quantum Drive | 0.6 | 5 | 120.0 | 188 |
| 954 | Aegis Gladius Valiant | LightFire | C | Quantum Drive | 0.6 | 5 | 120.0 | 239 |
| 955 | Aegis Gladius Valiant | Hyperion | B | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 956 | Aegis Gladius Valiant | Atlas | A | Quantum Drive | 0.6 | 5 | 120.0 | 259 |
| 957 | Aegis Gladius Valiant | FoxFire | B | Quantum Drive | 0.6 | 5 | 120.0 | 263 |
| 958 | Aegis Gladius Valiant | Burst | B | Quantum Drive | 0.6 | 5 | 120.0 | 230 |
| 959 | Aegis Gladius Valiant | Beacon ★ | C | Quantum Drive | 0.6 | 5 | 120.0 | 161 |
| 960 | Aegis Gladius Valiant | Colossus | B | Quantum Drive | 0.6 | 5 | 120.0 | 241 |
| 961 | Aegis Gladius Valiant | VK-00 | A | Quantum Drive | 0.6 | 5 | 120.0 | 210 |
| 962 | Aegis Gladius Valiant | Vulcan | D | Quantum Drive | 0.6 | 5 | 120.0 | 197 |
| 963 | Aegis Gladius Valiant | Wayfare | D | Quantum Drive | 0.6 | 5 | 120.0 | 170 |
| 964 | Aegis Gladius Valiant | Expedition | C | Quantum Drive | 0.6 | 5 | 120.0 | 189 |
| 965 | Aegis Gladius Valiant | Rush | C | Quantum Drive | 0.6 | 5 | 120.0 | 209 |
| 966 | Anvil Arrow | Goliath | C | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 967 | Anvil Arrow | Siren | B | Quantum Drive | 0.6 | 5 | 120.0 | 178 |
| 968 | Anvil Arrow | Voyage | B | Quantum Drive | 0.6 | 5 | 120.0 | 208 |
| 969 | Anvil Arrow | Eos | C | Quantum Drive | 0.6 | 5 | 120.0 | 199 |
| 970 | Anvil Arrow | Flood | D | Quantum Drive | 0.6 | 5 | 120.0 | 188 |
| 971 | Anvil Arrow | LightFire | C | Quantum Drive | 0.6 | 5 | 120.0 | 239 |
| 972 | Anvil Arrow | Hyperion | B | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 973 | Anvil Arrow | Atlas | A | Quantum Drive | 0.6 | 5 | 120.0 | 259 |
| 974 | Anvil Arrow | FoxFire | B | Quantum Drive | 0.6 | 5 | 120.0 | 263 |
| 975 | Anvil Arrow | Burst | B | Quantum Drive | 0.6 | 5 | 120.0 | 230 |
| 976 | Anvil Arrow | Beacon ★ | C | Quantum Drive | 0.6 | 5 | 120.0 | 161 |
| 977 | Anvil Arrow | Colossus | B | Quantum Drive | 0.6 | 5 | 120.0 | 241 |
| 978 | Anvil Arrow | VK-00 | A | Quantum Drive | 0.6 | 5 | 120.0 | 210 |
| 979 | Anvil Arrow | Vulcan | D | Quantum Drive | 0.6 | 5 | 120.0 | 197 |
| 980 | Anvil Arrow | Wayfare | D | Quantum Drive | 0.6 | 5 | 120.0 | 170 |
| 981 | Anvil Arrow | Expedition | C | Quantum Drive | 0.6 | 5 | 120.0 | 189 |
| 982 | Anvil Arrow | Rush | C | Quantum Drive | 0.6 | 5 | 120.0 | 209 |
| 983 | Anvil Hawk | Goliath | C | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 984 | Anvil Hawk | Siren | B | Quantum Drive | 0.6 | 5 | 120.0 | 178 |
| 985 | Anvil Hawk | Voyage | B | Quantum Drive | 0.6 | 5 | 120.0 | 208 |
| 986 | Anvil Hawk | Eos | C | Quantum Drive | 0.6 | 5 | 120.0 | 199 |
| 987 | Anvil Hawk | Flood | D | Quantum Drive | 0.6 | 5 | 120.0 | 188 |
| 988 | Anvil Hawk | LightFire | C | Quantum Drive | 0.6 | 5 | 120.0 | 239 |
| 989 | Anvil Hawk | Hyperion | B | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 990 | Anvil Hawk | Atlas | A | Quantum Drive | 0.6 | 5 | 120.0 | 259 |
| 991 | Anvil Hawk | FoxFire | B | Quantum Drive | 0.6 | 5 | 120.0 | 263 |
| 992 | Anvil Hawk | Burst | B | Quantum Drive | 0.6 | 5 | 120.0 | 230 |
| 993 | Anvil Hawk | Beacon | C | Quantum Drive | 0.6 | 5 | 120.0 | 161 |
| 994 | Anvil Hawk | Colossus | B | Quantum Drive | 0.6 | 5 | 120.0 | 241 |
| 995 | Anvil Hawk | VK-00 | A | Quantum Drive | 0.6 | 5 | 120.0 | 210 |
| 996 | Anvil Hawk | Vulcan | D | Quantum Drive | 0.6 | 5 | 120.0 | 197 |
| 997 | Anvil Hawk | Wayfare | D | Quantum Drive | 0.6 | 5 | 120.0 | 170 |
| 998 | Anvil Hawk | Expedition | C | Quantum Drive | 0.6 | 5 | 120.0 | 189 |
| 999 | Anvil Hawk | Rush ★ | C | Quantum Drive | 0.6 | 5 | 120.0 | 209 |
| 1000 | Aopoa Khartu-al | Goliath | C | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1001 | Aopoa Khartu-al | Siren | B | Quantum Drive | 0.6 | 5 | 120.0 | 178 |
| 1002 | Aopoa Khartu-al | Voyage | B | Quantum Drive | 0.6 | 5 | 120.0 | 208 |
| 1003 | Aopoa Khartu-al | Eos ★ | C | Quantum Drive | 0.6 | 5 | 120.0 | 199 |
| 1004 | Aopoa Khartu-al | Flood | D | Quantum Drive | 0.6 | 5 | 120.0 | 188 |
| 1005 | Aopoa Khartu-al | LightFire | C | Quantum Drive | 0.6 | 5 | 120.0 | 239 |
| 1006 | Aopoa Khartu-al | Hyperion | B | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1007 | Aopoa Khartu-al | Atlas | A | Quantum Drive | 0.6 | 5 | 120.0 | 259 |
| 1008 | Aopoa Khartu-al | FoxFire | B | Quantum Drive | 0.6 | 5 | 120.0 | 263 |
| 1009 | Aopoa Khartu-al | Burst | B | Quantum Drive | 0.6 | 5 | 120.0 | 230 |
| 1010 | Aopoa Khartu-al | Beacon | C | Quantum Drive | 0.6 | 5 | 120.0 | 161 |
| 1011 | Aopoa Khartu-al | Colossus | B | Quantum Drive | 0.6 | 5 | 120.0 | 241 |
| 1012 | Aopoa Khartu-al | VK-00 | A | Quantum Drive | 0.6 | 5 | 120.0 | 210 |
| 1013 | Aopoa Khartu-al | Vulcan | D | Quantum Drive | 0.6 | 5 | 120.0 | 197 |
| 1014 | Aopoa Khartu-al | Wayfare | D | Quantum Drive | 0.6 | 5 | 120.0 | 170 |
| 1015 | Aopoa Khartu-al | Expedition | C | Quantum Drive | 0.6 | 5 | 120.0 | 189 |
| 1016 | Aopoa Khartu-al | Rush | C | Quantum Drive | 0.6 | 5 | 120.0 | 209 |
| 1017 | C.O. Mustang Alpha | Goliath | C | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1018 | C.O. Mustang Alpha | Siren | B | Quantum Drive | 0.6 | 5 | 120.0 | 178 |
| 1019 | C.O. Mustang Alpha | Voyage | B | Quantum Drive | 0.6 | 5 | 120.0 | 208 |
| 1020 | C.O. Mustang Alpha | Eos | C | Quantum Drive | 0.6 | 5 | 120.0 | 199 |
| 1021 | C.O. Mustang Alpha | Flood | D | Quantum Drive | 0.6 | 5 | 120.0 | 188 |
| 1022 | C.O. Mustang Alpha | LightFire | C | Quantum Drive | 0.6 | 5 | 120.0 | 239 |
| 1023 | C.O. Mustang Alpha | Hyperion | B | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1024 | C.O. Mustang Alpha | Atlas | A | Quantum Drive | 0.6 | 5 | 120.0 | 259 |
| 1025 | C.O. Mustang Alpha | FoxFire | B | Quantum Drive | 0.6 | 5 | 120.0 | 263 |
| 1026 | C.O. Mustang Alpha | Burst | B | Quantum Drive | 0.6 | 5 | 120.0 | 230 |
| 1027 | C.O. Mustang Alpha | Beacon | C | Quantum Drive | 0.6 | 5 | 120.0 | 161 |
| 1028 | C.O. Mustang Alpha | Colossus | B | Quantum Drive | 0.6 | 5 | 120.0 | 241 |
| 1029 | C.O. Mustang Alpha | VK-00 | A | Quantum Drive | 0.6 | 5 | 120.0 | 210 |
| 1030 | C.O. Mustang Alpha | Vulcan | D | Quantum Drive | 0.6 | 5 | 120.0 | 197 |
| 1031 | C.O. Mustang Alpha | Wayfare | D | Quantum Drive | 0.6 | 5 | 120.0 | 170 |
| 1032 | C.O. Mustang Alpha | Expedition | C | Quantum Drive | 0.6 | 5 | 120.0 | 189 |
| 1033 | C.O. Mustang Alpha | Rush ★ | C | Quantum Drive | 0.6 | 5 | 120.0 | 209 |
| 1034 | C.O. Mustang Delta | Goliath | C | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1035 | C.O. Mustang Delta | Siren | B | Quantum Drive | 0.6 | 5 | 120.0 | 178 |
| 1036 | C.O. Mustang Delta | Voyage | B | Quantum Drive | 0.6 | 5 | 120.0 | 208 |
| 1037 | C.O. Mustang Delta | Eos | C | Quantum Drive | 0.6 | 5 | 120.0 | 199 |
| 1038 | C.O. Mustang Delta | Flood | D | Quantum Drive | 0.6 | 5 | 120.0 | 188 |
| 1039 | C.O. Mustang Delta | LightFire | C | Quantum Drive | 0.6 | 5 | 120.0 | 239 |
| 1040 | C.O. Mustang Delta | Hyperion | B | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1041 | C.O. Mustang Delta | Atlas | A | Quantum Drive | 0.6 | 5 | 120.0 | 259 |
| 1042 | C.O. Mustang Delta | FoxFire | B | Quantum Drive | 0.6 | 5 | 120.0 | 263 |
| 1043 | C.O. Mustang Delta | Burst | B | Quantum Drive | 0.6 | 5 | 120.0 | 230 |
| 1044 | C.O. Mustang Delta | Beacon | C | Quantum Drive | 0.6 | 5 | 120.0 | 161 |
| 1045 | C.O. Mustang Delta | Colossus | B | Quantum Drive | 0.6 | 5 | 120.0 | 241 |
| 1046 | C.O. Mustang Delta | VK-00 | A | Quantum Drive | 0.6 | 5 | 120.0 | 210 |
| 1047 | C.O. Mustang Delta | Vulcan | D | Quantum Drive | 0.6 | 5 | 120.0 | 197 |
| 1048 | C.O. Mustang Delta | Wayfare | D | Quantum Drive | 0.6 | 5 | 120.0 | 170 |
| 1049 | C.O. Mustang Delta | Expedition | C | Quantum Drive | 0.6 | 5 | 120.0 | 189 |
| 1050 | C.O. Mustang Delta | Rush ★ | C | Quantum Drive | 0.6 | 5 | 120.0 | 209 |
| 1051 | C.O. Mustang Gamma | Goliath | C | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1052 | C.O. Mustang Gamma | Siren | B | Quantum Drive | 0.6 | 5 | 120.0 | 178 |
| 1053 | C.O. Mustang Gamma | Voyage | B | Quantum Drive | 0.6 | 5 | 120.0 | 208 |
| 1054 | C.O. Mustang Gamma | Eos | C | Quantum Drive | 0.6 | 5 | 120.0 | 199 |
| 1055 | C.O. Mustang Gamma | Flood | D | Quantum Drive | 0.6 | 5 | 120.0 | 188 |
| 1056 | C.O. Mustang Gamma | LightFire | C | Quantum Drive | 0.6 | 5 | 120.0 | 239 |
| 1057 | C.O. Mustang Gamma | Hyperion | B | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1058 | C.O. Mustang Gamma | Atlas | A | Quantum Drive | 0.6 | 5 | 120.0 | 259 |
| 1059 | C.O. Mustang Gamma | FoxFire | B | Quantum Drive | 0.6 | 5 | 120.0 | 263 |
| 1060 | C.O. Mustang Gamma | Burst | B | Quantum Drive | 0.6 | 5 | 120.0 | 230 |
| 1061 | C.O. Mustang Gamma | Beacon | C | Quantum Drive | 0.6 | 5 | 120.0 | 161 |
| 1062 | C.O. Mustang Gamma | Colossus | B | Quantum Drive | 0.6 | 5 | 120.0 | 241 |
| 1063 | C.O. Mustang Gamma | VK-00 | A | Quantum Drive | 0.6 | 5 | 120.0 | 210 |
| 1064 | C.O. Mustang Gamma | Vulcan | D | Quantum Drive | 0.6 | 5 | 120.0 | 197 |
| 1065 | C.O. Mustang Gamma | Wayfare | D | Quantum Drive | 0.6 | 5 | 120.0 | 170 |
| 1066 | C.O. Mustang Gamma | Expedition | C | Quantum Drive | 0.6 | 5 | 120.0 | 189 |
| 1067 | C.O. Mustang Gamma | Rush ★ | C | Quantum Drive | 0.6 | 5 | 120.0 | 209 |
| 1068 | Esperia Blade | Goliath | C | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1069 | Esperia Blade | Siren | B | Quantum Drive | 0.6 | 5 | 120.0 | 178 |
| 1070 | Esperia Blade | Voyage | B | Quantum Drive | 0.6 | 5 | 120.0 | 208 |
| 1071 | Esperia Blade | Eos | C | Quantum Drive | 0.6 | 5 | 120.0 | 199 |
| 1072 | Esperia Blade | Flood | D | Quantum Drive | 0.6 | 5 | 120.0 | 188 |
| 1073 | Esperia Blade | LightFire | C | Quantum Drive | 0.6 | 5 | 120.0 | 239 |
| 1074 | Esperia Blade | Hyperion | B | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1075 | Esperia Blade | Atlas | A | Quantum Drive | 0.6 | 5 | 120.0 | 259 |
| 1076 | Esperia Blade | FoxFire | B | Quantum Drive | 0.6 | 5 | 120.0 | 263 |
| 1077 | Esperia Blade | Burst | B | Quantum Drive | 0.6 | 5 | 120.0 | 230 |
| 1078 | Esperia Blade | Beacon | C | Quantum Drive | 0.6 | 5 | 120.0 | 161 |
| 1079 | Esperia Blade | Colossus | B | Quantum Drive | 0.6 | 5 | 120.0 | 241 |
| 1080 | Esperia Blade | VK-00 | A | Quantum Drive | 0.6 | 5 | 120.0 | 210 |
| 1081 | Esperia Blade | Vulcan | D | Quantum Drive | 0.6 | 5 | 120.0 | 197 |
| 1082 | Esperia Blade | Wayfare | D | Quantum Drive | 0.6 | 5 | 120.0 | 170 |
| 1083 | Esperia Blade | Expedition | C | Quantum Drive | 0.6 | 5 | 120.0 | 189 |
| 1084 | Esperia Blade | Rush ★ | C | Quantum Drive | 0.6 | 5 | 120.0 | 209 |
| 1085 | Esperia Talon | Goliath | C | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1086 | Esperia Talon | Siren | B | Quantum Drive | 0.6 | 5 | 120.0 | 178 |
| 1087 | Esperia Talon | Voyage | B | Quantum Drive | 0.6 | 5 | 120.0 | 208 |
| 1088 | Esperia Talon | Eos | C | Quantum Drive | 0.6 | 5 | 120.0 | 199 |
| 1089 | Esperia Talon | Flood | D | Quantum Drive | 0.6 | 5 | 120.0 | 188 |
| 1090 | Esperia Talon | LightFire | C | Quantum Drive | 0.6 | 5 | 120.0 | 239 |
| 1091 | Esperia Talon | Hyperion | B | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1092 | Esperia Talon | Atlas | A | Quantum Drive | 0.6 | 5 | 120.0 | 259 |
| 1093 | Esperia Talon | FoxFire | B | Quantum Drive | 0.6 | 5 | 120.0 | 263 |
| 1094 | Esperia Talon | Burst | B | Quantum Drive | 0.6 | 5 | 120.0 | 230 |
| 1095 | Esperia Talon | Beacon | C | Quantum Drive | 0.6 | 5 | 120.0 | 161 |
| 1096 | Esperia Talon | Colossus | B | Quantum Drive | 0.6 | 5 | 120.0 | 241 |
| 1097 | Esperia Talon | VK-00 | A | Quantum Drive | 0.6 | 5 | 120.0 | 210 |
| 1098 | Esperia Talon | Vulcan | D | Quantum Drive | 0.6 | 5 | 120.0 | 197 |
| 1099 | Esperia Talon | Wayfare | D | Quantum Drive | 0.6 | 5 | 120.0 | 170 |
| 1100 | Esperia Talon | Expedition | C | Quantum Drive | 0.6 | 5 | 120.0 | 189 |
| 1101 | Esperia Talon | Rush | C | Quantum Drive | 0.6 | 5 | 120.0 | 209 |
| 1102 | Esperia Talon Shrike | Goliath | C | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1103 | Esperia Talon Shrike | Siren | B | Quantum Drive | 0.6 | 5 | 120.0 | 178 |
| 1104 | Esperia Talon Shrike | Voyage | B | Quantum Drive | 0.6 | 5 | 120.0 | 208 |
| 1105 | Esperia Talon Shrike | Eos | C | Quantum Drive | 0.6 | 5 | 120.0 | 199 |
| 1106 | Esperia Talon Shrike | Flood | D | Quantum Drive | 0.6 | 5 | 120.0 | 188 |
| 1107 | Esperia Talon Shrike | LightFire | C | Quantum Drive | 0.6 | 5 | 120.0 | 239 |
| 1108 | Esperia Talon Shrike | Hyperion | B | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1109 | Esperia Talon Shrike | Atlas | A | Quantum Drive | 0.6 | 5 | 120.0 | 259 |
| 1110 | Esperia Talon Shrike | FoxFire | B | Quantum Drive | 0.6 | 5 | 120.0 | 263 |
| 1111 | Esperia Talon Shrike | Burst | B | Quantum Drive | 0.6 | 5 | 120.0 | 230 |
| 1112 | Esperia Talon Shrike | Beacon | C | Quantum Drive | 0.6 | 5 | 120.0 | 161 |
| 1113 | Esperia Talon Shrike | Colossus | B | Quantum Drive | 0.6 | 5 | 120.0 | 241 |
| 1114 | Esperia Talon Shrike | VK-00 | A | Quantum Drive | 0.6 | 5 | 120.0 | 210 |
| 1115 | Esperia Talon Shrike | Vulcan | D | Quantum Drive | 0.6 | 5 | 120.0 | 197 |
| 1116 | Esperia Talon Shrike | Wayfare | D | Quantum Drive | 0.6 | 5 | 120.0 | 170 |
| 1117 | Esperia Talon Shrike | Expedition | C | Quantum Drive | 0.6 | 5 | 120.0 | 189 |
| 1118 | Esperia Talon Shrike | Rush | C | Quantum Drive | 0.6 | 5 | 120.0 | 209 |
| 1119 | Grey's Basher | Goliath | C | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1120 | Grey's Basher | Siren | B | Quantum Drive | 0.6 | 5 | 120.0 | 178 |
| 1121 | Grey's Basher | Voyage | B | Quantum Drive | 0.6 | 5 | 120.0 | 208 |
| 1122 | Grey's Basher | Eos ★ | C | Quantum Drive | 0.6 | 5 | 120.0 | 199 |
| 1123 | Grey's Basher | Flood | D | Quantum Drive | 0.6 | 5 | 120.0 | 188 |
| 1124 | Grey's Basher | LightFire | C | Quantum Drive | 0.6 | 5 | 120.0 | 239 |
| 1125 | Grey's Basher | Hyperion | B | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1126 | Grey's Basher | Atlas | A | Quantum Drive | 0.6 | 5 | 120.0 | 259 |
| 1127 | Grey's Basher | FoxFire | B | Quantum Drive | 0.6 | 5 | 120.0 | 263 |
| 1128 | Grey's Basher | Burst | B | Quantum Drive | 0.6 | 5 | 120.0 | 230 |
| 1129 | Grey's Basher | Beacon | C | Quantum Drive | 0.6 | 5 | 120.0 | 161 |
| 1130 | Grey's Basher | Colossus | B | Quantum Drive | 0.6 | 5 | 120.0 | 241 |
| 1131 | Grey's Basher | VK-00 | A | Quantum Drive | 0.6 | 5 | 120.0 | 210 |
| 1132 | Grey's Basher | Vulcan | D | Quantum Drive | 0.6 | 5 | 120.0 | 197 |
| 1133 | Grey's Basher | Wayfare | D | Quantum Drive | 0.6 | 5 | 120.0 | 170 |
| 1134 | Grey's Basher | Expedition | C | Quantum Drive | 0.6 | 5 | 120.0 | 189 |
| 1135 | Grey's Basher | Rush | C | Quantum Drive | 0.6 | 5 | 120.0 | 209 |
| 1136 | Mirai Razor | Goliath | C | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1137 | Mirai Razor | Siren | B | Quantum Drive | 0.6 | 5 | 120.0 | 178 |
| 1138 | Mirai Razor | Voyage | B | Quantum Drive | 0.6 | 5 | 120.0 | 208 |
| 1139 | Mirai Razor | Eos | C | Quantum Drive | 0.6 | 5 | 120.0 | 199 |
| 1140 | Mirai Razor | Flood | D | Quantum Drive | 0.6 | 5 | 120.0 | 188 |
| 1141 | Mirai Razor | LightFire ★ | C | Quantum Drive | 0.6 | 5 | 120.0 | 239 |
| 1142 | Mirai Razor | Hyperion | B | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1143 | Mirai Razor | Atlas | A | Quantum Drive | 0.6 | 5 | 120.0 | 259 |
| 1144 | Mirai Razor | FoxFire | B | Quantum Drive | 0.6 | 5 | 120.0 | 263 |
| 1145 | Mirai Razor | Burst | B | Quantum Drive | 0.6 | 5 | 120.0 | 230 |
| 1146 | Mirai Razor | Beacon | C | Quantum Drive | 0.6 | 5 | 120.0 | 161 |
| 1147 | Mirai Razor | Colossus | B | Quantum Drive | 0.6 | 5 | 120.0 | 241 |
| 1148 | Mirai Razor | VK-00 | A | Quantum Drive | 0.6 | 5 | 120.0 | 210 |
| 1149 | Mirai Razor | Vulcan | D | Quantum Drive | 0.6 | 5 | 120.0 | 197 |
| 1150 | Mirai Razor | Wayfare | D | Quantum Drive | 0.6 | 5 | 120.0 | 170 |
| 1151 | Mirai Razor | Expedition | C | Quantum Drive | 0.6 | 5 | 120.0 | 189 |
| 1152 | Mirai Razor | Rush | C | Quantum Drive | 0.6 | 5 | 120.0 | 209 |
| 1153 | Mirai Razor EX | Goliath | C | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1154 | Mirai Razor EX | Siren | B | Quantum Drive | 0.6 | 5 | 120.0 | 178 |
| 1155 | Mirai Razor EX | Voyage | B | Quantum Drive | 0.6 | 5 | 120.0 | 208 |
| 1156 | Mirai Razor EX | Eos | C | Quantum Drive | 0.6 | 5 | 120.0 | 199 |
| 1157 | Mirai Razor EX | Flood | D | Quantum Drive | 0.6 | 5 | 120.0 | 188 |
| 1158 | Mirai Razor EX | LightFire ★ | C | Quantum Drive | 0.6 | 5 | 120.0 | 239 |
| 1159 | Mirai Razor EX | Hyperion | B | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1160 | Mirai Razor EX | Atlas | A | Quantum Drive | 0.6 | 5 | 120.0 | 259 |
| 1161 | Mirai Razor EX | FoxFire | B | Quantum Drive | 0.6 | 5 | 120.0 | 263 |
| 1162 | Mirai Razor EX | Burst | B | Quantum Drive | 0.6 | 5 | 120.0 | 230 |
| 1163 | Mirai Razor EX | Beacon | C | Quantum Drive | 0.6 | 5 | 120.0 | 161 |
| 1164 | Mirai Razor EX | Colossus | B | Quantum Drive | 0.6 | 5 | 120.0 | 241 |
| 1165 | Mirai Razor EX | VK-00 | A | Quantum Drive | 0.6 | 5 | 120.0 | 210 |
| 1166 | Mirai Razor EX | Vulcan | D | Quantum Drive | 0.6 | 5 | 120.0 | 197 |
| 1167 | Mirai Razor EX | Wayfare | D | Quantum Drive | 0.6 | 5 | 120.0 | 170 |
| 1168 | Mirai Razor EX | Expedition | C | Quantum Drive | 0.6 | 5 | 120.0 | 189 |
| 1169 | Mirai Razor EX | Rush | C | Quantum Drive | 0.6 | 5 | 120.0 | 209 |
| 1170 | Mirai Razor LX | Goliath | C | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1171 | Mirai Razor LX | Siren | B | Quantum Drive | 0.6 | 5 | 120.0 | 178 |
| 1172 | Mirai Razor LX | Voyage | B | Quantum Drive | 0.6 | 5 | 120.0 | 208 |
| 1173 | Mirai Razor LX | Eos | C | Quantum Drive | 0.6 | 5 | 120.0 | 199 |
| 1174 | Mirai Razor LX | Flood | D | Quantum Drive | 0.6 | 5 | 120.0 | 188 |
| 1175 | Mirai Razor LX | LightFire ★ | C | Quantum Drive | 0.6 | 5 | 120.0 | 239 |
| 1176 | Mirai Razor LX | Hyperion | B | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1177 | Mirai Razor LX | Atlas | A | Quantum Drive | 0.6 | 5 | 120.0 | 259 |
| 1178 | Mirai Razor LX | FoxFire | B | Quantum Drive | 0.6 | 5 | 120.0 | 263 |
| 1179 | Mirai Razor LX | Burst | B | Quantum Drive | 0.6 | 5 | 120.0 | 230 |
| 1180 | Mirai Razor LX | Beacon | C | Quantum Drive | 0.6 | 5 | 120.0 | 161 |
| 1181 | Mirai Razor LX | Colossus | B | Quantum Drive | 0.6 | 5 | 120.0 | 241 |
| 1182 | Mirai Razor LX | VK-00 | A | Quantum Drive | 0.6 | 5 | 120.0 | 210 |
| 1183 | Mirai Razor LX | Vulcan | D | Quantum Drive | 0.6 | 5 | 120.0 | 197 |
| 1184 | Mirai Razor LX | Wayfare | D | Quantum Drive | 0.6 | 5 | 120.0 | 170 |
| 1185 | Mirai Razor LX | Expedition | C | Quantum Drive | 0.6 | 5 | 120.0 | 189 |
| 1186 | Mirai Razor LX | Rush | C | Quantum Drive | 0.6 | 5 | 120.0 | 209 |
| 1187 | Origin 350r | Goliath | C | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1188 | Origin 350r | Siren | B | Quantum Drive | 0.6 | 5 | 120.0 | 178 |
| 1189 | Origin 350r | Voyage | B | Quantum Drive | 0.6 | 5 | 120.0 | 208 |
| 1190 | Origin 350r | Eos ★ | C | Quantum Drive | 0.6 | 5 | 120.0 | 199 |
| 1191 | Origin 350r | Flood | D | Quantum Drive | 0.6 | 5 | 120.0 | 188 |
| 1192 | Origin 350r | LightFire | C | Quantum Drive | 0.6 | 5 | 120.0 | 239 |
| 1193 | Origin 350r | Hyperion | B | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1194 | Origin 350r | Atlas | A | Quantum Drive | 0.6 | 5 | 120.0 | 259 |
| 1195 | Origin 350r | FoxFire | B | Quantum Drive | 0.6 | 5 | 120.0 | 263 |
| 1196 | Origin 350r | Burst | B | Quantum Drive | 0.6 | 5 | 120.0 | 230 |
| 1197 | Origin 350r | Beacon | C | Quantum Drive | 0.6 | 5 | 120.0 | 161 |
| 1198 | Origin 350r | Colossus | B | Quantum Drive | 0.6 | 5 | 120.0 | 241 |
| 1199 | Origin 350r | VK-00 | A | Quantum Drive | 0.6 | 5 | 120.0 | 210 |
| 1200 | Origin 350r | Vulcan | D | Quantum Drive | 0.6 | 5 | 120.0 | 197 |
| 1201 | Origin 350r | Wayfare | D | Quantum Drive | 0.6 | 5 | 120.0 | 170 |
| 1202 | Origin 350r | Expedition | C | Quantum Drive | 0.6 | 5 | 120.0 | 189 |
| 1203 | Origin 350r | Rush | C | Quantum Drive | 0.6 | 5 | 120.0 | 209 |
| 1204 | Origin M50 Interceptor | Goliath | C | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1205 | Origin M50 Interceptor | Siren | B | Quantum Drive | 0.6 | 5 | 120.0 | 178 |
| 1206 | Origin M50 Interceptor | Voyage | B | Quantum Drive | 0.6 | 5 | 120.0 | 208 |
| 1207 | Origin M50 Interceptor | Eos | C | Quantum Drive | 0.6 | 5 | 120.0 | 199 |
| 1208 | Origin M50 Interceptor | Flood | D | Quantum Drive | 0.6 | 5 | 120.0 | 188 |
| 1209 | Origin M50 Interceptor | LightFire ★ | C | Quantum Drive | 0.6 | 5 | 120.0 | 239 |
| 1210 | Origin M50 Interceptor | Hyperion | B | Quantum Drive | 0.6 | 5 | 120.0 | 219 |
| 1211 | Origin M50 Interceptor | Atlas | A | Quantum Drive | 0.6 | 5 | 120.0 | 259 |
| 1212 | Origin M50 Interceptor | FoxFire | B | Quantum Drive | 0.6 | 5 | 120.0 | 263 |
| 1213 | Origin M50 Interceptor | Burst | B | Quantum Drive | 0.6 | 5 | 120.0 | 230 |
| 1214 | Origin M50 Interceptor | Beacon | C | Quantum Drive | 0.6 | 5 | 120.0 | 161 |
| 1215 | Origin M50 Interceptor | Colossus | B | Quantum Drive | 0.6 | 5 | 120.0 | 241 |
| 1216 | Origin M50 Interceptor | VK-00 | A | Quantum Drive | 0.6 | 5 | 120.0 | 210 |
| 1217 | Origin M50 Interceptor | Vulcan | D | Quantum Drive | 0.6 | 5 | 120.0 | 197 |
| 1218 | Origin M50 Interceptor | Wayfare | D | Quantum Drive | 0.6 | 5 | 120.0 | 170 |
| 1219 | Origin M50 Interceptor | Expedition | C | Quantum Drive | 0.6 | 5 | 120.0 | 189 |
| 1220 | Origin M50 Interceptor | Rush | C | Quantum Drive | 0.6 | 5 | 120.0 | 209 |

## Quantum drive size 2 (37 ships, 740 combinations)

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
| 16 | Origin 600i | Yaluk | D | Quantum Drive | 9.9 | 20 | 495.0 | 248 |
| 17 | Origin 600i | Bolon | C | Quantum Drive | 9.9 | 20 | 495.0 | 276 |
| 18 | Origin 600i | Huracan | B | Quantum Drive | 9.9 | 20 | 495.0 | 304 |
| 19 | Origin 600i Touring | Yaluk | D | Quantum Drive | 9.9 | 20 | 495.0 | 248 |
| 20 | Origin 600i Touring | Bolon | C | Quantum Drive | 9.9 | 20 | 495.0 | 276 |
| 21 | Origin 600i Touring | Huracan | B | Quantum Drive | 9.9 | 20 | 495.0 | 304 |
| 22 | Origin 600i | Crossfield | C | Quantum Drive | 9.9 | 21 | 471.4 | 203 |
| 23 | Origin 600i | XL-1 | A | Quantum Drive | 9.9 | 21 | 471.4 | 264 |
| 24 | Origin 600i | Yeager | B | Quantum Drive | 9.9 | 21 | 471.4 | 224 |
| 25 | Origin 600i Touring | Crossfield | C | Quantum Drive | 9.9 | 21 | 471.4 | 203 |
| 26 | Origin 600i Touring | XL-1 | A | Quantum Drive | 9.9 | 21 | 471.4 | 264 |
| 27 | Origin 600i Touring | Yeager | B | Quantum Drive | 9.9 | 21 | 471.4 | 224 |
| 28 | RSI Apollo Medivac | Yaluk | D | Quantum Drive | 9.4 | 20 | 470.0 | 248 |
| 29 | RSI Apollo Medivac | Bolon | C | Quantum Drive | 9.4 | 20 | 470.0 | 276 |
| 30 | RSI Apollo Medivac | Huracan | B | Quantum Drive | 9.4 | 20 | 470.0 | 304 |
| 31 | RSI Apollo Triage | Yaluk | D | Quantum Drive | 9.4 | 20 | 470.0 | 248 |
| 32 | RSI Apollo Triage | Bolon | C | Quantum Drive | 9.4 | 20 | 470.0 | 276 |
| 33 | RSI Apollo Triage | Huracan | B | Quantum Drive | 9.4 | 20 | 470.0 | 304 |
| 34 | RSI Hermes | Yaluk | D | Quantum Drive | 9.4 | 20 | 470.0 | 248 |
| 35 | RSI Hermes | Bolon | C | Quantum Drive | 9.4 | 20 | 470.0 | 276 |
| 36 | RSI Hermes | Huracan | B | Quantum Drive | 9.4 | 20 | 470.0 | 304 |
| 37 | MISC Hull B | Nova | C | Quantum Drive | 8.4 | 18 | 466.7 | 211 |
| 38 | MISC Hull B | Spicule | A | Quantum Drive | 8.4 | 18 | 466.7 | 274 |
| 39 | MISC Hull B | Bolt | B | Quantum Drive | 8.4 | 18 | 466.7 | 232 |
| 40 | Crusader Mercury Star Runner | Nova | C | Quantum Drive | 8.1 | 18 | 450.0 | 211 |
| 41 | Crusader Mercury Star Runner | Spicule | A | Quantum Drive | 8.1 | 18 | 450.0 | 274 |
| 42 | Crusader Mercury Star Runner | Bolt | B | Quantum Drive | 8.1 | 18 | 450.0 | 232 |
| 43 | Drake Corsair | Nova | C | Quantum Drive | 8.1 | 18 | 450.0 | 211 |
| 44 | Drake Corsair | Spicule | A | Quantum Drive | 8.1 | 18 | 450.0 | 274 |
| 45 | Drake Corsair | Bolt | B | Quantum Drive | 8.1 | 18 | 450.0 | 232 |
| 46 | Origin 600i | Cascade | D | Quantum Drive | 9.9 | 22 | 450.0 | 237 |
| 47 | Origin 600i | SparkFire | C | Quantum Drive | 9.9 | 22 | 450.0 | 301 |
| 48 | Origin 600i | Flash | B | Quantum Drive | 9.9 | 22 | 450.0 | 290 |
| 49 | Origin 600i | Hemera | A | Quantum Drive | 9.9 | 22 | 450.0 | 326 |
| 50 | Origin 600i | Sojourn | B | Quantum Drive | 9.9 | 22 | 450.0 | 262 |
| 51 | Origin 600i | SunFire | B | Quantum Drive | 9.9 | 22 | 450.0 | 331 |
| 52 | Origin 600i | Aither | B | Quantum Drive | 9.9 | 22 | 450.0 | 276 |
| 53 | Origin 600i | Torrent | C | Quantum Drive | 9.9 | 22 | 450.0 | 263 |
| 54 | Origin 600i | Khaos | C | Quantum Drive | 9.9 | 22 | 450.0 | 251 |
| 55 | Origin 600i | Quest | D | Quantum Drive | 9.9 | 22 | 450.0 | 214 |
| 56 | Origin 600i | Odyssey ★ | C | Quantum Drive | 9.9 | 22 | 450.0 | 238 |
| 57 | Origin 600i Touring | Cascade | D | Quantum Drive | 9.9 | 22 | 450.0 | 237 |
| 58 | Origin 600i Touring | SparkFire | C | Quantum Drive | 9.9 | 22 | 450.0 | 301 |
| 59 | Origin 600i Touring | Flash | B | Quantum Drive | 9.9 | 22 | 450.0 | 290 |
| 60 | Origin 600i Touring | Hemera | A | Quantum Drive | 9.9 | 22 | 450.0 | 326 |
| 61 | Origin 600i Touring | Sojourn | B | Quantum Drive | 9.9 | 22 | 450.0 | 262 |
| 62 | Origin 600i Touring | SunFire | B | Quantum Drive | 9.9 | 22 | 450.0 | 331 |
| 63 | Origin 600i Touring | Aither | B | Quantum Drive | 9.9 | 22 | 450.0 | 276 |
| 64 | Origin 600i Touring | Torrent | C | Quantum Drive | 9.9 | 22 | 450.0 | 263 |
| 65 | Origin 600i Touring | Khaos | C | Quantum Drive | 9.9 | 22 | 450.0 | 251 |
| 66 | Origin 600i Touring | Quest | D | Quantum Drive | 9.9 | 22 | 450.0 | 214 |
| 67 | Origin 600i Touring | Odyssey ★ | C | Quantum Drive | 9.9 | 22 | 450.0 | 238 |
| 68 | RSI Apollo Medivac | Crossfield | C | Quantum Drive | 9.4 | 21 | 447.6 | 203 |
| 69 | RSI Apollo Medivac | XL-1 | A | Quantum Drive | 9.4 | 21 | 447.6 | 264 |
| 70 | RSI Apollo Medivac | Yeager | B | Quantum Drive | 9.4 | 21 | 447.6 | 224 |
| 71 | RSI Apollo Triage | Crossfield | C | Quantum Drive | 9.4 | 21 | 447.6 | 203 |
| 72 | RSI Apollo Triage | XL-1 | A | Quantum Drive | 9.4 | 21 | 447.6 | 264 |
| 73 | RSI Apollo Triage | Yeager | B | Quantum Drive | 9.4 | 21 | 447.6 | 224 |
| 74 | RSI Hermes | Crossfield | C | Quantum Drive | 9.4 | 21 | 447.6 | 203 |
| 75 | RSI Hermes | XL-1 | A | Quantum Drive | 9.4 | 21 | 447.6 | 264 |
| 76 | RSI Hermes | Yeager | B | Quantum Drive | 9.4 | 21 | 447.6 | 224 |
| 77 | RSI Constellation Mk IV Taurus | Nova | C | Quantum Drive | 7.7 | 18 | 427.8 | 211 |
| 78 | RSI Constellation Mk IV Taurus | Spicule | A | Quantum Drive | 7.7 | 18 | 427.8 | 274 |
| 79 | RSI Constellation Mk IV Taurus | Bolt | B | Quantum Drive | 7.7 | 18 | 427.8 | 232 |
| 80 | RSI Apollo Medivac | Cascade | D | Quantum Drive | 9.4 | 22 | 427.3 | 237 |
| 81 | RSI Apollo Medivac | SparkFire | C | Quantum Drive | 9.4 | 22 | 427.3 | 301 |
| 82 | RSI Apollo Medivac | Flash | B | Quantum Drive | 9.4 | 22 | 427.3 | 290 |
| 83 | RSI Apollo Medivac | Hemera | A | Quantum Drive | 9.4 | 22 | 427.3 | 326 |
| 84 | RSI Apollo Medivac | Sojourn | B | Quantum Drive | 9.4 | 22 | 427.3 | 262 |
| 85 | RSI Apollo Medivac | SunFire | B | Quantum Drive | 9.4 | 22 | 427.3 | 331 |
| 86 | RSI Apollo Medivac | Aither | B | Quantum Drive | 9.4 | 22 | 427.3 | 276 |
| 87 | RSI Apollo Medivac | Torrent | C | Quantum Drive | 9.4 | 22 | 427.3 | 263 |
| 88 | RSI Apollo Medivac | Khaos | C | Quantum Drive | 9.4 | 22 | 427.3 | 251 |
| 89 | RSI Apollo Medivac | Quest | D | Quantum Drive | 9.4 | 22 | 427.3 | 214 |
| 90 | RSI Apollo Medivac | Odyssey ★ | C | Quantum Drive | 9.4 | 22 | 427.3 | 238 |
| 91 | RSI Apollo Triage | Cascade | D | Quantum Drive | 9.4 | 22 | 427.3 | 237 |
| 92 | RSI Apollo Triage | SparkFire | C | Quantum Drive | 9.4 | 22 | 427.3 | 301 |
| 93 | RSI Apollo Triage | Flash | B | Quantum Drive | 9.4 | 22 | 427.3 | 290 |
| 94 | RSI Apollo Triage | Hemera | A | Quantum Drive | 9.4 | 22 | 427.3 | 326 |
| 95 | RSI Apollo Triage | Sojourn | B | Quantum Drive | 9.4 | 22 | 427.3 | 262 |
| 96 | RSI Apollo Triage | SunFire | B | Quantum Drive | 9.4 | 22 | 427.3 | 331 |
| 97 | RSI Apollo Triage | Aither | B | Quantum Drive | 9.4 | 22 | 427.3 | 276 |
| 98 | RSI Apollo Triage | Torrent | C | Quantum Drive | 9.4 | 22 | 427.3 | 263 |
| 99 | RSI Apollo Triage | Khaos | C | Quantum Drive | 9.4 | 22 | 427.3 | 251 |
| 100 | RSI Apollo Triage | Quest | D | Quantum Drive | 9.4 | 22 | 427.3 | 214 |
| 101 | RSI Apollo Triage | Odyssey ★ | C | Quantum Drive | 9.4 | 22 | 427.3 | 238 |
| 102 | RSI Hermes | Cascade | D | Quantum Drive | 9.4 | 22 | 427.3 | 237 |
| 103 | RSI Hermes | SparkFire | C | Quantum Drive | 9.4 | 22 | 427.3 | 301 |
| 104 | RSI Hermes | Flash | B | Quantum Drive | 9.4 | 22 | 427.3 | 290 |
| 105 | RSI Hermes | Hemera | A | Quantum Drive | 9.4 | 22 | 427.3 | 326 |
| 106 | RSI Hermes | Sojourn | B | Quantum Drive | 9.4 | 22 | 427.3 | 262 |
| 107 | RSI Hermes | SunFire | B | Quantum Drive | 9.4 | 22 | 427.3 | 331 |
| 108 | RSI Hermes | Aither | B | Quantum Drive | 9.4 | 22 | 427.3 | 276 |
| 109 | RSI Hermes | Torrent | C | Quantum Drive | 9.4 | 22 | 427.3 | 263 |
| 110 | RSI Hermes | Khaos | C | Quantum Drive | 9.4 | 22 | 427.3 | 251 |
| 111 | RSI Hermes | Quest | D | Quantum Drive | 9.4 | 22 | 427.3 | 214 |
| 112 | RSI Hermes | Odyssey ★ | C | Quantum Drive | 9.4 | 22 | 427.3 | 238 |
| 113 | MISC Hull B | Yaluk | D | Quantum Drive | 8.4 | 20 | 420.0 | 248 |
| 114 | MISC Hull B | Bolon | C | Quantum Drive | 8.4 | 20 | 420.0 | 276 |
| 115 | MISC Hull B | Huracan | B | Quantum Drive | 8.4 | 20 | 420.0 | 304 |
| 116 | Esperia Prowler Utility | Nova ★ | C | Quantum Drive | 7.5 | 18 | 416.7 | 211 |
| 117 | Esperia Prowler Utility | Spicule | A | Quantum Drive | 7.5 | 18 | 416.7 | 274 |
| 118 | Esperia Prowler Utility | Bolt | B | Quantum Drive | 7.5 | 18 | 416.7 | 232 |
| 119 | Crusader Mercury Star Runner | Yaluk | D | Quantum Drive | 8.1 | 20 | 405.0 | 248 |
| 120 | Crusader Mercury Star Runner | Bolon ★ | C | Quantum Drive | 8.1 | 20 | 405.0 | 276 |
| 121 | Crusader Mercury Star Runner | Huracan | B | Quantum Drive | 8.1 | 20 | 405.0 | 304 |
| 122 | Drake Corsair | Yaluk | D | Quantum Drive | 8.1 | 20 | 405.0 | 248 |
| 123 | Drake Corsair | Bolon | C | Quantum Drive | 8.1 | 20 | 405.0 | 276 |
| 124 | Drake Corsair | Huracan | B | Quantum Drive | 8.1 | 20 | 405.0 | 304 |
| 125 | Drake Cutlass Steel | Nova | C | Quantum Drive | 7.2 | 18 | 400.0 | 211 |
| 126 | Drake Cutlass Steel | Spicule | A | Quantum Drive | 7.2 | 18 | 400.0 | 274 |
| 127 | Drake Cutlass Steel | Bolt | B | Quantum Drive | 7.2 | 18 | 400.0 | 232 |
| 128 | MISC Hull B | Crossfield | C | Quantum Drive | 8.4 | 21 | 400.0 | 203 |
| 129 | MISC Hull B | XL-1 | A | Quantum Drive | 8.4 | 21 | 400.0 | 264 |
| 130 | MISC Hull B | Yeager | B | Quantum Drive | 8.4 | 21 | 400.0 | 224 |
| 131 | Aegis Retaliator | Nova | C | Quantum Drive | 7.0 | 18 | 388.9 | 211 |
| 132 | Aegis Retaliator | Spicule | A | Quantum Drive | 7.0 | 18 | 388.9 | 274 |
| 133 | Aegis Retaliator | Bolt | B | Quantum Drive | 7.0 | 18 | 388.9 | 232 |
| 134 | RSI Constellation Mk IV Phoenix | Nova | C | Quantum Drive | 7.0 | 18 | 388.9 | 211 |
| 135 | RSI Constellation Mk IV Phoenix | Spicule | A | Quantum Drive | 7.0 | 18 | 388.9 | 274 |
| 136 | RSI Constellation Mk IV Phoenix | Bolt | B | Quantum Drive | 7.0 | 18 | 388.9 | 232 |
| 137 | Crusader Mercury Star Runner | Crossfield | C | Quantum Drive | 8.1 | 21 | 385.7 | 203 |
| 138 | Crusader Mercury Star Runner | XL-1 | A | Quantum Drive | 8.1 | 21 | 385.7 | 264 |
| 139 | Crusader Mercury Star Runner | Yeager | B | Quantum Drive | 8.1 | 21 | 385.7 | 224 |
| 140 | Drake Corsair | Crossfield | C | Quantum Drive | 8.1 | 21 | 385.7 | 203 |
| 141 | Drake Corsair | XL-1 | A | Quantum Drive | 8.1 | 21 | 385.7 | 264 |
| 142 | Drake Corsair | Yeager | B | Quantum Drive | 8.1 | 21 | 385.7 | 224 |
| 143 | RSI Constellation Mk IV Taurus | Yaluk | D | Quantum Drive | 7.7 | 20 | 385.0 | 248 |
| 144 | RSI Constellation Mk IV Taurus | Bolon ★ | C | Quantum Drive | 7.7 | 20 | 385.0 | 276 |
| 145 | RSI Constellation Mk IV Taurus | Huracan | B | Quantum Drive | 7.7 | 20 | 385.0 | 304 |
| 146 | MISC Hull B | Cascade | D | Quantum Drive | 8.4 | 22 | 381.8 | 237 |
| 147 | MISC Hull B | SparkFire ★ | C | Quantum Drive | 8.4 | 22 | 381.8 | 301 |
| 148 | MISC Hull B | Flash | B | Quantum Drive | 8.4 | 22 | 381.8 | 290 |
| 149 | MISC Hull B | Hemera | A | Quantum Drive | 8.4 | 22 | 381.8 | 326 |
| 150 | MISC Hull B | Sojourn | B | Quantum Drive | 8.4 | 22 | 381.8 | 262 |
| 151 | MISC Hull B | SunFire | B | Quantum Drive | 8.4 | 22 | 381.8 | 331 |
| 152 | MISC Hull B | Aither | B | Quantum Drive | 8.4 | 22 | 381.8 | 276 |
| 153 | MISC Hull B | Torrent | C | Quantum Drive | 8.4 | 22 | 381.8 | 263 |
| 154 | MISC Hull B | Khaos | C | Quantum Drive | 8.4 | 22 | 381.8 | 251 |
| 155 | MISC Hull B | Quest | D | Quantum Drive | 8.4 | 22 | 381.8 | 214 |
| 156 | MISC Hull B | Odyssey | C | Quantum Drive | 8.4 | 22 | 381.8 | 238 |
| 157 | Esperia Prowler Utility | Yaluk | D | Quantum Drive | 7.5 | 20 | 375.0 | 248 |
| 158 | Esperia Prowler Utility | Bolon | C | Quantum Drive | 7.5 | 20 | 375.0 | 276 |
| 159 | Esperia Prowler Utility | Huracan | B | Quantum Drive | 7.5 | 20 | 375.0 | 304 |
| 160 | MISC Freelancer DUR | Nova | C | Quantum Drive | 6.7 | 18 | 372.2 | 211 |
| 161 | MISC Freelancer DUR | Spicule | A | Quantum Drive | 6.7 | 18 | 372.2 | 274 |
| 162 | MISC Freelancer DUR | Bolt | B | Quantum Drive | 6.7 | 18 | 372.2 | 232 |
| 163 | RSI Zeus Mk II ES | Nova | C | Quantum Drive | 6.7 | 18 | 372.2 | 211 |
| 164 | RSI Zeus Mk II ES | Spicule | A | Quantum Drive | 6.7 | 18 | 372.2 | 274 |
| 165 | RSI Zeus Mk II ES | Bolt | B | Quantum Drive | 6.7 | 18 | 372.2 | 232 |
| 166 | Crusader Mercury Star Runner | Cascade | D | Quantum Drive | 8.1 | 22 | 368.2 | 237 |
| 167 | Crusader Mercury Star Runner | SparkFire | C | Quantum Drive | 8.1 | 22 | 368.2 | 301 |
| 168 | Crusader Mercury Star Runner | Flash | B | Quantum Drive | 8.1 | 22 | 368.2 | 290 |
| 169 | Crusader Mercury Star Runner | Hemera | A | Quantum Drive | 8.1 | 22 | 368.2 | 326 |
| 170 | Crusader Mercury Star Runner | Sojourn | B | Quantum Drive | 8.1 | 22 | 368.2 | 262 |
| 171 | Crusader Mercury Star Runner | SunFire | B | Quantum Drive | 8.1 | 22 | 368.2 | 331 |
| 172 | Crusader Mercury Star Runner | Aither | B | Quantum Drive | 8.1 | 22 | 368.2 | 276 |
| 173 | Crusader Mercury Star Runner | Torrent | C | Quantum Drive | 8.1 | 22 | 368.2 | 263 |
| 174 | Crusader Mercury Star Runner | Khaos | C | Quantum Drive | 8.1 | 22 | 368.2 | 251 |
| 175 | Crusader Mercury Star Runner | Quest | D | Quantum Drive | 8.1 | 22 | 368.2 | 214 |
| 176 | Crusader Mercury Star Runner | Odyssey | C | Quantum Drive | 8.1 | 22 | 368.2 | 238 |
| 177 | Drake Corsair | Cascade | D | Quantum Drive | 8.1 | 22 | 368.2 | 237 |
| 178 | Drake Corsair | SparkFire | C | Quantum Drive | 8.1 | 22 | 368.2 | 301 |
| 179 | Drake Corsair | Flash | B | Quantum Drive | 8.1 | 22 | 368.2 | 290 |
| 180 | Drake Corsair | Hemera | A | Quantum Drive | 8.1 | 22 | 368.2 | 326 |
| 181 | Drake Corsair | Sojourn | B | Quantum Drive | 8.1 | 22 | 368.2 | 262 |
| 182 | Drake Corsair | SunFire | B | Quantum Drive | 8.1 | 22 | 368.2 | 331 |
| 183 | Drake Corsair | Aither | B | Quantum Drive | 8.1 | 22 | 368.2 | 276 |
| 184 | Drake Corsair | Torrent ★ | C | Quantum Drive | 8.1 | 22 | 368.2 | 263 |
| 185 | Drake Corsair | Khaos | C | Quantum Drive | 8.1 | 22 | 368.2 | 251 |
| 186 | Drake Corsair | Quest | D | Quantum Drive | 8.1 | 22 | 368.2 | 214 |
| 187 | Drake Corsair | Odyssey | C | Quantum Drive | 8.1 | 22 | 368.2 | 238 |
| 188 | RSI Constellation Mk IV Taurus | Crossfield | C | Quantum Drive | 7.7 | 21 | 366.7 | 203 |
| 189 | RSI Constellation Mk IV Taurus | XL-1 | A | Quantum Drive | 7.7 | 21 | 366.7 | 264 |
| 190 | RSI Constellation Mk IV Taurus | Yeager | B | Quantum Drive | 7.7 | 21 | 366.7 | 224 |
| 191 | Drake Cutlass Steel | Yaluk | D | Quantum Drive | 7.2 | 20 | 360.0 | 248 |
| 192 | Drake Cutlass Steel | Bolon | C | Quantum Drive | 7.2 | 20 | 360.0 | 276 |
| 193 | Drake Cutlass Steel | Huracan | B | Quantum Drive | 7.2 | 20 | 360.0 | 304 |
| 194 | Esperia Prowler Utility | Crossfield | C | Quantum Drive | 7.5 | 21 | 357.1 | 203 |
| 195 | Esperia Prowler Utility | XL-1 | A | Quantum Drive | 7.5 | 21 | 357.1 | 264 |
| 196 | Esperia Prowler Utility | Yeager | B | Quantum Drive | 7.5 | 21 | 357.1 | 224 |
| 197 | Argo MOLE | Nova | C | Quantum Drive | 6.4 | 18 | 355.6 | 211 |
| 198 | Argo MOLE | Spicule | A | Quantum Drive | 6.4 | 18 | 355.6 | 274 |
| 199 | Argo MOLE | Bolt | B | Quantum Drive | 6.4 | 18 | 355.6 | 232 |
| 200 | Argo MOTH | Nova | C | Quantum Drive | 6.4 | 18 | 355.6 | 211 |
| 201 | Argo MOTH | Spicule | A | Quantum Drive | 6.4 | 18 | 355.6 | 274 |
| 202 | Argo MOTH | Bolt | B | Quantum Drive | 6.4 | 18 | 355.6 | 232 |
| 203 | Argo SRV | Nova | C | Quantum Drive | 6.4 | 18 | 355.6 | 211 |
| 204 | Argo SRV | Spicule | A | Quantum Drive | 6.4 | 18 | 355.6 | 274 |
| 205 | Argo SRV | Bolt | B | Quantum Drive | 6.4 | 18 | 355.6 | 232 |
| 206 | MISC Freelancer MAX | Nova | C | Quantum Drive | 6.4 | 18 | 355.6 | 211 |
| 207 | MISC Freelancer MAX | Spicule | A | Quantum Drive | 6.4 | 18 | 355.6 | 274 |
| 208 | MISC Freelancer MAX | Bolt | B | Quantum Drive | 6.4 | 18 | 355.6 | 232 |
| 209 | Aegis Redeemer | Nova | C | Quantum Drive | 6.3 | 18 | 350.0 | 211 |
| 210 | Aegis Redeemer | Spicule | A | Quantum Drive | 6.3 | 18 | 350.0 | 274 |
| 211 | Aegis Redeemer | Bolt | B | Quantum Drive | 6.3 | 18 | 350.0 | 232 |
| 212 | Aegis Retaliator | Yaluk | D | Quantum Drive | 7.0 | 20 | 350.0 | 248 |
| 213 | Aegis Retaliator | Bolon | C | Quantum Drive | 7.0 | 20 | 350.0 | 276 |
| 214 | Aegis Retaliator | Huracan | B | Quantum Drive | 7.0 | 20 | 350.0 | 304 |
| 215 | RSI Constellation Mk IV Phoenix | Yaluk | D | Quantum Drive | 7.0 | 20 | 350.0 | 248 |
| 216 | RSI Constellation Mk IV Phoenix | Bolon ★ | C | Quantum Drive | 7.0 | 20 | 350.0 | 276 |
| 217 | RSI Constellation Mk IV Phoenix | Huracan | B | Quantum Drive | 7.0 | 20 | 350.0 | 304 |
| 218 | RSI Constellation Mk IV Taurus | Cascade | D | Quantum Drive | 7.7 | 22 | 350.0 | 237 |
| 219 | RSI Constellation Mk IV Taurus | SparkFire | C | Quantum Drive | 7.7 | 22 | 350.0 | 301 |
| 220 | RSI Constellation Mk IV Taurus | Flash | B | Quantum Drive | 7.7 | 22 | 350.0 | 290 |
| 221 | RSI Constellation Mk IV Taurus | Hemera | A | Quantum Drive | 7.7 | 22 | 350.0 | 326 |
| 222 | RSI Constellation Mk IV Taurus | Sojourn | B | Quantum Drive | 7.7 | 22 | 350.0 | 262 |
| 223 | RSI Constellation Mk IV Taurus | SunFire | B | Quantum Drive | 7.7 | 22 | 350.0 | 331 |
| 224 | RSI Constellation Mk IV Taurus | Aither | B | Quantum Drive | 7.7 | 22 | 350.0 | 276 |
| 225 | RSI Constellation Mk IV Taurus | Torrent | C | Quantum Drive | 7.7 | 22 | 350.0 | 263 |
| 226 | RSI Constellation Mk IV Taurus | Khaos | C | Quantum Drive | 7.7 | 22 | 350.0 | 251 |
| 227 | RSI Constellation Mk IV Taurus | Quest | D | Quantum Drive | 7.7 | 22 | 350.0 | 214 |
| 228 | RSI Constellation Mk IV Taurus | Odyssey | C | Quantum Drive | 7.7 | 22 | 350.0 | 238 |
| 229 | Drake Cutlass Steel | Crossfield ★ | C | Quantum Drive | 7.2 | 21 | 342.9 | 203 |
| 230 | Drake Cutlass Steel | XL-1 | A | Quantum Drive | 7.2 | 21 | 342.9 | 264 |
| 231 | Drake Cutlass Steel | Yeager | B | Quantum Drive | 7.2 | 21 | 342.9 | 224 |
| 232 | Esperia Prowler Utility | Cascade | D | Quantum Drive | 7.5 | 22 | 340.9 | 237 |
| 233 | Esperia Prowler Utility | SparkFire | C | Quantum Drive | 7.5 | 22 | 340.9 | 301 |
| 234 | Esperia Prowler Utility | Flash | B | Quantum Drive | 7.5 | 22 | 340.9 | 290 |
| 235 | Esperia Prowler Utility | Hemera | A | Quantum Drive | 7.5 | 22 | 340.9 | 326 |
| 236 | Esperia Prowler Utility | Sojourn | B | Quantum Drive | 7.5 | 22 | 340.9 | 262 |
| 237 | Esperia Prowler Utility | SunFire | B | Quantum Drive | 7.5 | 22 | 340.9 | 331 |
| 238 | Esperia Prowler Utility | Aither | B | Quantum Drive | 7.5 | 22 | 340.9 | 276 |
| 239 | Esperia Prowler Utility | Torrent | C | Quantum Drive | 7.5 | 22 | 340.9 | 263 |
| 240 | Esperia Prowler Utility | Khaos | C | Quantum Drive | 7.5 | 22 | 340.9 | 251 |
| 241 | Esperia Prowler Utility | Quest | D | Quantum Drive | 7.5 | 22 | 340.9 | 214 |
| 242 | Esperia Prowler Utility | Odyssey | C | Quantum Drive | 7.5 | 22 | 340.9 | 238 |
| 243 | MISC Freelancer DUR | Yaluk | D | Quantum Drive | 6.7 | 20 | 335.0 | 248 |
| 244 | MISC Freelancer DUR | Bolon | C | Quantum Drive | 6.7 | 20 | 335.0 | 276 |
| 245 | MISC Freelancer DUR | Huracan | B | Quantum Drive | 6.7 | 20 | 335.0 | 304 |
| 246 | RSI Zeus Mk II ES | Yaluk | D | Quantum Drive | 6.7 | 20 | 335.0 | 248 |
| 247 | RSI Zeus Mk II ES | Bolon | C | Quantum Drive | 6.7 | 20 | 335.0 | 276 |
| 248 | RSI Zeus Mk II ES | Huracan | B | Quantum Drive | 6.7 | 20 | 335.0 | 304 |
| 249 | Aegis Retaliator | Crossfield ★ | C | Quantum Drive | 7.0 | 21 | 333.3 | 203 |
| 250 | Aegis Retaliator | XL-1 | A | Quantum Drive | 7.0 | 21 | 333.3 | 264 |
| 251 | Aegis Retaliator | Yeager | B | Quantum Drive | 7.0 | 21 | 333.3 | 224 |
| 252 | RSI Constellation Mk IV Phoenix | Crossfield | C | Quantum Drive | 7.0 | 21 | 333.3 | 203 |
| 253 | RSI Constellation Mk IV Phoenix | XL-1 | A | Quantum Drive | 7.0 | 21 | 333.3 | 264 |
| 254 | RSI Constellation Mk IV Phoenix | Yeager | B | Quantum Drive | 7.0 | 21 | 333.3 | 224 |
| 255 | Crusader A1 Spirit | Nova | C | Quantum Drive | 5.9 | 18 | 327.8 | 211 |
| 256 | Crusader A1 Spirit | Spicule | A | Quantum Drive | 5.9 | 18 | 327.8 | 274 |
| 257 | Crusader A1 Spirit | Bolt | B | Quantum Drive | 5.9 | 18 | 327.8 | 232 |
| 258 | Crusader Ares Star Fighter Inferno | Nova | C | Quantum Drive | 5.9 | 18 | 327.8 | 211 |
| 259 | Crusader Ares Star Fighter Inferno | Spicule | A | Quantum Drive | 5.9 | 18 | 327.8 | 274 |
| 260 | Crusader Ares Star Fighter Inferno | Bolt | B | Quantum Drive | 5.9 | 18 | 327.8 | 232 |
| 261 | Crusader Ares Star Fighter Ion | Nova | C | Quantum Drive | 5.9 | 18 | 327.8 | 211 |
| 262 | Crusader Ares Star Fighter Ion | Spicule | A | Quantum Drive | 5.9 | 18 | 327.8 | 274 |
| 263 | Crusader Ares Star Fighter Ion | Bolt | B | Quantum Drive | 5.9 | 18 | 327.8 | 232 |
| 264 | Crusader C1 Spirit | Nova | C | Quantum Drive | 5.9 | 18 | 327.8 | 211 |
| 265 | Crusader C1 Spirit | Spicule | A | Quantum Drive | 5.9 | 18 | 327.8 | 274 |
| 266 | Crusader C1 Spirit | Bolt | B | Quantum Drive | 5.9 | 18 | 327.8 | 232 |
| 267 | MISC Freelancer | Nova | C | Quantum Drive | 5.9 | 18 | 327.8 | 211 |
| 268 | MISC Freelancer | Spicule | A | Quantum Drive | 5.9 | 18 | 327.8 | 274 |
| 269 | MISC Freelancer | Bolt | B | Quantum Drive | 5.9 | 18 | 327.8 | 232 |
| 270 | MISC Freelancer MIS | Nova | C | Quantum Drive | 5.9 | 18 | 327.8 | 211 |
| 271 | MISC Freelancer MIS | Spicule | A | Quantum Drive | 5.9 | 18 | 327.8 | 274 |
| 272 | MISC Freelancer MIS | Bolt | B | Quantum Drive | 5.9 | 18 | 327.8 | 232 |
| 273 | Drake Cutlass Steel | Cascade | D | Quantum Drive | 7.2 | 22 | 327.3 | 237 |
| 274 | Drake Cutlass Steel | SparkFire | C | Quantum Drive | 7.2 | 22 | 327.3 | 301 |
| 275 | Drake Cutlass Steel | Flash | B | Quantum Drive | 7.2 | 22 | 327.3 | 290 |
| 276 | Drake Cutlass Steel | Hemera | A | Quantum Drive | 7.2 | 22 | 327.3 | 326 |
| 277 | Drake Cutlass Steel | Sojourn | B | Quantum Drive | 7.2 | 22 | 327.3 | 262 |
| 278 | Drake Cutlass Steel | SunFire | B | Quantum Drive | 7.2 | 22 | 327.3 | 331 |
| 279 | Drake Cutlass Steel | Aither | B | Quantum Drive | 7.2 | 22 | 327.3 | 276 |
| 280 | Drake Cutlass Steel | Torrent | C | Quantum Drive | 7.2 | 22 | 327.3 | 263 |
| 281 | Drake Cutlass Steel | Khaos | C | Quantum Drive | 7.2 | 22 | 327.3 | 251 |
| 282 | Drake Cutlass Steel | Quest | D | Quantum Drive | 7.2 | 22 | 327.3 | 214 |
| 283 | Drake Cutlass Steel | Odyssey | C | Quantum Drive | 7.2 | 22 | 327.3 | 238 |
| 284 | Argo MOLE | Yaluk | D | Quantum Drive | 6.4 | 20 | 320.0 | 248 |
| 285 | Argo MOLE | Bolon | C | Quantum Drive | 6.4 | 20 | 320.0 | 276 |
| 286 | Argo MOLE | Huracan ★ | B | Quantum Drive | 6.4 | 20 | 320.0 | 304 |
| 287 | Argo MOTH | Yaluk | D | Quantum Drive | 6.4 | 20 | 320.0 | 248 |
| 288 | Argo MOTH | Bolon | C | Quantum Drive | 6.4 | 20 | 320.0 | 276 |
| 289 | Argo MOTH | Huracan ★ | B | Quantum Drive | 6.4 | 20 | 320.0 | 304 |
| 290 | Argo SRV | Yaluk | D | Quantum Drive | 6.4 | 20 | 320.0 | 248 |
| 291 | Argo SRV | Bolon | C | Quantum Drive | 6.4 | 20 | 320.0 | 276 |
| 292 | Argo SRV | Huracan ★ | B | Quantum Drive | 6.4 | 20 | 320.0 | 304 |
| 293 | MISC Freelancer MAX | Yaluk | D | Quantum Drive | 6.4 | 20 | 320.0 | 248 |
| 294 | MISC Freelancer MAX | Bolon | C | Quantum Drive | 6.4 | 20 | 320.0 | 276 |
| 295 | MISC Freelancer MAX | Huracan | B | Quantum Drive | 6.4 | 20 | 320.0 | 304 |
| 296 | MISC Freelancer DUR | Crossfield | C | Quantum Drive | 6.7 | 21 | 319.0 | 203 |
| 297 | MISC Freelancer DUR | XL-1 | A | Quantum Drive | 6.7 | 21 | 319.0 | 264 |
| 298 | MISC Freelancer DUR | Yeager | B | Quantum Drive | 6.7 | 21 | 319.0 | 224 |
| 299 | RSI Zeus Mk II ES | Crossfield | C | Quantum Drive | 6.7 | 21 | 319.0 | 203 |
| 300 | RSI Zeus Mk II ES | XL-1 | A | Quantum Drive | 6.7 | 21 | 319.0 | 264 |
| 301 | RSI Zeus Mk II ES | Yeager | B | Quantum Drive | 6.7 | 21 | 319.0 | 224 |
| 302 | Aegis Retaliator | Cascade | D | Quantum Drive | 7.0 | 22 | 318.2 | 237 |
| 303 | Aegis Retaliator | SparkFire | C | Quantum Drive | 7.0 | 22 | 318.2 | 301 |
| 304 | Aegis Retaliator | Flash | B | Quantum Drive | 7.0 | 22 | 318.2 | 290 |
| 305 | Aegis Retaliator | Hemera | A | Quantum Drive | 7.0 | 22 | 318.2 | 326 |
| 306 | Aegis Retaliator | Sojourn | B | Quantum Drive | 7.0 | 22 | 318.2 | 262 |
| 307 | Aegis Retaliator | SunFire | B | Quantum Drive | 7.0 | 22 | 318.2 | 331 |
| 308 | Aegis Retaliator | Aither | B | Quantum Drive | 7.0 | 22 | 318.2 | 276 |
| 309 | Aegis Retaliator | Torrent | C | Quantum Drive | 7.0 | 22 | 318.2 | 263 |
| 310 | Aegis Retaliator | Khaos | C | Quantum Drive | 7.0 | 22 | 318.2 | 251 |
| 311 | Aegis Retaliator | Quest | D | Quantum Drive | 7.0 | 22 | 318.2 | 214 |
| 312 | Aegis Retaliator | Odyssey | C | Quantum Drive | 7.0 | 22 | 318.2 | 238 |
| 313 | RSI Constellation Mk IV Phoenix | Cascade | D | Quantum Drive | 7.0 | 22 | 318.2 | 237 |
| 314 | RSI Constellation Mk IV Phoenix | SparkFire | C | Quantum Drive | 7.0 | 22 | 318.2 | 301 |
| 315 | RSI Constellation Mk IV Phoenix | Flash | B | Quantum Drive | 7.0 | 22 | 318.2 | 290 |
| 316 | RSI Constellation Mk IV Phoenix | Hemera | A | Quantum Drive | 7.0 | 22 | 318.2 | 326 |
| 317 | RSI Constellation Mk IV Phoenix | Sojourn | B | Quantum Drive | 7.0 | 22 | 318.2 | 262 |
| 318 | RSI Constellation Mk IV Phoenix | SunFire | B | Quantum Drive | 7.0 | 22 | 318.2 | 331 |
| 319 | RSI Constellation Mk IV Phoenix | Aither | B | Quantum Drive | 7.0 | 22 | 318.2 | 276 |
| 320 | RSI Constellation Mk IV Phoenix | Torrent | C | Quantum Drive | 7.0 | 22 | 318.2 | 263 |
| 321 | RSI Constellation Mk IV Phoenix | Khaos | C | Quantum Drive | 7.0 | 22 | 318.2 | 251 |
| 322 | RSI Constellation Mk IV Phoenix | Quest | D | Quantum Drive | 7.0 | 22 | 318.2 | 214 |
| 323 | RSI Constellation Mk IV Phoenix | Odyssey | C | Quantum Drive | 7.0 | 22 | 318.2 | 238 |
| 324 | Aegis Redeemer | Yaluk | D | Quantum Drive | 6.3 | 20 | 315.0 | 248 |
| 325 | Aegis Redeemer | Bolon | C | Quantum Drive | 6.3 | 20 | 315.0 | 276 |
| 326 | Aegis Redeemer | Huracan | B | Quantum Drive | 6.3 | 20 | 315.0 | 304 |
| 327 | Aegis Vanguard Harbinger | Nova | C | Quantum Drive | 5.5 | 18 | 305.6 | 211 |
| 328 | Aegis Vanguard Harbinger | Spicule | A | Quantum Drive | 5.5 | 18 | 305.6 | 274 |
| 329 | Aegis Vanguard Harbinger | Bolt | B | Quantum Drive | 5.5 | 18 | 305.6 | 232 |
| 330 | Aegis Vanguard Sentinel | Nova ★ | C | Quantum Drive | 5.5 | 18 | 305.6 | 211 |
| 331 | Aegis Vanguard Sentinel | Spicule | A | Quantum Drive | 5.5 | 18 | 305.6 | 274 |
| 332 | Aegis Vanguard Sentinel | Bolt | B | Quantum Drive | 5.5 | 18 | 305.6 | 232 |
| 333 | Aegis Vanguard Warden | Nova | C | Quantum Drive | 5.5 | 18 | 305.6 | 211 |
| 334 | Aegis Vanguard Warden | Spicule | A | Quantum Drive | 5.5 | 18 | 305.6 | 274 |
| 335 | Aegis Vanguard Warden | Bolt | B | Quantum Drive | 5.5 | 18 | 305.6 | 232 |
| 336 | Argo MOLE | Crossfield | C | Quantum Drive | 6.4 | 21 | 304.8 | 203 |
| 337 | Argo MOLE | XL-1 | A | Quantum Drive | 6.4 | 21 | 304.8 | 264 |
| 338 | Argo MOLE | Yeager | B | Quantum Drive | 6.4 | 21 | 304.8 | 224 |
| 339 | Argo MOTH | Crossfield | C | Quantum Drive | 6.4 | 21 | 304.8 | 203 |
| 340 | Argo MOTH | XL-1 | A | Quantum Drive | 6.4 | 21 | 304.8 | 264 |
| 341 | Argo MOTH | Yeager | B | Quantum Drive | 6.4 | 21 | 304.8 | 224 |
| 342 | Argo SRV | Crossfield | C | Quantum Drive | 6.4 | 21 | 304.8 | 203 |
| 343 | Argo SRV | XL-1 | A | Quantum Drive | 6.4 | 21 | 304.8 | 264 |
| 344 | Argo SRV | Yeager | B | Quantum Drive | 6.4 | 21 | 304.8 | 224 |
| 345 | MISC Freelancer MAX | Crossfield | C | Quantum Drive | 6.4 | 21 | 304.8 | 203 |
| 346 | MISC Freelancer MAX | XL-1 | A | Quantum Drive | 6.4 | 21 | 304.8 | 264 |
| 347 | MISC Freelancer MAX | Yeager | B | Quantum Drive | 6.4 | 21 | 304.8 | 224 |
| 348 | MISC Freelancer DUR | Cascade | D | Quantum Drive | 6.7 | 22 | 304.5 | 237 |
| 349 | MISC Freelancer DUR | SparkFire | C | Quantum Drive | 6.7 | 22 | 304.5 | 301 |
| 350 | MISC Freelancer DUR | Flash | B | Quantum Drive | 6.7 | 22 | 304.5 | 290 |
| 351 | MISC Freelancer DUR | Hemera | A | Quantum Drive | 6.7 | 22 | 304.5 | 326 |
| 352 | MISC Freelancer DUR | Sojourn | B | Quantum Drive | 6.7 | 22 | 304.5 | 262 |
| 353 | MISC Freelancer DUR | SunFire | B | Quantum Drive | 6.7 | 22 | 304.5 | 331 |
| 354 | MISC Freelancer DUR | Aither | B | Quantum Drive | 6.7 | 22 | 304.5 | 276 |
| 355 | MISC Freelancer DUR | Torrent | C | Quantum Drive | 6.7 | 22 | 304.5 | 263 |
| 356 | MISC Freelancer DUR | Khaos | C | Quantum Drive | 6.7 | 22 | 304.5 | 251 |
| 357 | MISC Freelancer DUR | Quest | D | Quantum Drive | 6.7 | 22 | 304.5 | 214 |
| 358 | MISC Freelancer DUR | Odyssey ★ | C | Quantum Drive | 6.7 | 22 | 304.5 | 238 |
| 359 | RSI Zeus Mk II ES | Cascade | D | Quantum Drive | 6.7 | 22 | 304.5 | 237 |
| 360 | RSI Zeus Mk II ES | SparkFire | C | Quantum Drive | 6.7 | 22 | 304.5 | 301 |
| 361 | RSI Zeus Mk II ES | Flash | B | Quantum Drive | 6.7 | 22 | 304.5 | 290 |
| 362 | RSI Zeus Mk II ES | Hemera | A | Quantum Drive | 6.7 | 22 | 304.5 | 326 |
| 363 | RSI Zeus Mk II ES | Sojourn | B | Quantum Drive | 6.7 | 22 | 304.5 | 262 |
| 364 | RSI Zeus Mk II ES | SunFire | B | Quantum Drive | 6.7 | 22 | 304.5 | 331 |
| 365 | RSI Zeus Mk II ES | Aither | B | Quantum Drive | 6.7 | 22 | 304.5 | 276 |
| 366 | RSI Zeus Mk II ES | Torrent | C | Quantum Drive | 6.7 | 22 | 304.5 | 263 |
| 367 | RSI Zeus Mk II ES | Khaos ★ | C | Quantum Drive | 6.7 | 22 | 304.5 | 251 |
| 368 | RSI Zeus Mk II ES | Quest | D | Quantum Drive | 6.7 | 22 | 304.5 | 214 |
| 369 | RSI Zeus Mk II ES | Odyssey | C | Quantum Drive | 6.7 | 22 | 304.5 | 238 |
| 370 | Aegis Redeemer | Crossfield ★ | C | Quantum Drive | 6.3 | 21 | 300.0 | 203 |
| 371 | Aegis Redeemer | XL-1 | A | Quantum Drive | 6.3 | 21 | 300.0 | 264 |
| 372 | Aegis Redeemer | Yeager | B | Quantum Drive | 6.3 | 21 | 300.0 | 224 |
| 373 | Crusader A1 Spirit | Yaluk | D | Quantum Drive | 5.9 | 20 | 295.0 | 248 |
| 374 | Crusader A1 Spirit | Bolon | C | Quantum Drive | 5.9 | 20 | 295.0 | 276 |
| 375 | Crusader A1 Spirit | Huracan | B | Quantum Drive | 5.9 | 20 | 295.0 | 304 |
| 376 | Crusader Ares Star Fighter Inferno | Yaluk | D | Quantum Drive | 5.9 | 20 | 295.0 | 248 |
| 377 | Crusader Ares Star Fighter Inferno | Bolon | C | Quantum Drive | 5.9 | 20 | 295.0 | 276 |
| 378 | Crusader Ares Star Fighter Inferno | Huracan | B | Quantum Drive | 5.9 | 20 | 295.0 | 304 |
| 379 | Crusader Ares Star Fighter Ion | Yaluk | D | Quantum Drive | 5.9 | 20 | 295.0 | 248 |
| 380 | Crusader Ares Star Fighter Ion | Bolon | C | Quantum Drive | 5.9 | 20 | 295.0 | 276 |
| 381 | Crusader Ares Star Fighter Ion | Huracan | B | Quantum Drive | 5.9 | 20 | 295.0 | 304 |
| 382 | Crusader C1 Spirit | Yaluk | D | Quantum Drive | 5.9 | 20 | 295.0 | 248 |
| 383 | Crusader C1 Spirit | Bolon | C | Quantum Drive | 5.9 | 20 | 295.0 | 276 |
| 384 | Crusader C1 Spirit | Huracan | B | Quantum Drive | 5.9 | 20 | 295.0 | 304 |
| 385 | MISC Freelancer | Yaluk | D | Quantum Drive | 5.9 | 20 | 295.0 | 248 |
| 386 | MISC Freelancer | Bolon | C | Quantum Drive | 5.9 | 20 | 295.0 | 276 |
| 387 | MISC Freelancer | Huracan | B | Quantum Drive | 5.9 | 20 | 295.0 | 304 |
| 388 | MISC Freelancer MIS | Yaluk | D | Quantum Drive | 5.9 | 20 | 295.0 | 248 |
| 389 | MISC Freelancer MIS | Bolon | C | Quantum Drive | 5.9 | 20 | 295.0 | 276 |
| 390 | MISC Freelancer MIS | Huracan | B | Quantum Drive | 5.9 | 20 | 295.0 | 304 |
| 391 | Argo MOLE | Cascade | D | Quantum Drive | 6.4 | 22 | 290.9 | 237 |
| 392 | Argo MOLE | SparkFire | C | Quantum Drive | 6.4 | 22 | 290.9 | 301 |
| 393 | Argo MOLE | Flash | B | Quantum Drive | 6.4 | 22 | 290.9 | 290 |
| 394 | Argo MOLE | Hemera | A | Quantum Drive | 6.4 | 22 | 290.9 | 326 |
| 395 | Argo MOLE | Sojourn | B | Quantum Drive | 6.4 | 22 | 290.9 | 262 |
| 396 | Argo MOLE | SunFire | B | Quantum Drive | 6.4 | 22 | 290.9 | 331 |
| 397 | Argo MOLE | Aither | B | Quantum Drive | 6.4 | 22 | 290.9 | 276 |
| 398 | Argo MOLE | Torrent | C | Quantum Drive | 6.4 | 22 | 290.9 | 263 |
| 399 | Argo MOLE | Khaos | C | Quantum Drive | 6.4 | 22 | 290.9 | 251 |
| 400 | Argo MOLE | Quest | D | Quantum Drive | 6.4 | 22 | 290.9 | 214 |
| 401 | Argo MOLE | Odyssey | C | Quantum Drive | 6.4 | 22 | 290.9 | 238 |
| 402 | Argo MOTH | Cascade | D | Quantum Drive | 6.4 | 22 | 290.9 | 237 |
| 403 | Argo MOTH | SparkFire | C | Quantum Drive | 6.4 | 22 | 290.9 | 301 |
| 404 | Argo MOTH | Flash | B | Quantum Drive | 6.4 | 22 | 290.9 | 290 |
| 405 | Argo MOTH | Hemera | A | Quantum Drive | 6.4 | 22 | 290.9 | 326 |
| 406 | Argo MOTH | Sojourn | B | Quantum Drive | 6.4 | 22 | 290.9 | 262 |
| 407 | Argo MOTH | SunFire | B | Quantum Drive | 6.4 | 22 | 290.9 | 331 |
| 408 | Argo MOTH | Aither | B | Quantum Drive | 6.4 | 22 | 290.9 | 276 |
| 409 | Argo MOTH | Torrent | C | Quantum Drive | 6.4 | 22 | 290.9 | 263 |
| 410 | Argo MOTH | Khaos | C | Quantum Drive | 6.4 | 22 | 290.9 | 251 |
| 411 | Argo MOTH | Quest | D | Quantum Drive | 6.4 | 22 | 290.9 | 214 |
| 412 | Argo MOTH | Odyssey | C | Quantum Drive | 6.4 | 22 | 290.9 | 238 |
| 413 | Argo SRV | Cascade | D | Quantum Drive | 6.4 | 22 | 290.9 | 237 |
| 414 | Argo SRV | SparkFire | C | Quantum Drive | 6.4 | 22 | 290.9 | 301 |
| 415 | Argo SRV | Flash | B | Quantum Drive | 6.4 | 22 | 290.9 | 290 |
| 416 | Argo SRV | Hemera | A | Quantum Drive | 6.4 | 22 | 290.9 | 326 |
| 417 | Argo SRV | Sojourn | B | Quantum Drive | 6.4 | 22 | 290.9 | 262 |
| 418 | Argo SRV | SunFire | B | Quantum Drive | 6.4 | 22 | 290.9 | 331 |
| 419 | Argo SRV | Aither | B | Quantum Drive | 6.4 | 22 | 290.9 | 276 |
| 420 | Argo SRV | Torrent | C | Quantum Drive | 6.4 | 22 | 290.9 | 263 |
| 421 | Argo SRV | Khaos | C | Quantum Drive | 6.4 | 22 | 290.9 | 251 |
| 422 | Argo SRV | Quest | D | Quantum Drive | 6.4 | 22 | 290.9 | 214 |
| 423 | Argo SRV | Odyssey | C | Quantum Drive | 6.4 | 22 | 290.9 | 238 |
| 424 | MISC Freelancer MAX | Cascade | D | Quantum Drive | 6.4 | 22 | 290.9 | 237 |
| 425 | MISC Freelancer MAX | SparkFire | C | Quantum Drive | 6.4 | 22 | 290.9 | 301 |
| 426 | MISC Freelancer MAX | Flash | B | Quantum Drive | 6.4 | 22 | 290.9 | 290 |
| 427 | MISC Freelancer MAX | Hemera | A | Quantum Drive | 6.4 | 22 | 290.9 | 326 |
| 428 | MISC Freelancer MAX | Sojourn | B | Quantum Drive | 6.4 | 22 | 290.9 | 262 |
| 429 | MISC Freelancer MAX | SunFire | B | Quantum Drive | 6.4 | 22 | 290.9 | 331 |
| 430 | MISC Freelancer MAX | Aither | B | Quantum Drive | 6.4 | 22 | 290.9 | 276 |
| 431 | MISC Freelancer MAX | Torrent | C | Quantum Drive | 6.4 | 22 | 290.9 | 263 |
| 432 | MISC Freelancer MAX | Khaos | C | Quantum Drive | 6.4 | 22 | 290.9 | 251 |
| 433 | MISC Freelancer MAX | Quest | D | Quantum Drive | 6.4 | 22 | 290.9 | 214 |
| 434 | MISC Freelancer MAX | Odyssey ★ | C | Quantum Drive | 6.4 | 22 | 290.9 | 238 |
| 435 | Aegis Redeemer | Cascade | D | Quantum Drive | 6.3 | 22 | 286.4 | 237 |
| 436 | Aegis Redeemer | SparkFire | C | Quantum Drive | 6.3 | 22 | 286.4 | 301 |
| 437 | Aegis Redeemer | Flash | B | Quantum Drive | 6.3 | 22 | 286.4 | 290 |
| 438 | Aegis Redeemer | Hemera | A | Quantum Drive | 6.3 | 22 | 286.4 | 326 |
| 439 | Aegis Redeemer | Sojourn | B | Quantum Drive | 6.3 | 22 | 286.4 | 262 |
| 440 | Aegis Redeemer | SunFire | B | Quantum Drive | 6.3 | 22 | 286.4 | 331 |
| 441 | Aegis Redeemer | Aither | B | Quantum Drive | 6.3 | 22 | 286.4 | 276 |
| 442 | Aegis Redeemer | Torrent | C | Quantum Drive | 6.3 | 22 | 286.4 | 263 |
| 443 | Aegis Redeemer | Khaos | C | Quantum Drive | 6.3 | 22 | 286.4 | 251 |
| 444 | Aegis Redeemer | Quest | D | Quantum Drive | 6.3 | 22 | 286.4 | 214 |
| 445 | Aegis Redeemer | Odyssey | C | Quantum Drive | 6.3 | 22 | 286.4 | 238 |
| 446 | Aegis Vanguard Hoplite | Nova | C | Quantum Drive | 5.1 | 18 | 283.3 | 211 |
| 447 | Aegis Vanguard Hoplite | Spicule | A | Quantum Drive | 5.1 | 18 | 283.3 | 274 |
| 448 | Aegis Vanguard Hoplite | Bolt | B | Quantum Drive | 5.1 | 18 | 283.3 | 232 |
| 449 | Crusader A1 Spirit | Crossfield | C | Quantum Drive | 5.9 | 21 | 281.0 | 203 |
| 450 | Crusader A1 Spirit | XL-1 | A | Quantum Drive | 5.9 | 21 | 281.0 | 264 |
| 451 | Crusader A1 Spirit | Yeager ★ | B | Quantum Drive | 5.9 | 21 | 281.0 | 224 |
| 452 | Crusader Ares Star Fighter Inferno | Crossfield ★ | C | Quantum Drive | 5.9 | 21 | 281.0 | 203 |
| 453 | Crusader Ares Star Fighter Inferno | XL-1 | A | Quantum Drive | 5.9 | 21 | 281.0 | 264 |
| 454 | Crusader Ares Star Fighter Inferno | Yeager | B | Quantum Drive | 5.9 | 21 | 281.0 | 224 |
| 455 | Crusader Ares Star Fighter Ion | Crossfield ★ | C | Quantum Drive | 5.9 | 21 | 281.0 | 203 |
| 456 | Crusader Ares Star Fighter Ion | XL-1 | A | Quantum Drive | 5.9 | 21 | 281.0 | 264 |
| 457 | Crusader Ares Star Fighter Ion | Yeager | B | Quantum Drive | 5.9 | 21 | 281.0 | 224 |
| 458 | Crusader C1 Spirit | Crossfield | C | Quantum Drive | 5.9 | 21 | 281.0 | 203 |
| 459 | Crusader C1 Spirit | XL-1 | A | Quantum Drive | 5.9 | 21 | 281.0 | 264 |
| 460 | Crusader C1 Spirit | Yeager ★ | B | Quantum Drive | 5.9 | 21 | 281.0 | 224 |
| 461 | MISC Freelancer | Crossfield | C | Quantum Drive | 5.9 | 21 | 281.0 | 203 |
| 462 | MISC Freelancer | XL-1 | A | Quantum Drive | 5.9 | 21 | 281.0 | 264 |
| 463 | MISC Freelancer | Yeager | B | Quantum Drive | 5.9 | 21 | 281.0 | 224 |
| 464 | MISC Freelancer MIS | Crossfield ★ | C | Quantum Drive | 5.9 | 21 | 281.0 | 203 |
| 465 | MISC Freelancer MIS | XL-1 | A | Quantum Drive | 5.9 | 21 | 281.0 | 264 |
| 466 | MISC Freelancer MIS | Yeager | B | Quantum Drive | 5.9 | 21 | 281.0 | 224 |
| 467 | Aegis Vanguard Harbinger | Yaluk | D | Quantum Drive | 5.5 | 20 | 275.0 | 248 |
| 468 | Aegis Vanguard Harbinger | Bolon | C | Quantum Drive | 5.5 | 20 | 275.0 | 276 |
| 469 | Aegis Vanguard Harbinger | Huracan | B | Quantum Drive | 5.5 | 20 | 275.0 | 304 |
| 470 | Aegis Vanguard Sentinel | Yaluk | D | Quantum Drive | 5.5 | 20 | 275.0 | 248 |
| 471 | Aegis Vanguard Sentinel | Bolon | C | Quantum Drive | 5.5 | 20 | 275.0 | 276 |
| 472 | Aegis Vanguard Sentinel | Huracan | B | Quantum Drive | 5.5 | 20 | 275.0 | 304 |
| 473 | Aegis Vanguard Warden | Yaluk | D | Quantum Drive | 5.5 | 20 | 275.0 | 248 |
| 474 | Aegis Vanguard Warden | Bolon | C | Quantum Drive | 5.5 | 20 | 275.0 | 276 |
| 475 | Aegis Vanguard Warden | Huracan | B | Quantum Drive | 5.5 | 20 | 275.0 | 304 |
| 476 | Crusader A1 Spirit | Cascade | D | Quantum Drive | 5.9 | 22 | 268.2 | 237 |
| 477 | Crusader A1 Spirit | SparkFire | C | Quantum Drive | 5.9 | 22 | 268.2 | 301 |
| 478 | Crusader A1 Spirit | Flash | B | Quantum Drive | 5.9 | 22 | 268.2 | 290 |
| 479 | Crusader A1 Spirit | Hemera | A | Quantum Drive | 5.9 | 22 | 268.2 | 326 |
| 480 | Crusader A1 Spirit | Sojourn | B | Quantum Drive | 5.9 | 22 | 268.2 | 262 |
| 481 | Crusader A1 Spirit | SunFire | B | Quantum Drive | 5.9 | 22 | 268.2 | 331 |
| 482 | Crusader A1 Spirit | Aither | B | Quantum Drive | 5.9 | 22 | 268.2 | 276 |
| 483 | Crusader A1 Spirit | Torrent | C | Quantum Drive | 5.9 | 22 | 268.2 | 263 |
| 484 | Crusader A1 Spirit | Khaos | C | Quantum Drive | 5.9 | 22 | 268.2 | 251 |
| 485 | Crusader A1 Spirit | Quest | D | Quantum Drive | 5.9 | 22 | 268.2 | 214 |
| 486 | Crusader A1 Spirit | Odyssey | C | Quantum Drive | 5.9 | 22 | 268.2 | 238 |
| 487 | Crusader Ares Star Fighter Inferno | Cascade | D | Quantum Drive | 5.9 | 22 | 268.2 | 237 |
| 488 | Crusader Ares Star Fighter Inferno | SparkFire | C | Quantum Drive | 5.9 | 22 | 268.2 | 301 |
| 489 | Crusader Ares Star Fighter Inferno | Flash | B | Quantum Drive | 5.9 | 22 | 268.2 | 290 |
| 490 | Crusader Ares Star Fighter Inferno | Hemera | A | Quantum Drive | 5.9 | 22 | 268.2 | 326 |
| 491 | Crusader Ares Star Fighter Inferno | Sojourn | B | Quantum Drive | 5.9 | 22 | 268.2 | 262 |
| 492 | Crusader Ares Star Fighter Inferno | SunFire | B | Quantum Drive | 5.9 | 22 | 268.2 | 331 |
| 493 | Crusader Ares Star Fighter Inferno | Aither | B | Quantum Drive | 5.9 | 22 | 268.2 | 276 |
| 494 | Crusader Ares Star Fighter Inferno | Torrent | C | Quantum Drive | 5.9 | 22 | 268.2 | 263 |
| 495 | Crusader Ares Star Fighter Inferno | Khaos | C | Quantum Drive | 5.9 | 22 | 268.2 | 251 |
| 496 | Crusader Ares Star Fighter Inferno | Quest | D | Quantum Drive | 5.9 | 22 | 268.2 | 214 |
| 497 | Crusader Ares Star Fighter Inferno | Odyssey | C | Quantum Drive | 5.9 | 22 | 268.2 | 238 |
| 498 | Crusader Ares Star Fighter Ion | Cascade | D | Quantum Drive | 5.9 | 22 | 268.2 | 237 |
| 499 | Crusader Ares Star Fighter Ion | SparkFire | C | Quantum Drive | 5.9 | 22 | 268.2 | 301 |
| 500 | Crusader Ares Star Fighter Ion | Flash | B | Quantum Drive | 5.9 | 22 | 268.2 | 290 |
| 501 | Crusader Ares Star Fighter Ion | Hemera | A | Quantum Drive | 5.9 | 22 | 268.2 | 326 |
| 502 | Crusader Ares Star Fighter Ion | Sojourn | B | Quantum Drive | 5.9 | 22 | 268.2 | 262 |
| 503 | Crusader Ares Star Fighter Ion | SunFire | B | Quantum Drive | 5.9 | 22 | 268.2 | 331 |
| 504 | Crusader Ares Star Fighter Ion | Aither | B | Quantum Drive | 5.9 | 22 | 268.2 | 276 |
| 505 | Crusader Ares Star Fighter Ion | Torrent | C | Quantum Drive | 5.9 | 22 | 268.2 | 263 |
| 506 | Crusader Ares Star Fighter Ion | Khaos | C | Quantum Drive | 5.9 | 22 | 268.2 | 251 |
| 507 | Crusader Ares Star Fighter Ion | Quest | D | Quantum Drive | 5.9 | 22 | 268.2 | 214 |
| 508 | Crusader Ares Star Fighter Ion | Odyssey | C | Quantum Drive | 5.9 | 22 | 268.2 | 238 |
| 509 | Crusader C1 Spirit | Cascade | D | Quantum Drive | 5.9 | 22 | 268.2 | 237 |
| 510 | Crusader C1 Spirit | SparkFire | C | Quantum Drive | 5.9 | 22 | 268.2 | 301 |
| 511 | Crusader C1 Spirit | Flash | B | Quantum Drive | 5.9 | 22 | 268.2 | 290 |
| 512 | Crusader C1 Spirit | Hemera | A | Quantum Drive | 5.9 | 22 | 268.2 | 326 |
| 513 | Crusader C1 Spirit | Sojourn | B | Quantum Drive | 5.9 | 22 | 268.2 | 262 |
| 514 | Crusader C1 Spirit | SunFire | B | Quantum Drive | 5.9 | 22 | 268.2 | 331 |
| 515 | Crusader C1 Spirit | Aither | B | Quantum Drive | 5.9 | 22 | 268.2 | 276 |
| 516 | Crusader C1 Spirit | Torrent | C | Quantum Drive | 5.9 | 22 | 268.2 | 263 |
| 517 | Crusader C1 Spirit | Khaos | C | Quantum Drive | 5.9 | 22 | 268.2 | 251 |
| 518 | Crusader C1 Spirit | Quest | D | Quantum Drive | 5.9 | 22 | 268.2 | 214 |
| 519 | Crusader C1 Spirit | Odyssey | C | Quantum Drive | 5.9 | 22 | 268.2 | 238 |
| 520 | MISC Freelancer | Cascade | D | Quantum Drive | 5.9 | 22 | 268.2 | 237 |
| 521 | MISC Freelancer | SparkFire | C | Quantum Drive | 5.9 | 22 | 268.2 | 301 |
| 522 | MISC Freelancer | Flash | B | Quantum Drive | 5.9 | 22 | 268.2 | 290 |
| 523 | MISC Freelancer | Hemera | A | Quantum Drive | 5.9 | 22 | 268.2 | 326 |
| 524 | MISC Freelancer | Sojourn | B | Quantum Drive | 5.9 | 22 | 268.2 | 262 |
| 525 | MISC Freelancer | SunFire | B | Quantum Drive | 5.9 | 22 | 268.2 | 331 |
| 526 | MISC Freelancer | Aither | B | Quantum Drive | 5.9 | 22 | 268.2 | 276 |
| 527 | MISC Freelancer | Torrent | C | Quantum Drive | 5.9 | 22 | 268.2 | 263 |
| 528 | MISC Freelancer | Khaos | C | Quantum Drive | 5.9 | 22 | 268.2 | 251 |
| 529 | MISC Freelancer | Quest | D | Quantum Drive | 5.9 | 22 | 268.2 | 214 |
| 530 | MISC Freelancer | Odyssey ★ | C | Quantum Drive | 5.9 | 22 | 268.2 | 238 |
| 531 | MISC Freelancer MIS | Cascade | D | Quantum Drive | 5.9 | 22 | 268.2 | 237 |
| 532 | MISC Freelancer MIS | SparkFire | C | Quantum Drive | 5.9 | 22 | 268.2 | 301 |
| 533 | MISC Freelancer MIS | Flash | B | Quantum Drive | 5.9 | 22 | 268.2 | 290 |
| 534 | MISC Freelancer MIS | Hemera | A | Quantum Drive | 5.9 | 22 | 268.2 | 326 |
| 535 | MISC Freelancer MIS | Sojourn | B | Quantum Drive | 5.9 | 22 | 268.2 | 262 |
| 536 | MISC Freelancer MIS | SunFire | B | Quantum Drive | 5.9 | 22 | 268.2 | 331 |
| 537 | MISC Freelancer MIS | Aither | B | Quantum Drive | 5.9 | 22 | 268.2 | 276 |
| 538 | MISC Freelancer MIS | Torrent | C | Quantum Drive | 5.9 | 22 | 268.2 | 263 |
| 539 | MISC Freelancer MIS | Khaos | C | Quantum Drive | 5.9 | 22 | 268.2 | 251 |
| 540 | MISC Freelancer MIS | Quest | D | Quantum Drive | 5.9 | 22 | 268.2 | 214 |
| 541 | MISC Freelancer MIS | Odyssey | C | Quantum Drive | 5.9 | 22 | 268.2 | 238 |
| 542 | Aegis Vanguard Harbinger | Crossfield | C | Quantum Drive | 5.5 | 21 | 261.9 | 203 |
| 543 | Aegis Vanguard Harbinger | XL-1 | A | Quantum Drive | 5.5 | 21 | 261.9 | 264 |
| 544 | Aegis Vanguard Harbinger | Yeager ★ | B | Quantum Drive | 5.5 | 21 | 261.9 | 224 |
| 545 | Aegis Vanguard Sentinel | Crossfield | C | Quantum Drive | 5.5 | 21 | 261.9 | 203 |
| 546 | Aegis Vanguard Sentinel | XL-1 | A | Quantum Drive | 5.5 | 21 | 261.9 | 264 |
| 547 | Aegis Vanguard Sentinel | Yeager | B | Quantum Drive | 5.5 | 21 | 261.9 | 224 |
| 548 | Aegis Vanguard Warden | Crossfield ★ | C | Quantum Drive | 5.5 | 21 | 261.9 | 203 |
| 549 | Aegis Vanguard Warden | XL-1 | A | Quantum Drive | 5.5 | 21 | 261.9 | 264 |
| 550 | Aegis Vanguard Warden | Yeager | B | Quantum Drive | 5.5 | 21 | 261.9 | 224 |
| 551 | Drake Cutlass Black | Nova | C | Quantum Drive | 4.6 | 18 | 255.6 | 211 |
| 552 | Drake Cutlass Black | Spicule | A | Quantum Drive | 4.6 | 18 | 255.6 | 274 |
| 553 | Drake Cutlass Black | Bolt | B | Quantum Drive | 4.6 | 18 | 255.6 | 232 |
| 554 | Drake Cutlass Blue | Nova | C | Quantum Drive | 4.6 | 18 | 255.6 | 211 |
| 555 | Drake Cutlass Blue | Spicule | A | Quantum Drive | 4.6 | 18 | 255.6 | 274 |
| 556 | Drake Cutlass Blue | Bolt | B | Quantum Drive | 4.6 | 18 | 255.6 | 232 |
| 557 | Drake Cutlass Red | Nova | C | Quantum Drive | 4.6 | 18 | 255.6 | 211 |
| 558 | Drake Cutlass Red | Spicule | A | Quantum Drive | 4.6 | 18 | 255.6 | 274 |
| 559 | Drake Cutlass Red | Bolt | B | Quantum Drive | 4.6 | 18 | 255.6 | 232 |
| 560 | Esperia Stinger | Nova | C | Quantum Drive | 4.6 | 18 | 255.6 | 211 |
| 561 | Esperia Stinger | Spicule | A | Quantum Drive | 4.6 | 18 | 255.6 | 274 |
| 562 | Esperia Stinger | Bolt | B | Quantum Drive | 4.6 | 18 | 255.6 | 232 |
| 563 | Mirai Guardian | Nova | C | Quantum Drive | 4.6 | 18 | 255.6 | 211 |
| 564 | Mirai Guardian | Spicule | A | Quantum Drive | 4.6 | 18 | 255.6 | 274 |
| 565 | Mirai Guardian | Bolt | B | Quantum Drive | 4.6 | 18 | 255.6 | 232 |
| 566 | Mirai Guardian MX | Nova | C | Quantum Drive | 4.6 | 18 | 255.6 | 211 |
| 567 | Mirai Guardian MX | Spicule | A | Quantum Drive | 4.6 | 18 | 255.6 | 274 |
| 568 | Mirai Guardian MX | Bolt | B | Quantum Drive | 4.6 | 18 | 255.6 | 232 |
| 569 | Aegis Vanguard Hoplite | Yaluk | D | Quantum Drive | 5.1 | 20 | 255.0 | 248 |
| 570 | Aegis Vanguard Hoplite | Bolon | C | Quantum Drive | 5.1 | 20 | 255.0 | 276 |
| 571 | Aegis Vanguard Hoplite | Huracan | B | Quantum Drive | 5.1 | 20 | 255.0 | 304 |
| 572 | Aegis Vanguard Harbinger | Cascade | D | Quantum Drive | 5.5 | 22 | 250.0 | 237 |
| 573 | Aegis Vanguard Harbinger | SparkFire | C | Quantum Drive | 5.5 | 22 | 250.0 | 301 |
| 574 | Aegis Vanguard Harbinger | Flash | B | Quantum Drive | 5.5 | 22 | 250.0 | 290 |
| 575 | Aegis Vanguard Harbinger | Hemera | A | Quantum Drive | 5.5 | 22 | 250.0 | 326 |
| 576 | Aegis Vanguard Harbinger | Sojourn | B | Quantum Drive | 5.5 | 22 | 250.0 | 262 |
| 577 | Aegis Vanguard Harbinger | SunFire | B | Quantum Drive | 5.5 | 22 | 250.0 | 331 |
| 578 | Aegis Vanguard Harbinger | Aither | B | Quantum Drive | 5.5 | 22 | 250.0 | 276 |
| 579 | Aegis Vanguard Harbinger | Torrent | C | Quantum Drive | 5.5 | 22 | 250.0 | 263 |
| 580 | Aegis Vanguard Harbinger | Khaos | C | Quantum Drive | 5.5 | 22 | 250.0 | 251 |
| 581 | Aegis Vanguard Harbinger | Quest | D | Quantum Drive | 5.5 | 22 | 250.0 | 214 |
| 582 | Aegis Vanguard Harbinger | Odyssey | C | Quantum Drive | 5.5 | 22 | 250.0 | 238 |
| 583 | Aegis Vanguard Sentinel | Cascade | D | Quantum Drive | 5.5 | 22 | 250.0 | 237 |
| 584 | Aegis Vanguard Sentinel | SparkFire | C | Quantum Drive | 5.5 | 22 | 250.0 | 301 |
| 585 | Aegis Vanguard Sentinel | Flash | B | Quantum Drive | 5.5 | 22 | 250.0 | 290 |
| 586 | Aegis Vanguard Sentinel | Hemera | A | Quantum Drive | 5.5 | 22 | 250.0 | 326 |
| 587 | Aegis Vanguard Sentinel | Sojourn | B | Quantum Drive | 5.5 | 22 | 250.0 | 262 |
| 588 | Aegis Vanguard Sentinel | SunFire | B | Quantum Drive | 5.5 | 22 | 250.0 | 331 |
| 589 | Aegis Vanguard Sentinel | Aither | B | Quantum Drive | 5.5 | 22 | 250.0 | 276 |
| 590 | Aegis Vanguard Sentinel | Torrent | C | Quantum Drive | 5.5 | 22 | 250.0 | 263 |
| 591 | Aegis Vanguard Sentinel | Khaos | C | Quantum Drive | 5.5 | 22 | 250.0 | 251 |
| 592 | Aegis Vanguard Sentinel | Quest | D | Quantum Drive | 5.5 | 22 | 250.0 | 214 |
| 593 | Aegis Vanguard Sentinel | Odyssey | C | Quantum Drive | 5.5 | 22 | 250.0 | 238 |
| 594 | Aegis Vanguard Warden | Cascade | D | Quantum Drive | 5.5 | 22 | 250.0 | 237 |
| 595 | Aegis Vanguard Warden | SparkFire | C | Quantum Drive | 5.5 | 22 | 250.0 | 301 |
| 596 | Aegis Vanguard Warden | Flash | B | Quantum Drive | 5.5 | 22 | 250.0 | 290 |
| 597 | Aegis Vanguard Warden | Hemera | A | Quantum Drive | 5.5 | 22 | 250.0 | 326 |
| 598 | Aegis Vanguard Warden | Sojourn | B | Quantum Drive | 5.5 | 22 | 250.0 | 262 |
| 599 | Aegis Vanguard Warden | SunFire | B | Quantum Drive | 5.5 | 22 | 250.0 | 331 |
| 600 | Aegis Vanguard Warden | Aither | B | Quantum Drive | 5.5 | 22 | 250.0 | 276 |
| 601 | Aegis Vanguard Warden | Torrent | C | Quantum Drive | 5.5 | 22 | 250.0 | 263 |
| 602 | Aegis Vanguard Warden | Khaos | C | Quantum Drive | 5.5 | 22 | 250.0 | 251 |
| 603 | Aegis Vanguard Warden | Quest | D | Quantum Drive | 5.5 | 22 | 250.0 | 214 |
| 604 | Aegis Vanguard Warden | Odyssey | C | Quantum Drive | 5.5 | 22 | 250.0 | 238 |
| 605 | Aegis Vanguard Hoplite | Crossfield ★ | C | Quantum Drive | 5.1 | 21 | 242.9 | 203 |
| 606 | Aegis Vanguard Hoplite | XL-1 | A | Quantum Drive | 5.1 | 21 | 242.9 | 264 |
| 607 | Aegis Vanguard Hoplite | Yeager | B | Quantum Drive | 5.1 | 21 | 242.9 | 224 |
| 608 | Aegis Vanguard Hoplite | Cascade | D | Quantum Drive | 5.1 | 22 | 231.8 | 237 |
| 609 | Aegis Vanguard Hoplite | SparkFire | C | Quantum Drive | 5.1 | 22 | 231.8 | 301 |
| 610 | Aegis Vanguard Hoplite | Flash | B | Quantum Drive | 5.1 | 22 | 231.8 | 290 |
| 611 | Aegis Vanguard Hoplite | Hemera | A | Quantum Drive | 5.1 | 22 | 231.8 | 326 |
| 612 | Aegis Vanguard Hoplite | Sojourn | B | Quantum Drive | 5.1 | 22 | 231.8 | 262 |
| 613 | Aegis Vanguard Hoplite | SunFire | B | Quantum Drive | 5.1 | 22 | 231.8 | 331 |
| 614 | Aegis Vanguard Hoplite | Aither | B | Quantum Drive | 5.1 | 22 | 231.8 | 276 |
| 615 | Aegis Vanguard Hoplite | Torrent | C | Quantum Drive | 5.1 | 22 | 231.8 | 263 |
| 616 | Aegis Vanguard Hoplite | Khaos | C | Quantum Drive | 5.1 | 22 | 231.8 | 251 |
| 617 | Aegis Vanguard Hoplite | Quest | D | Quantum Drive | 5.1 | 22 | 231.8 | 214 |
| 618 | Aegis Vanguard Hoplite | Odyssey | C | Quantum Drive | 5.1 | 22 | 231.8 | 238 |
| 619 | Drake Cutlass Black | Yaluk | D | Quantum Drive | 4.6 | 20 | 230.0 | 248 |
| 620 | Drake Cutlass Black | Bolon | C | Quantum Drive | 4.6 | 20 | 230.0 | 276 |
| 621 | Drake Cutlass Black | Huracan | B | Quantum Drive | 4.6 | 20 | 230.0 | 304 |
| 622 | Drake Cutlass Blue | Yaluk | D | Quantum Drive | 4.6 | 20 | 230.0 | 248 |
| 623 | Drake Cutlass Blue | Bolon ★ | C | Quantum Drive | 4.6 | 20 | 230.0 | 276 |
| 624 | Drake Cutlass Blue | Huracan | B | Quantum Drive | 4.6 | 20 | 230.0 | 304 |
| 625 | Drake Cutlass Red | Yaluk | D | Quantum Drive | 4.6 | 20 | 230.0 | 248 |
| 626 | Drake Cutlass Red | Bolon ★ | C | Quantum Drive | 4.6 | 20 | 230.0 | 276 |
| 627 | Drake Cutlass Red | Huracan | B | Quantum Drive | 4.6 | 20 | 230.0 | 304 |
| 628 | Esperia Stinger | Yaluk | D | Quantum Drive | 4.6 | 20 | 230.0 | 248 |
| 629 | Esperia Stinger | Bolon ★ | C | Quantum Drive | 4.6 | 20 | 230.0 | 276 |
| 630 | Esperia Stinger | Huracan | B | Quantum Drive | 4.6 | 20 | 230.0 | 304 |
| 631 | Mirai Guardian | Yaluk | D | Quantum Drive | 4.6 | 20 | 230.0 | 248 |
| 632 | Mirai Guardian | Bolon | C | Quantum Drive | 4.6 | 20 | 230.0 | 276 |
| 633 | Mirai Guardian | Huracan | B | Quantum Drive | 4.6 | 20 | 230.0 | 304 |
| 634 | Mirai Guardian MX | Yaluk | D | Quantum Drive | 4.6 | 20 | 230.0 | 248 |
| 635 | Mirai Guardian MX | Bolon | C | Quantum Drive | 4.6 | 20 | 230.0 | 276 |
| 636 | Mirai Guardian MX | Huracan | B | Quantum Drive | 4.6 | 20 | 230.0 | 304 |
| 637 | Grey's Shiv | Nova | C | Quantum Drive | 4.1 | 18 | 227.8 | 211 |
| 638 | Grey's Shiv | Spicule | A | Quantum Drive | 4.1 | 18 | 227.8 | 274 |
| 639 | Grey's Shiv | Bolt | B | Quantum Drive | 4.1 | 18 | 227.8 | 232 |
| 640 | Drake Cutlass Black | Crossfield | C | Quantum Drive | 4.6 | 21 | 219.0 | 203 |
| 641 | Drake Cutlass Black | XL-1 | A | Quantum Drive | 4.6 | 21 | 219.0 | 264 |
| 642 | Drake Cutlass Black | Yeager | B | Quantum Drive | 4.6 | 21 | 219.0 | 224 |
| 643 | Drake Cutlass Blue | Crossfield | C | Quantum Drive | 4.6 | 21 | 219.0 | 203 |
| 644 | Drake Cutlass Blue | XL-1 | A | Quantum Drive | 4.6 | 21 | 219.0 | 264 |
| 645 | Drake Cutlass Blue | Yeager | B | Quantum Drive | 4.6 | 21 | 219.0 | 224 |
| 646 | Drake Cutlass Red | Crossfield | C | Quantum Drive | 4.6 | 21 | 219.0 | 203 |
| 647 | Drake Cutlass Red | XL-1 | A | Quantum Drive | 4.6 | 21 | 219.0 | 264 |
| 648 | Drake Cutlass Red | Yeager | B | Quantum Drive | 4.6 | 21 | 219.0 | 224 |
| 649 | Esperia Stinger | Crossfield | C | Quantum Drive | 4.6 | 21 | 219.0 | 203 |
| 650 | Esperia Stinger | XL-1 | A | Quantum Drive | 4.6 | 21 | 219.0 | 264 |
| 651 | Esperia Stinger | Yeager | B | Quantum Drive | 4.6 | 21 | 219.0 | 224 |
| 652 | Mirai Guardian | Crossfield ★ | C | Quantum Drive | 4.6 | 21 | 219.0 | 203 |
| 653 | Mirai Guardian | XL-1 | A | Quantum Drive | 4.6 | 21 | 219.0 | 264 |
| 654 | Mirai Guardian | Yeager | B | Quantum Drive | 4.6 | 21 | 219.0 | 224 |
| 655 | Mirai Guardian MX | Crossfield ★ | C | Quantum Drive | 4.6 | 21 | 219.0 | 203 |
| 656 | Mirai Guardian MX | XL-1 | A | Quantum Drive | 4.6 | 21 | 219.0 | 264 |
| 657 | Mirai Guardian MX | Yeager | B | Quantum Drive | 4.6 | 21 | 219.0 | 224 |
| 658 | Drake Cutlass Black | Cascade | D | Quantum Drive | 4.6 | 22 | 209.1 | 237 |
| 659 | Drake Cutlass Black | SparkFire | C | Quantum Drive | 4.6 | 22 | 209.1 | 301 |
| 660 | Drake Cutlass Black | Flash | B | Quantum Drive | 4.6 | 22 | 209.1 | 290 |
| 661 | Drake Cutlass Black | Hemera | A | Quantum Drive | 4.6 | 22 | 209.1 | 326 |
| 662 | Drake Cutlass Black | Sojourn | B | Quantum Drive | 4.6 | 22 | 209.1 | 262 |
| 663 | Drake Cutlass Black | SunFire | B | Quantum Drive | 4.6 | 22 | 209.1 | 331 |
| 664 | Drake Cutlass Black | Aither | B | Quantum Drive | 4.6 | 22 | 209.1 | 276 |
| 665 | Drake Cutlass Black | Torrent | C | Quantum Drive | 4.6 | 22 | 209.1 | 263 |
| 666 | Drake Cutlass Black | Khaos | C | Quantum Drive | 4.6 | 22 | 209.1 | 251 |
| 667 | Drake Cutlass Black | Quest | D | Quantum Drive | 4.6 | 22 | 209.1 | 214 |
| 668 | Drake Cutlass Black | Odyssey ★ | C | Quantum Drive | 4.6 | 22 | 209.1 | 238 |
| 669 | Drake Cutlass Blue | Cascade | D | Quantum Drive | 4.6 | 22 | 209.1 | 237 |
| 670 | Drake Cutlass Blue | SparkFire | C | Quantum Drive | 4.6 | 22 | 209.1 | 301 |
| 671 | Drake Cutlass Blue | Flash | B | Quantum Drive | 4.6 | 22 | 209.1 | 290 |
| 672 | Drake Cutlass Blue | Hemera | A | Quantum Drive | 4.6 | 22 | 209.1 | 326 |
| 673 | Drake Cutlass Blue | Sojourn | B | Quantum Drive | 4.6 | 22 | 209.1 | 262 |
| 674 | Drake Cutlass Blue | SunFire | B | Quantum Drive | 4.6 | 22 | 209.1 | 331 |
| 675 | Drake Cutlass Blue | Aither | B | Quantum Drive | 4.6 | 22 | 209.1 | 276 |
| 676 | Drake Cutlass Blue | Torrent | C | Quantum Drive | 4.6 | 22 | 209.1 | 263 |
| 677 | Drake Cutlass Blue | Khaos | C | Quantum Drive | 4.6 | 22 | 209.1 | 251 |
| 678 | Drake Cutlass Blue | Quest | D | Quantum Drive | 4.6 | 22 | 209.1 | 214 |
| 679 | Drake Cutlass Blue | Odyssey | C | Quantum Drive | 4.6 | 22 | 209.1 | 238 |
| 680 | Drake Cutlass Red | Cascade | D | Quantum Drive | 4.6 | 22 | 209.1 | 237 |
| 681 | Drake Cutlass Red | SparkFire | C | Quantum Drive | 4.6 | 22 | 209.1 | 301 |
| 682 | Drake Cutlass Red | Flash | B | Quantum Drive | 4.6 | 22 | 209.1 | 290 |
| 683 | Drake Cutlass Red | Hemera | A | Quantum Drive | 4.6 | 22 | 209.1 | 326 |
| 684 | Drake Cutlass Red | Sojourn | B | Quantum Drive | 4.6 | 22 | 209.1 | 262 |
| 685 | Drake Cutlass Red | SunFire | B | Quantum Drive | 4.6 | 22 | 209.1 | 331 |
| 686 | Drake Cutlass Red | Aither | B | Quantum Drive | 4.6 | 22 | 209.1 | 276 |
| 687 | Drake Cutlass Red | Torrent | C | Quantum Drive | 4.6 | 22 | 209.1 | 263 |
| 688 | Drake Cutlass Red | Khaos | C | Quantum Drive | 4.6 | 22 | 209.1 | 251 |
| 689 | Drake Cutlass Red | Quest | D | Quantum Drive | 4.6 | 22 | 209.1 | 214 |
| 690 | Drake Cutlass Red | Odyssey | C | Quantum Drive | 4.6 | 22 | 209.1 | 238 |
| 691 | Esperia Stinger | Cascade | D | Quantum Drive | 4.6 | 22 | 209.1 | 237 |
| 692 | Esperia Stinger | SparkFire | C | Quantum Drive | 4.6 | 22 | 209.1 | 301 |
| 693 | Esperia Stinger | Flash | B | Quantum Drive | 4.6 | 22 | 209.1 | 290 |
| 694 | Esperia Stinger | Hemera | A | Quantum Drive | 4.6 | 22 | 209.1 | 326 |
| 695 | Esperia Stinger | Sojourn | B | Quantum Drive | 4.6 | 22 | 209.1 | 262 |
| 696 | Esperia Stinger | SunFire | B | Quantum Drive | 4.6 | 22 | 209.1 | 331 |
| 697 | Esperia Stinger | Aither | B | Quantum Drive | 4.6 | 22 | 209.1 | 276 |
| 698 | Esperia Stinger | Torrent | C | Quantum Drive | 4.6 | 22 | 209.1 | 263 |
| 699 | Esperia Stinger | Khaos | C | Quantum Drive | 4.6 | 22 | 209.1 | 251 |
| 700 | Esperia Stinger | Quest | D | Quantum Drive | 4.6 | 22 | 209.1 | 214 |
| 701 | Esperia Stinger | Odyssey | C | Quantum Drive | 4.6 | 22 | 209.1 | 238 |
| 702 | Mirai Guardian | Cascade | D | Quantum Drive | 4.6 | 22 | 209.1 | 237 |
| 703 | Mirai Guardian | SparkFire | C | Quantum Drive | 4.6 | 22 | 209.1 | 301 |
| 704 | Mirai Guardian | Flash | B | Quantum Drive | 4.6 | 22 | 209.1 | 290 |
| 705 | Mirai Guardian | Hemera | A | Quantum Drive | 4.6 | 22 | 209.1 | 326 |
| 706 | Mirai Guardian | Sojourn | B | Quantum Drive | 4.6 | 22 | 209.1 | 262 |
| 707 | Mirai Guardian | SunFire | B | Quantum Drive | 4.6 | 22 | 209.1 | 331 |
| 708 | Mirai Guardian | Aither | B | Quantum Drive | 4.6 | 22 | 209.1 | 276 |
| 709 | Mirai Guardian | Torrent | C | Quantum Drive | 4.6 | 22 | 209.1 | 263 |
| 710 | Mirai Guardian | Khaos | C | Quantum Drive | 4.6 | 22 | 209.1 | 251 |
| 711 | Mirai Guardian | Quest | D | Quantum Drive | 4.6 | 22 | 209.1 | 214 |
| 712 | Mirai Guardian | Odyssey | C | Quantum Drive | 4.6 | 22 | 209.1 | 238 |
| 713 | Mirai Guardian MX | Cascade | D | Quantum Drive | 4.6 | 22 | 209.1 | 237 |
| 714 | Mirai Guardian MX | SparkFire | C | Quantum Drive | 4.6 | 22 | 209.1 | 301 |
| 715 | Mirai Guardian MX | Flash | B | Quantum Drive | 4.6 | 22 | 209.1 | 290 |
| 716 | Mirai Guardian MX | Hemera | A | Quantum Drive | 4.6 | 22 | 209.1 | 326 |
| 717 | Mirai Guardian MX | Sojourn | B | Quantum Drive | 4.6 | 22 | 209.1 | 262 |
| 718 | Mirai Guardian MX | SunFire | B | Quantum Drive | 4.6 | 22 | 209.1 | 331 |
| 719 | Mirai Guardian MX | Aither | B | Quantum Drive | 4.6 | 22 | 209.1 | 276 |
| 720 | Mirai Guardian MX | Torrent | C | Quantum Drive | 4.6 | 22 | 209.1 | 263 |
| 721 | Mirai Guardian MX | Khaos | C | Quantum Drive | 4.6 | 22 | 209.1 | 251 |
| 722 | Mirai Guardian MX | Quest | D | Quantum Drive | 4.6 | 22 | 209.1 | 214 |
| 723 | Mirai Guardian MX | Odyssey | C | Quantum Drive | 4.6 | 22 | 209.1 | 238 |
| 724 | Grey's Shiv | Yaluk | D | Quantum Drive | 4.1 | 20 | 205.0 | 248 |
| 725 | Grey's Shiv | Bolon | C | Quantum Drive | 4.1 | 20 | 205.0 | 276 |
| 726 | Grey's Shiv | Huracan | B | Quantum Drive | 4.1 | 20 | 205.0 | 304 |
| 727 | Grey's Shiv | Crossfield | C | Quantum Drive | 4.1 | 21 | 195.2 | 203 |
| 728 | Grey's Shiv | XL-1 | A | Quantum Drive | 4.1 | 21 | 195.2 | 264 |
| 729 | Grey's Shiv | Yeager | B | Quantum Drive | 4.1 | 21 | 195.2 | 224 |
| 730 | Grey's Shiv | Cascade | D | Quantum Drive | 4.1 | 22 | 186.4 | 237 |
| 731 | Grey's Shiv | SparkFire | C | Quantum Drive | 4.1 | 22 | 186.4 | 301 |
| 732 | Grey's Shiv | Flash | B | Quantum Drive | 4.1 | 22 | 186.4 | 290 |
| 733 | Grey's Shiv | Hemera | A | Quantum Drive | 4.1 | 22 | 186.4 | 326 |
| 734 | Grey's Shiv | Sojourn | B | Quantum Drive | 4.1 | 22 | 186.4 | 262 |
| 735 | Grey's Shiv | SunFire | B | Quantum Drive | 4.1 | 22 | 186.4 | 331 |
| 736 | Grey's Shiv | Aither | B | Quantum Drive | 4.1 | 22 | 186.4 | 276 |
| 737 | Grey's Shiv | Torrent | C | Quantum Drive | 4.1 | 22 | 186.4 | 263 |
| 738 | Grey's Shiv | Khaos | C | Quantum Drive | 4.1 | 22 | 186.4 | 251 |
| 739 | Grey's Shiv | Quest | D | Quantum Drive | 4.1 | 22 | 186.4 | 214 |
| 740 | Grey's Shiv | Odyssey ★ | C | Quantum Drive | 4.1 | 22 | 186.4 | 238 |

## Quantum drive size 3 (7 ships, 105 combinations)

| # | Ship | Quantum drive | Grade | Class | Tank SCU | mSCU/Gm | Range Gm | Speed Mm/s |
|--|--|--|--|--|--|--|--|--|
| 1 | Aegis Reclaimer | Agni | B | Quantum Drive | 21.8 | 36 | 605.6 | 586 |
| 2 | Aegis Reclaimer | Vesta | D | Quantum Drive | 21.8 | 36 | 605.6 | 479 |
| 3 | Aegis Reclaimer | Kama ★ | C | Quantum Drive | 21.8 | 36 | 605.6 | 532 |
| 4 | Drake Ironclad | Agni | B | Quantum Drive | 20.9 | 36 | 580.6 | 586 |
| 5 | Drake Ironclad | Vesta | D | Quantum Drive | 20.9 | 36 | 580.6 | 479 |
| 6 | Drake Ironclad | Kama ★ | C | Quantum Drive | 20.9 | 36 | 580.6 | 532 |
| 7 | Drake Ironclad Assault | Agni | B | Quantum Drive | 20.9 | 36 | 580.6 | 586 |
| 8 | Drake Ironclad Assault | Vesta | D | Quantum Drive | 20.9 | 36 | 580.6 | 479 |
| 9 | Drake Ironclad Assault | Kama ★ | C | Quantum Drive | 20.9 | 36 | 580.6 | 532 |
| 10 | Aegis Reclaimer | Pontes | C | Quantum Drive | 21.8 | 38 | 573.7 | 392 |
| 11 | Aegis Reclaimer | TS-2 | A | Quantum Drive | 21.8 | 38 | 573.7 | 510 |
| 12 | Aegis Reclaimer | Balandin | B | Quantum Drive | 21.8 | 38 | 573.7 | 431 |
| 13 | Aegis Reclaimer | Ranger | B | Quantum Drive | 21.8 | 39 | 559.0 | 506 |
| 14 | Aegis Reclaimer | Drifter | D | Quantum Drive | 21.8 | 39 | 559.0 | 414 |
| 15 | Aegis Reclaimer | Metis | C | Quantum Drive | 21.8 | 39 | 559.0 | 484 |
| 16 | Aegis Reclaimer | Wanderer | C | Quantum Drive | 21.8 | 39 | 559.0 | 460 |
| 17 | Aegis Reclaimer | Erebos | A | Quantum Drive | 21.8 | 39 | 559.0 | 629 |
| 18 | Aegis Reclaimer | Echo | D | Quantum Drive | 21.8 | 39 | 559.0 | 457 |
| 19 | Aegis Reclaimer | Fissure | C | Quantum Drive | 21.8 | 39 | 559.0 | 508 |
| 20 | Aegis Reclaimer | Tyche | B | Quantum Drive | 21.8 | 39 | 559.0 | 532 |
| 21 | Aegis Reclaimer | Impulse | B | Quantum Drive | 21.8 | 39 | 559.0 | 559 |
| 22 | Drake Ironclad | Pontes | C | Quantum Drive | 20.9 | 38 | 550.0 | 392 |
| 23 | Drake Ironclad | TS-2 | A | Quantum Drive | 20.9 | 38 | 550.0 | 510 |
| 24 | Drake Ironclad | Balandin | B | Quantum Drive | 20.9 | 38 | 550.0 | 431 |
| 25 | Drake Ironclad Assault | Pontes | C | Quantum Drive | 20.9 | 38 | 550.0 | 392 |
| 26 | Drake Ironclad Assault | TS-2 | A | Quantum Drive | 20.9 | 38 | 550.0 | 510 |
| 27 | Drake Ironclad Assault | Balandin | B | Quantum Drive | 20.9 | 38 | 550.0 | 431 |
| 28 | RSI Perseus | Agni | B | Quantum Drive | 19.8 | 36 | 550.0 | 586 |
| 29 | RSI Perseus | Vesta | D | Quantum Drive | 19.8 | 36 | 550.0 | 479 |
| 30 | RSI Perseus | Kama | C | Quantum Drive | 19.8 | 36 | 550.0 | 532 |
| 31 | Drake Ironclad | Ranger | B | Quantum Drive | 20.9 | 39 | 535.9 | 506 |
| 32 | Drake Ironclad | Drifter | D | Quantum Drive | 20.9 | 39 | 535.9 | 414 |
| 33 | Drake Ironclad | Metis | C | Quantum Drive | 20.9 | 39 | 535.9 | 484 |
| 34 | Drake Ironclad | Wanderer | C | Quantum Drive | 20.9 | 39 | 535.9 | 460 |
| 35 | Drake Ironclad | Erebos | A | Quantum Drive | 20.9 | 39 | 535.9 | 629 |
| 36 | Drake Ironclad | Echo | D | Quantum Drive | 20.9 | 39 | 535.9 | 457 |
| 37 | Drake Ironclad | Fissure | C | Quantum Drive | 20.9 | 39 | 535.9 | 508 |
| 38 | Drake Ironclad | Tyche | B | Quantum Drive | 20.9 | 39 | 535.9 | 532 |
| 39 | Drake Ironclad | Impulse | B | Quantum Drive | 20.9 | 39 | 535.9 | 559 |
| 40 | Drake Ironclad Assault | Ranger | B | Quantum Drive | 20.9 | 39 | 535.9 | 506 |
| 41 | Drake Ironclad Assault | Drifter | D | Quantum Drive | 20.9 | 39 | 535.9 | 414 |
| 42 | Drake Ironclad Assault | Metis | C | Quantum Drive | 20.9 | 39 | 535.9 | 484 |
| 43 | Drake Ironclad Assault | Wanderer | C | Quantum Drive | 20.9 | 39 | 535.9 | 460 |
| 44 | Drake Ironclad Assault | Erebos | A | Quantum Drive | 20.9 | 39 | 535.9 | 629 |
| 45 | Drake Ironclad Assault | Echo | D | Quantum Drive | 20.9 | 39 | 535.9 | 457 |
| 46 | Drake Ironclad Assault | Fissure | C | Quantum Drive | 20.9 | 39 | 535.9 | 508 |
| 47 | Drake Ironclad Assault | Tyche | B | Quantum Drive | 20.9 | 39 | 535.9 | 532 |
| 48 | Drake Ironclad Assault | Impulse | B | Quantum Drive | 20.9 | 39 | 535.9 | 559 |
| 49 | MISC Starfarer | Agni | B | Quantum Drive | 19.0 | 36 | 527.8 | 586 |
| 50 | MISC Starfarer | Vesta | D | Quantum Drive | 19.0 | 36 | 527.8 | 479 |
| 51 | MISC Starfarer | Kama ★ | C | Quantum Drive | 19.0 | 36 | 527.8 | 532 |
| 52 | MISC Starfarer Gemini | Agni | B | Quantum Drive | 19.0 | 36 | 527.8 | 586 |
| 53 | MISC Starfarer Gemini | Vesta | D | Quantum Drive | 19.0 | 36 | 527.8 | 479 |
| 54 | MISC Starfarer Gemini | Kama | C | Quantum Drive | 19.0 | 36 | 527.8 | 532 |
| 55 | Drake Caterpillar | Agni | B | Quantum Drive | 18.8 | 36 | 522.2 | 586 |
| 56 | Drake Caterpillar | Vesta | D | Quantum Drive | 18.8 | 36 | 522.2 | 479 |
| 57 | Drake Caterpillar | Kama | C | Quantum Drive | 18.8 | 36 | 522.2 | 532 |
| 58 | RSI Perseus | Pontes ★ | C | Quantum Drive | 19.8 | 38 | 521.1 | 392 |
| 59 | RSI Perseus | TS-2 | A | Quantum Drive | 19.8 | 38 | 521.1 | 510 |
| 60 | RSI Perseus | Balandin | B | Quantum Drive | 19.8 | 38 | 521.1 | 431 |
| 61 | RSI Perseus | Ranger | B | Quantum Drive | 19.8 | 39 | 507.7 | 506 |
| 62 | RSI Perseus | Drifter | D | Quantum Drive | 19.8 | 39 | 507.7 | 414 |
| 63 | RSI Perseus | Metis | C | Quantum Drive | 19.8 | 39 | 507.7 | 484 |
| 64 | RSI Perseus | Wanderer | C | Quantum Drive | 19.8 | 39 | 507.7 | 460 |
| 65 | RSI Perseus | Erebos | A | Quantum Drive | 19.8 | 39 | 507.7 | 629 |
| 66 | RSI Perseus | Echo | D | Quantum Drive | 19.8 | 39 | 507.7 | 457 |
| 67 | RSI Perseus | Fissure | C | Quantum Drive | 19.8 | 39 | 507.7 | 508 |
| 68 | RSI Perseus | Tyche | B | Quantum Drive | 19.8 | 39 | 507.7 | 532 |
| 69 | RSI Perseus | Impulse | B | Quantum Drive | 19.8 | 39 | 507.7 | 559 |
| 70 | MISC Starfarer | Pontes | C | Quantum Drive | 19.0 | 38 | 500.0 | 392 |
| 71 | MISC Starfarer | TS-2 | A | Quantum Drive | 19.0 | 38 | 500.0 | 510 |
| 72 | MISC Starfarer | Balandin | B | Quantum Drive | 19.0 | 38 | 500.0 | 431 |
| 73 | MISC Starfarer Gemini | Pontes ★ | C | Quantum Drive | 19.0 | 38 | 500.0 | 392 |
| 74 | MISC Starfarer Gemini | TS-2 | A | Quantum Drive | 19.0 | 38 | 500.0 | 510 |
| 75 | MISC Starfarer Gemini | Balandin | B | Quantum Drive | 19.0 | 38 | 500.0 | 431 |
| 76 | Drake Caterpillar | Pontes ★ | C | Quantum Drive | 18.8 | 38 | 494.7 | 392 |
| 77 | Drake Caterpillar | TS-2 | A | Quantum Drive | 18.8 | 38 | 494.7 | 510 |
| 78 | Drake Caterpillar | Balandin | B | Quantum Drive | 18.8 | 38 | 494.7 | 431 |
| 79 | MISC Starfarer | Ranger | B | Quantum Drive | 19.0 | 39 | 487.2 | 506 |
| 80 | MISC Starfarer | Drifter | D | Quantum Drive | 19.0 | 39 | 487.2 | 414 |
| 81 | MISC Starfarer | Metis | C | Quantum Drive | 19.0 | 39 | 487.2 | 484 |
| 82 | MISC Starfarer | Wanderer | C | Quantum Drive | 19.0 | 39 | 487.2 | 460 |
| 83 | MISC Starfarer | Erebos | A | Quantum Drive | 19.0 | 39 | 487.2 | 629 |
| 84 | MISC Starfarer | Echo | D | Quantum Drive | 19.0 | 39 | 487.2 | 457 |
| 85 | MISC Starfarer | Fissure | C | Quantum Drive | 19.0 | 39 | 487.2 | 508 |
| 86 | MISC Starfarer | Tyche | B | Quantum Drive | 19.0 | 39 | 487.2 | 532 |
| 87 | MISC Starfarer | Impulse | B | Quantum Drive | 19.0 | 39 | 487.2 | 559 |
| 88 | MISC Starfarer Gemini | Ranger | B | Quantum Drive | 19.0 | 39 | 487.2 | 506 |
| 89 | MISC Starfarer Gemini | Drifter | D | Quantum Drive | 19.0 | 39 | 487.2 | 414 |
| 90 | MISC Starfarer Gemini | Metis | C | Quantum Drive | 19.0 | 39 | 487.2 | 484 |
| 91 | MISC Starfarer Gemini | Wanderer | C | Quantum Drive | 19.0 | 39 | 487.2 | 460 |
| 92 | MISC Starfarer Gemini | Erebos | A | Quantum Drive | 19.0 | 39 | 487.2 | 629 |
| 93 | MISC Starfarer Gemini | Echo | D | Quantum Drive | 19.0 | 39 | 487.2 | 457 |
| 94 | MISC Starfarer Gemini | Fissure | C | Quantum Drive | 19.0 | 39 | 487.2 | 508 |
| 95 | MISC Starfarer Gemini | Tyche | B | Quantum Drive | 19.0 | 39 | 487.2 | 532 |
| 96 | MISC Starfarer Gemini | Impulse | B | Quantum Drive | 19.0 | 39 | 487.2 | 559 |
| 97 | Drake Caterpillar | Ranger | B | Quantum Drive | 18.8 | 39 | 482.1 | 506 |
| 98 | Drake Caterpillar | Drifter | D | Quantum Drive | 18.8 | 39 | 482.1 | 414 |
| 99 | Drake Caterpillar | Metis | C | Quantum Drive | 18.8 | 39 | 482.1 | 484 |
| 100 | Drake Caterpillar | Wanderer | C | Quantum Drive | 18.8 | 39 | 482.1 | 460 |
| 101 | Drake Caterpillar | Erebos | A | Quantum Drive | 18.8 | 39 | 482.1 | 629 |
| 102 | Drake Caterpillar | Echo | D | Quantum Drive | 18.8 | 39 | 482.1 | 457 |
| 103 | Drake Caterpillar | Fissure | C | Quantum Drive | 18.8 | 39 | 482.1 | 508 |
| 104 | Drake Caterpillar | Tyche | B | Quantum Drive | 18.8 | 39 | 482.1 | 532 |
| 105 | Drake Caterpillar | Impulse | B | Quantum Drive | 18.8 | 39 | 482.1 | 559 |

## Quantum drive size 4 (1 ships, 2 combinations)

| # | Ship | Quantum drive | Grade | Class | Tank SCU | mSCU/Gm | Range Gm | Speed Mm/s |
|--|--|--|--|--|--|--|--|--|
| 1 | Origin 890 Jump | Frontline | A | Quantum Drive | 33.1 | 53 | 624.5 | 974 |
| 2 | Origin 890 Jump | Allegro ★ | A | Quantum Drive | 33.1 | 55 | 601.8 | 1263 |
