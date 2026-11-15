# Star Citizen 4.10.2-LIVE – Quantum range per ship × quantum drive

Formula: **range (Gm) = QT tank (SCU) / quantum_fuel_requirement**. This is the lower bound of the SPViewer range span; the SPViewer maximum is unexplained. Only drives of matching size are combined. Only purchasable ships (UEX purchase price). Size and tank come from the stock loadout. ★ = stock drive.

Sources: ships https://api.star-citizen.wiki/api/v2/vehicles, drives https://api.star-citizen.wiki/api/v2/items?filter[type]=QuantumDrive (version 4.10.2-LIVE.12881860). Placeholder drives and the Mauler drive are excluded.

The API field `fuel_consumption_scu_per_gm` is currently scaled incorrectly; this ranking uses `quantum_fuel_requirement` instead.


## Quantum drive size 1 (74 ships, 1480 combinations)

| # | Ship | Quantum drive | Grade | Class | Tank SCU | SCU/Gm | Range Gm | Speed Mm/s |
|--|--|--|--|--|--|--|--|--|
| 1 | Drake Cutter Rambler | LightFire | C | Quantum Drive | 1.7 | 0.0049 | 346.9 | 239 |
| 2 | Anvil Terrapin | LightFire | C | Quantum Drive | 1.6 | 0.0049 | 326.5 | 239 |
| 3 | Drake Cutter Rambler | Colossus | B | Quantum Drive | 1.7 | 0.005488 | 309.8 | 241 |
| 4 | Drake Cutter Rambler | Goliath | C | Quantum Drive | 1.7 | 0.0058 | 293.1 | 219 |
| 5 | Anvil Terrapin | Colossus | B | Quantum Drive | 1.6 | 0.005488 | 291.5 | 241 |
| 6 | Drake Cutter Rambler | FoxFire ★ | B | Quantum Drive | 1.7 | 0.00588 | 289.1 | 263 |
| 7 | Anvil Terrapin Medic | LightFire | C | Quantum Drive | 1.4 | 0.0049 | 285.7 | 239 |
| 8 | Drake Cutter Rambler | Vulcan | D | Quantum Drive | 1.7 | 0.006076 | 279.8 | 197 |
| 9 | Anvil Terrapin | Goliath | C | Quantum Drive | 1.6 | 0.0058 | 275.9 | 219 |
| 10 | Anvil Terrapin | FoxFire | B | Quantum Drive | 1.6 | 0.00588 | 272.1 | 263 |
| 11 | Anvil Terrapin | Vulcan | D | Quantum Drive | 1.6 | 0.006076 | 263.3 | 197 |
| 12 | Anvil Terrapin Medic | Colossus | B | Quantum Drive | 1.4 | 0.005488 | 255.1 | 241 |
| 13 | MISC Hull A | LightFire | C | Quantum Drive | 1.2 | 0.0049 | 244.9 | 239 |
| 14 | Anvil Terrapin Medic | Goliath | C | Quantum Drive | 1.4 | 0.0058 | 241.4 | 219 |
| 15 | Anvil Terrapin Medic | FoxFire | B | Quantum Drive | 1.4 | 0.00588 | 238.1 | 263 |
| 16 | Anvil Terrapin Medic | Vulcan | D | Quantum Drive | 1.4 | 0.006076 | 230.4 | 197 |
| 17 | Drake Cutter Rambler | Atlas | A | Quantum Drive | 1.7 | 0.007546 | 225.3 | 259 |
| 18 | Anvil Gladiator | LightFire | C | Quantum Drive | 1.1 | 0.0049 | 224.5 | 239 |
| 19 | Banu Defender | LightFire | C | Quantum Drive | 1.1 | 0.0049 | 224.5 | 239 |
| 20 | Drake Golem OX | LightFire | C | Quantum Drive | 1.1 | 0.0049 | 224.5 | 239 |
| 21 | MISC Hull A | Colossus | B | Quantum Drive | 1.2 | 0.005488 | 218.7 | 241 |
| 22 | Anvil Terrapin | Atlas | A | Quantum Drive | 1.6 | 0.007546 | 212.0 | 259 |
| 23 | MISC Hull A | Goliath ★ | C | Quantum Drive | 1.2 | 0.0058 | 206.9 | 219 |
| 24 | Drake Cutter Rambler | Hyperion | B | Quantum Drive | 1.7 | 0.008232 | 206.5 | 219 |
| 25 | C.O. Nomad | LightFire | C | Quantum Drive | 1 | 0.0049 | 204.1 | 239 |
| 26 | Drake Clipper | LightFire | C | Quantum Drive | 1 | 0.0049 | 204.1 | 239 |
| 27 | Drake Golem | LightFire | C | Quantum Drive | 1 | 0.0049 | 204.1 | 239 |
| 28 | Drake Herald | LightFire | C | Quantum Drive | 1 | 0.0049 | 204.1 | 239 |
| 29 | MISC Hull A | FoxFire | B | Quantum Drive | 1.2 | 0.00588 | 204.1 | 263 |
| 30 | MISC Starlite | LightFire | C | Quantum Drive | 1 | 0.0049 | 204.1 | 239 |
| 31 | Anvil Gladiator | Colossus | B | Quantum Drive | 1.1 | 0.005488 | 200.4 | 241 |
| 32 | Banu Defender | Colossus | B | Quantum Drive | 1.1 | 0.005488 | 200.4 | 241 |
| 33 | Drake Golem OX | Colossus | B | Quantum Drive | 1.1 | 0.005488 | 200.4 | 241 |
| 34 | MISC Hull A | Vulcan | D | Quantum Drive | 1.2 | 0.006076 | 197.5 | 197 |
| 35 | Anvil Terrapin | Hyperion | B | Quantum Drive | 1.6 | 0.008232 | 194.4 | 219 |
| 36 | Anvil Gladiator | Goliath | C | Quantum Drive | 1.1 | 0.0058 | 189.7 | 219 |
| 37 | Banu Defender | Goliath | C | Quantum Drive | 1.1 | 0.0058 | 189.7 | 219 |
| 38 | Drake Golem OX | Goliath ★ | C | Quantum Drive | 1.1 | 0.0058 | 189.7 | 219 |
| 39 | Anvil Gladiator | FoxFire | B | Quantum Drive | 1.1 | 0.00588 | 187.1 | 263 |
| 40 | Banu Defender | FoxFire | B | Quantum Drive | 1.1 | 0.00588 | 187.1 | 263 |
| 41 | Drake Golem OX | FoxFire | B | Quantum Drive | 1.1 | 0.00588 | 187.1 | 263 |
| 42 | Drake Cutter Rambler | Voyage | B | Quantum Drive | 1.7 | 0.009114 | 186.5 | 208 |
| 43 | Drake Cutter Rambler | Eos | C | Quantum Drive | 1.7 | 0.009114 | 186.5 | 199 |
| 44 | Anvil Terrapin Medic | Atlas | A | Quantum Drive | 1.4 | 0.007546 | 185.5 | 259 |
| 45 | Aegis Eclipse | LightFire | C | Quantum Drive | 0.9 | 0.0049 | 183.7 | 239 |
| 46 | Aegis Sabre | LightFire | C | Quantum Drive | 0.9 | 0.0049 | 183.7 | 239 |
| 47 | Aegis Sabre Comet | LightFire | C | Quantum Drive | 0.9 | 0.0049 | 183.7 | 239 |
| 48 | Aegis Sabre Firebird | LightFire | C | Quantum Drive | 0.9 | 0.0049 | 183.7 | 239 |
| 49 | Aegis Sabre Peregrine | LightFire | C | Quantum Drive | 0.9 | 0.0049 | 183.7 | 239 |
| 50 | Anvil C8 Pisces | LightFire | C | Quantum Drive | 0.9 | 0.0049 | 183.7 | 239 |
| 51 | Anvil C8R Pisces Rescue | LightFire | C | Quantum Drive | 0.9 | 0.0049 | 183.7 | 239 |
| 52 | Anvil C8X Pisces Expedition | LightFire | C | Quantum Drive | 0.9 | 0.0049 | 183.7 | 239 |
| 53 | Anvil F7C Hornet Mk II | LightFire | C | Quantum Drive | 0.9 | 0.0049 | 183.7 | 239 |
| 54 | Anvil F7C-R Hornet Tracker Mk II | LightFire | C | Quantum Drive | 0.9 | 0.0049 | 183.7 | 239 |
| 55 | Anvil F7C-S Hornet Ghost Mk II | LightFire | C | Quantum Drive | 0.9 | 0.0049 | 183.7 | 239 |
| 56 | Anvil Hurricane | LightFire | C | Quantum Drive | 0.9 | 0.0049 | 183.7 | 239 |
| 57 | Aopoa San'tok.yāi | LightFire | C | Quantum Drive | 0.9 | 0.0049 | 183.7 | 239 |
| 58 | Crusader Intrepid | LightFire | C | Quantum Drive | 0.9 | 0.0049 | 183.7 | 239 |
| 59 | Drake Vulture | LightFire | C | Quantum Drive | 0.9 | 0.0049 | 183.7 | 239 |
| 60 | Gatac Syulen | LightFire | C | Quantum Drive | 0.9 | 0.0049 | 183.7 | 239 |
| 61 | MISC Fortune | LightFire | C | Quantum Drive | 0.9 | 0.0049 | 183.7 | 239 |
| 62 | MISC Prospector | LightFire | C | Quantum Drive | 0.9 | 0.0049 | 183.7 | 239 |
| 63 | Origin 100i | LightFire | C | Quantum Drive | 0.9 | 0.0049 | 183.7 | 239 |
| 64 | Origin 125a | LightFire | C | Quantum Drive | 0.9 | 0.0049 | 183.7 | 239 |
| 65 | Origin 135c | LightFire | C | Quantum Drive | 0.9 | 0.0049 | 183.7 | 239 |
| 66 | Origin 315p | LightFire | C | Quantum Drive | 0.9 | 0.0049 | 183.7 | 239 |
| 67 | RSI Aurora Mk II | LightFire | C | Quantum Drive | 0.9 | 0.0049 | 183.7 | 239 |
| 68 | RSI Mantis | LightFire | C | Quantum Drive | 0.9 | 0.0049 | 183.7 | 239 |
| 69 | RSI Meteor | LightFire | C | Quantum Drive | 0.9 | 0.0049 | 183.7 | 239 |
| 70 | RSI Scorpius | LightFire | C | Quantum Drive | 0.9 | 0.0049 | 183.7 | 239 |
| 71 | RSI Scorpius Antares | LightFire | C | Quantum Drive | 0.9 | 0.0049 | 183.7 | 239 |
| 72 | C.O. Nomad | Colossus | B | Quantum Drive | 1 | 0.005488 | 182.2 | 241 |
| 73 | Drake Clipper | Colossus | B | Quantum Drive | 1 | 0.005488 | 182.2 | 241 |
| 74 | Drake Golem | Colossus | B | Quantum Drive | 1 | 0.005488 | 182.2 | 241 |
| 75 | Drake Herald | Colossus | B | Quantum Drive | 1 | 0.005488 | 182.2 | 241 |
| 76 | MISC Starlite | Colossus | B | Quantum Drive | 1 | 0.005488 | 182.2 | 241 |
| 77 | Anvil Gladiator | Vulcan | D | Quantum Drive | 1.1 | 0.006076 | 181.0 | 197 |
| 78 | Banu Defender | Vulcan | D | Quantum Drive | 1.1 | 0.006076 | 181.0 | 197 |
| 79 | Drake Golem OX | Vulcan | D | Quantum Drive | 1.1 | 0.006076 | 181.0 | 197 |
| 80 | Anvil Terrapin | Voyage | B | Quantum Drive | 1.6 | 0.009114 | 175.6 | 208 |
| 81 | Anvil Terrapin | Eos ★ | C | Quantum Drive | 1.6 | 0.009114 | 175.6 | 199 |
| 82 | Drake Cutter Rambler | Expedition | C | Quantum Drive | 1.7 | 0.0098 | 173.5 | 189 |
| 83 | C.O. Nomad | Goliath | C | Quantum Drive | 1 | 0.0058 | 172.4 | 219 |
| 84 | Drake Clipper | Goliath | C | Quantum Drive | 1 | 0.0058 | 172.4 | 219 |
| 85 | Drake Golem | Goliath ★ | C | Quantum Drive | 1 | 0.0058 | 172.4 | 219 |
| 86 | Drake Herald | Goliath | C | Quantum Drive | 1 | 0.0058 | 172.4 | 219 |
| 87 | MISC Starlite | Goliath ★ | C | Quantum Drive | 1 | 0.0058 | 172.4 | 219 |
| 88 | C.O. Nomad | FoxFire | B | Quantum Drive | 1 | 0.00588 | 170.1 | 263 |
| 89 | Drake Clipper | FoxFire | B | Quantum Drive | 1 | 0.00588 | 170.1 | 263 |
| 90 | Drake Golem | FoxFire | B | Quantum Drive | 1 | 0.00588 | 170.1 | 263 |
| 91 | Drake Herald | FoxFire | B | Quantum Drive | 1 | 0.00588 | 170.1 | 263 |
| 92 | MISC Starlite | FoxFire | B | Quantum Drive | 1 | 0.00588 | 170.1 | 263 |
| 93 | Anvil Terrapin Medic | Hyperion | B | Quantum Drive | 1.4 | 0.008232 | 170.1 | 219 |
| 94 | Drake Cutter Rambler | Flood | D | Quantum Drive | 1.7 | 0.010094 | 168.4 | 188 |
| 95 | Drake Cutter Rambler | Wayfare | D | Quantum Drive | 1.7 | 0.010094 | 168.4 | 170 |
| 96 | C.O. Nomad | Vulcan | D | Quantum Drive | 1 | 0.006076 | 164.6 | 197 |
| 97 | Drake Clipper | Vulcan | D | Quantum Drive | 1 | 0.006076 | 164.6 | 197 |
| 98 | Drake Golem | Vulcan | D | Quantum Drive | 1 | 0.006076 | 164.6 | 197 |
| 99 | Drake Herald | Vulcan | D | Quantum Drive | 1 | 0.006076 | 164.6 | 197 |
| 100 | MISC Starlite | Vulcan | D | Quantum Drive | 1 | 0.006076 | 164.6 | 197 |
| 101 | Aegis Eclipse | Colossus | B | Quantum Drive | 0.9 | 0.005488 | 164.0 | 241 |
| 102 | Aegis Sabre | Colossus | B | Quantum Drive | 0.9 | 0.005488 | 164.0 | 241 |
| 103 | Aegis Sabre Comet | Colossus | B | Quantum Drive | 0.9 | 0.005488 | 164.0 | 241 |
| 104 | Aegis Sabre Firebird | Colossus | B | Quantum Drive | 0.9 | 0.005488 | 164.0 | 241 |
| 105 | Aegis Sabre Peregrine | Colossus | B | Quantum Drive | 0.9 | 0.005488 | 164.0 | 241 |
| 106 | Anvil C8 Pisces | Colossus | B | Quantum Drive | 0.9 | 0.005488 | 164.0 | 241 |
| 107 | Anvil C8R Pisces Rescue | Colossus | B | Quantum Drive | 0.9 | 0.005488 | 164.0 | 241 |
| 108 | Anvil C8X Pisces Expedition | Colossus | B | Quantum Drive | 0.9 | 0.005488 | 164.0 | 241 |
| 109 | Anvil F7C Hornet Mk II | Colossus | B | Quantum Drive | 0.9 | 0.005488 | 164.0 | 241 |
| 110 | Anvil F7C-R Hornet Tracker Mk II | Colossus | B | Quantum Drive | 0.9 | 0.005488 | 164.0 | 241 |
| 111 | Anvil F7C-S Hornet Ghost Mk II | Colossus | B | Quantum Drive | 0.9 | 0.005488 | 164.0 | 241 |
| 112 | Anvil Hurricane | Colossus | B | Quantum Drive | 0.9 | 0.005488 | 164.0 | 241 |
| 113 | Aopoa San'tok.yāi | Colossus | B | Quantum Drive | 0.9 | 0.005488 | 164.0 | 241 |
| 114 | Crusader Intrepid | Colossus | B | Quantum Drive | 0.9 | 0.005488 | 164.0 | 241 |
| 115 | Drake Vulture | Colossus | B | Quantum Drive | 0.9 | 0.005488 | 164.0 | 241 |
| 116 | Gatac Syulen | Colossus | B | Quantum Drive | 0.9 | 0.005488 | 164.0 | 241 |
| 117 | MISC Fortune | Colossus | B | Quantum Drive | 0.9 | 0.005488 | 164.0 | 241 |
| 118 | MISC Prospector | Colossus | B | Quantum Drive | 0.9 | 0.005488 | 164.0 | 241 |
| 119 | Origin 100i | Colossus | B | Quantum Drive | 0.9 | 0.005488 | 164.0 | 241 |
| 120 | Origin 125a | Colossus | B | Quantum Drive | 0.9 | 0.005488 | 164.0 | 241 |
| 121 | Origin 135c | Colossus | B | Quantum Drive | 0.9 | 0.005488 | 164.0 | 241 |
| 122 | Origin 315p | Colossus | B | Quantum Drive | 0.9 | 0.005488 | 164.0 | 241 |
| 123 | RSI Aurora Mk II | Colossus | B | Quantum Drive | 0.9 | 0.005488 | 164.0 | 241 |
| 124 | RSI Mantis | Colossus | B | Quantum Drive | 0.9 | 0.005488 | 164.0 | 241 |
| 125 | RSI Meteor | Colossus | B | Quantum Drive | 0.9 | 0.005488 | 164.0 | 241 |
| 126 | RSI Scorpius | Colossus | B | Quantum Drive | 0.9 | 0.005488 | 164.0 | 241 |
| 127 | RSI Scorpius Antares | Colossus | B | Quantum Drive | 0.9 | 0.005488 | 164.0 | 241 |
| 128 | Anvil Terrapin | Expedition | C | Quantum Drive | 1.6 | 0.0098 | 163.3 | 189 |
| 129 | Drake Cutter | LightFire | C | Quantum Drive | 0.8 | 0.0049 | 163.3 | 239 |
| 130 | Drake Cutter Scout | LightFire | C | Quantum Drive | 0.8 | 0.0049 | 163.3 | 239 |
| 131 | MISC Reliant Sen | LightFire | C | Quantum Drive | 0.8 | 0.0049 | 163.3 | 239 |
| 132 | RSI Salvation | LightFire | C | Quantum Drive | 0.8 | 0.0049 | 163.3 | 239 |
| 133 | Drake Cutter Rambler | Rush | C | Quantum Drive | 1.7 | 0.010682 | 159.1 | 209 |
| 134 | MISC Hull A | Atlas | A | Quantum Drive | 1.2 | 0.007546 | 159.0 | 259 |
| 135 | Anvil Terrapin | Flood | D | Quantum Drive | 1.6 | 0.010094 | 158.5 | 188 |
| 136 | Anvil Terrapin | Wayfare | D | Quantum Drive | 1.6 | 0.010094 | 158.5 | 170 |
| 137 | Aegis Eclipse | Goliath | C | Quantum Drive | 0.9 | 0.0058 | 155.2 | 219 |
| 138 | Aegis Sabre | Goliath | C | Quantum Drive | 0.9 | 0.0058 | 155.2 | 219 |
| 139 | Aegis Sabre Comet | Goliath | C | Quantum Drive | 0.9 | 0.0058 | 155.2 | 219 |
| 140 | Aegis Sabre Firebird | Goliath | C | Quantum Drive | 0.9 | 0.0058 | 155.2 | 219 |
| 141 | Aegis Sabre Peregrine | Goliath | C | Quantum Drive | 0.9 | 0.0058 | 155.2 | 219 |
| 142 | Anvil C8 Pisces | Goliath | C | Quantum Drive | 0.9 | 0.0058 | 155.2 | 219 |
| 143 | Anvil C8R Pisces Rescue | Goliath | C | Quantum Drive | 0.9 | 0.0058 | 155.2 | 219 |
| 144 | Anvil C8X Pisces Expedition | Goliath | C | Quantum Drive | 0.9 | 0.0058 | 155.2 | 219 |
| 145 | Anvil F7C Hornet Mk II | Goliath | C | Quantum Drive | 0.9 | 0.0058 | 155.2 | 219 |
| 146 | Anvil F7C-R Hornet Tracker Mk II | Goliath | C | Quantum Drive | 0.9 | 0.0058 | 155.2 | 219 |
| 147 | Anvil F7C-S Hornet Ghost Mk II | Goliath | C | Quantum Drive | 0.9 | 0.0058 | 155.2 | 219 |
| 148 | Anvil Hurricane | Goliath | C | Quantum Drive | 0.9 | 0.0058 | 155.2 | 219 |
| 149 | Aopoa San'tok.yāi | Goliath | C | Quantum Drive | 0.9 | 0.0058 | 155.2 | 219 |
| 150 | Crusader Intrepid | Goliath | C | Quantum Drive | 0.9 | 0.0058 | 155.2 | 219 |
| 151 | Drake Vulture | Goliath ★ | C | Quantum Drive | 0.9 | 0.0058 | 155.2 | 219 |
| 152 | Gatac Syulen | Goliath | C | Quantum Drive | 0.9 | 0.0058 | 155.2 | 219 |
| 153 | MISC Fortune | Goliath ★ | C | Quantum Drive | 0.9 | 0.0058 | 155.2 | 219 |
| 154 | MISC Prospector | Goliath ★ | C | Quantum Drive | 0.9 | 0.0058 | 155.2 | 219 |
| 155 | Origin 100i | Goliath | C | Quantum Drive | 0.9 | 0.0058 | 155.2 | 219 |
| 156 | Origin 125a | Goliath | C | Quantum Drive | 0.9 | 0.0058 | 155.2 | 219 |
| 157 | Origin 135c | Goliath | C | Quantum Drive | 0.9 | 0.0058 | 155.2 | 219 |
| 158 | Origin 315p | Goliath ★ | C | Quantum Drive | 0.9 | 0.0058 | 155.2 | 219 |
| 159 | RSI Aurora Mk II | Goliath | C | Quantum Drive | 0.9 | 0.0058 | 155.2 | 219 |
| 160 | RSI Mantis | Goliath | C | Quantum Drive | 0.9 | 0.0058 | 155.2 | 219 |
| 161 | RSI Meteor | Goliath | C | Quantum Drive | 0.9 | 0.0058 | 155.2 | 219 |
| 162 | RSI Scorpius | Goliath | C | Quantum Drive | 0.9 | 0.0058 | 155.2 | 219 |
| 163 | RSI Scorpius Antares | Goliath | C | Quantum Drive | 0.9 | 0.0058 | 155.2 | 219 |
| 164 | Anvil Terrapin Medic | Voyage | B | Quantum Drive | 1.4 | 0.009114 | 153.6 | 208 |
| 165 | Anvil Terrapin Medic | Eos ★ | C | Quantum Drive | 1.4 | 0.009114 | 153.6 | 199 |
| 166 | Aegis Eclipse | FoxFire | B | Quantum Drive | 0.9 | 0.00588 | 153.1 | 263 |
| 167 | Aegis Sabre | FoxFire | B | Quantum Drive | 0.9 | 0.00588 | 153.1 | 263 |
| 168 | Aegis Sabre Comet | FoxFire | B | Quantum Drive | 0.9 | 0.00588 | 153.1 | 263 |
| 169 | Aegis Sabre Firebird | FoxFire | B | Quantum Drive | 0.9 | 0.00588 | 153.1 | 263 |
| 170 | Aegis Sabre Peregrine | FoxFire | B | Quantum Drive | 0.9 | 0.00588 | 153.1 | 263 |
| 171 | Anvil C8 Pisces | FoxFire | B | Quantum Drive | 0.9 | 0.00588 | 153.1 | 263 |
| 172 | Anvil C8R Pisces Rescue | FoxFire | B | Quantum Drive | 0.9 | 0.00588 | 153.1 | 263 |
| 173 | Anvil C8X Pisces Expedition | FoxFire | B | Quantum Drive | 0.9 | 0.00588 | 153.1 | 263 |
| 174 | Anvil F7C Hornet Mk II | FoxFire | B | Quantum Drive | 0.9 | 0.00588 | 153.1 | 263 |
| 175 | Anvil F7C-R Hornet Tracker Mk II | FoxFire | B | Quantum Drive | 0.9 | 0.00588 | 153.1 | 263 |
| 176 | Anvil F7C-S Hornet Ghost Mk II | FoxFire | B | Quantum Drive | 0.9 | 0.00588 | 153.1 | 263 |
| 177 | Anvil Hurricane | FoxFire | B | Quantum Drive | 0.9 | 0.00588 | 153.1 | 263 |
| 178 | Aopoa San'tok.yāi | FoxFire | B | Quantum Drive | 0.9 | 0.00588 | 153.1 | 263 |
| 179 | Crusader Intrepid | FoxFire ★ | B | Quantum Drive | 0.9 | 0.00588 | 153.1 | 263 |
| 180 | Drake Vulture | FoxFire | B | Quantum Drive | 0.9 | 0.00588 | 153.1 | 263 |
| 181 | Gatac Syulen | FoxFire ★ | B | Quantum Drive | 0.9 | 0.00588 | 153.1 | 263 |
| 182 | MISC Fortune | FoxFire | B | Quantum Drive | 0.9 | 0.00588 | 153.1 | 263 |
| 183 | MISC Prospector | FoxFire | B | Quantum Drive | 0.9 | 0.00588 | 153.1 | 263 |
| 184 | Origin 100i | FoxFire | B | Quantum Drive | 0.9 | 0.00588 | 153.1 | 263 |
| 185 | Origin 125a | FoxFire | B | Quantum Drive | 0.9 | 0.00588 | 153.1 | 263 |
| 186 | Origin 135c | FoxFire | B | Quantum Drive | 0.9 | 0.00588 | 153.1 | 263 |
| 187 | Origin 315p | FoxFire | B | Quantum Drive | 0.9 | 0.00588 | 153.1 | 263 |
| 188 | RSI Aurora Mk II | FoxFire | B | Quantum Drive | 0.9 | 0.00588 | 153.1 | 263 |
| 189 | RSI Mantis | FoxFire | B | Quantum Drive | 0.9 | 0.00588 | 153.1 | 263 |
| 190 | RSI Meteor | FoxFire | B | Quantum Drive | 0.9 | 0.00588 | 153.1 | 263 |
| 191 | RSI Scorpius | FoxFire | B | Quantum Drive | 0.9 | 0.00588 | 153.1 | 263 |
| 192 | RSI Scorpius Antares | FoxFire | B | Quantum Drive | 0.9 | 0.00588 | 153.1 | 263 |
| 193 | Anvil Terrapin | Rush | C | Quantum Drive | 1.6 | 0.010682 | 149.8 | 209 |
| 194 | Drake Cutter Rambler | Burst | B | Quantum Drive | 1.7 | 0.011368 | 149.5 | 230 |
| 195 | Aegis Eclipse | Vulcan | D | Quantum Drive | 0.9 | 0.006076 | 148.1 | 197 |
| 196 | Aegis Sabre | Vulcan | D | Quantum Drive | 0.9 | 0.006076 | 148.1 | 197 |
| 197 | Aegis Sabre Comet | Vulcan | D | Quantum Drive | 0.9 | 0.006076 | 148.1 | 197 |
| 198 | Aegis Sabre Firebird | Vulcan | D | Quantum Drive | 0.9 | 0.006076 | 148.1 | 197 |
| 199 | Aegis Sabre Peregrine | Vulcan | D | Quantum Drive | 0.9 | 0.006076 | 148.1 | 197 |
| 200 | Anvil C8 Pisces | Vulcan | D | Quantum Drive | 0.9 | 0.006076 | 148.1 | 197 |
| 201 | Anvil C8R Pisces Rescue | Vulcan | D | Quantum Drive | 0.9 | 0.006076 | 148.1 | 197 |
| 202 | Anvil C8X Pisces Expedition | Vulcan | D | Quantum Drive | 0.9 | 0.006076 | 148.1 | 197 |
| 203 | Anvil F7C Hornet Mk II | Vulcan | D | Quantum Drive | 0.9 | 0.006076 | 148.1 | 197 |
| 204 | Anvil F7C-R Hornet Tracker Mk II | Vulcan | D | Quantum Drive | 0.9 | 0.006076 | 148.1 | 197 |
| 205 | Anvil F7C-S Hornet Ghost Mk II | Vulcan | D | Quantum Drive | 0.9 | 0.006076 | 148.1 | 197 |
| 206 | Anvil Hurricane | Vulcan | D | Quantum Drive | 0.9 | 0.006076 | 148.1 | 197 |
| 207 | Aopoa San'tok.yāi | Vulcan | D | Quantum Drive | 0.9 | 0.006076 | 148.1 | 197 |
| 208 | Crusader Intrepid | Vulcan | D | Quantum Drive | 0.9 | 0.006076 | 148.1 | 197 |
| 209 | Drake Vulture | Vulcan | D | Quantum Drive | 0.9 | 0.006076 | 148.1 | 197 |
| 210 | Gatac Syulen | Vulcan | D | Quantum Drive | 0.9 | 0.006076 | 148.1 | 197 |
| 211 | MISC Fortune | Vulcan | D | Quantum Drive | 0.9 | 0.006076 | 148.1 | 197 |
| 212 | MISC Prospector | Vulcan | D | Quantum Drive | 0.9 | 0.006076 | 148.1 | 197 |
| 213 | Origin 100i | Vulcan | D | Quantum Drive | 0.9 | 0.006076 | 148.1 | 197 |
| 214 | Origin 125a | Vulcan | D | Quantum Drive | 0.9 | 0.006076 | 148.1 | 197 |
| 215 | Origin 135c | Vulcan | D | Quantum Drive | 0.9 | 0.006076 | 148.1 | 197 |
| 216 | Origin 315p | Vulcan | D | Quantum Drive | 0.9 | 0.006076 | 148.1 | 197 |
| 217 | RSI Aurora Mk II | Vulcan | D | Quantum Drive | 0.9 | 0.006076 | 148.1 | 197 |
| 218 | RSI Mantis | Vulcan | D | Quantum Drive | 0.9 | 0.006076 | 148.1 | 197 |
| 219 | RSI Meteor | Vulcan | D | Quantum Drive | 0.9 | 0.006076 | 148.1 | 197 |
| 220 | RSI Scorpius | Vulcan | D | Quantum Drive | 0.9 | 0.006076 | 148.1 | 197 |
| 221 | RSI Scorpius Antares | Vulcan | D | Quantum Drive | 0.9 | 0.006076 | 148.1 | 197 |
| 222 | Anvil Gladiator | Atlas | A | Quantum Drive | 1.1 | 0.007546 | 145.8 | 259 |
| 223 | Banu Defender | Atlas | A | Quantum Drive | 1.1 | 0.007546 | 145.8 | 259 |
| 224 | Drake Cutter | Colossus | B | Quantum Drive | 0.8 | 0.005488 | 145.8 | 241 |
| 225 | Drake Cutter Scout | Colossus | B | Quantum Drive | 0.8 | 0.005488 | 145.8 | 241 |
| 226 | Drake Golem OX | Atlas | A | Quantum Drive | 1.1 | 0.007546 | 145.8 | 259 |
| 227 | MISC Hull A | Hyperion | B | Quantum Drive | 1.2 | 0.008232 | 145.8 | 219 |
| 228 | MISC Reliant Sen | Colossus | B | Quantum Drive | 0.8 | 0.005488 | 145.8 | 241 |
| 229 | RSI Salvation | Colossus ★ | B | Quantum Drive | 0.8 | 0.005488 | 145.8 | 241 |
| 230 | Anvil Terrapin Medic | Expedition | C | Quantum Drive | 1.4 | 0.0098 | 142.9 | 189 |
| 231 | C.O. Mustang Beta | LightFire | C | Quantum Drive | 0.7 | 0.0049 | 142.9 | 239 |
| 232 | Drake Buccaneer | LightFire | C | Quantum Drive | 0.7 | 0.0049 | 142.9 | 239 |
| 233 | MISC Reliant Kore | LightFire | C | Quantum Drive | 0.7 | 0.0049 | 142.9 | 239 |
| 234 | MISC Reliant Mako | LightFire | C | Quantum Drive | 0.7 | 0.0049 | 142.9 | 239 |
| 235 | MISC Reliant Tana | LightFire | C | Quantum Drive | 0.7 | 0.0049 | 142.9 | 239 |
| 236 | Origin 300i | LightFire | C | Quantum Drive | 0.7 | 0.0049 | 142.9 | 239 |
| 237 | Origin 325a | LightFire | C | Quantum Drive | 0.7 | 0.0049 | 142.9 | 239 |
| 238 | Anvil Terrapin | Burst | B | Quantum Drive | 1.6 | 0.011368 | 140.7 | 230 |
| 239 | Anvil Terrapin Medic | Flood | D | Quantum Drive | 1.4 | 0.010094 | 138.7 | 188 |
| 240 | Anvil Terrapin Medic | Wayfare | D | Quantum Drive | 1.4 | 0.010094 | 138.7 | 170 |
| 241 | Drake Cutter | Goliath | C | Quantum Drive | 0.8 | 0.0058 | 137.9 | 219 |
| 242 | Drake Cutter Scout | Goliath | C | Quantum Drive | 0.8 | 0.0058 | 137.9 | 219 |
| 243 | MISC Reliant Sen | Goliath ★ | C | Quantum Drive | 0.8 | 0.0058 | 137.9 | 219 |
| 244 | RSI Salvation | Goliath | C | Quantum Drive | 0.8 | 0.0058 | 137.9 | 219 |
| 245 | Drake Cutter | FoxFire ★ | B | Quantum Drive | 0.8 | 0.00588 | 136.1 | 263 |
| 246 | Drake Cutter Scout | FoxFire ★ | B | Quantum Drive | 0.8 | 0.00588 | 136.1 | 263 |
| 247 | MISC Reliant Sen | FoxFire | B | Quantum Drive | 0.8 | 0.00588 | 136.1 | 263 |
| 248 | RSI Salvation | FoxFire | B | Quantum Drive | 0.8 | 0.00588 | 136.1 | 263 |
| 249 | Anvil Gladiator | Hyperion | B | Quantum Drive | 1.1 | 0.008232 | 133.6 | 219 |
| 250 | Banu Defender | Hyperion | B | Quantum Drive | 1.1 | 0.008232 | 133.6 | 219 |
| 251 | Drake Golem OX | Hyperion | B | Quantum Drive | 1.1 | 0.008232 | 133.6 | 219 |
| 252 | C.O. Nomad | Atlas | A | Quantum Drive | 1 | 0.007546 | 132.5 | 259 |
| 253 | Drake Clipper | Atlas | A | Quantum Drive | 1 | 0.007546 | 132.5 | 259 |
| 254 | Drake Golem | Atlas | A | Quantum Drive | 1 | 0.007546 | 132.5 | 259 |
| 255 | Drake Herald | Atlas | A | Quantum Drive | 1 | 0.007546 | 132.5 | 259 |
| 256 | MISC Starlite | Atlas | A | Quantum Drive | 1 | 0.007546 | 132.5 | 259 |
| 257 | Drake Cutter | Vulcan | D | Quantum Drive | 0.8 | 0.006076 | 131.7 | 197 |
| 258 | Drake Cutter Scout | Vulcan | D | Quantum Drive | 0.8 | 0.006076 | 131.7 | 197 |
| 259 | MISC Reliant Sen | Vulcan | D | Quantum Drive | 0.8 | 0.006076 | 131.7 | 197 |
| 260 | RSI Salvation | Vulcan | D | Quantum Drive | 0.8 | 0.006076 | 131.7 | 197 |
| 261 | MISC Hull A | Voyage | B | Quantum Drive | 1.2 | 0.009114 | 131.7 | 208 |
| 262 | MISC Hull A | Eos | C | Quantum Drive | 1.2 | 0.009114 | 131.7 | 199 |
| 263 | Anvil Terrapin Medic | Rush | C | Quantum Drive | 1.4 | 0.010682 | 131.1 | 209 |
| 264 | C.O. Mustang Beta | Colossus | B | Quantum Drive | 0.7 | 0.005488 | 127.6 | 241 |
| 265 | Drake Buccaneer | Colossus | B | Quantum Drive | 0.7 | 0.005488 | 127.6 | 241 |
| 266 | MISC Reliant Kore | Colossus | B | Quantum Drive | 0.7 | 0.005488 | 127.6 | 241 |
| 267 | MISC Reliant Mako | Colossus | B | Quantum Drive | 0.7 | 0.005488 | 127.6 | 241 |
| 268 | MISC Reliant Tana | Colossus | B | Quantum Drive | 0.7 | 0.005488 | 127.6 | 241 |
| 269 | Origin 300i | Colossus | B | Quantum Drive | 0.7 | 0.005488 | 127.6 | 241 |
| 270 | Origin 325a | Colossus | B | Quantum Drive | 0.7 | 0.005488 | 127.6 | 241 |
| 271 | Anvil Terrapin Medic | Burst | B | Quantum Drive | 1.4 | 0.011368 | 123.2 | 230 |
| 272 | Aegis Avenger Stalker | LightFire | C | Quantum Drive | 0.6 | 0.0049 | 122.4 | 239 |
| 273 | Aegis Avenger Titan | LightFire | C | Quantum Drive | 0.6 | 0.0049 | 122.4 | 239 |
| 274 | Aegis Avenger Titan Renegade | LightFire | C | Quantum Drive | 0.6 | 0.0049 | 122.4 | 239 |
| 275 | Aegis Avenger Warlock | LightFire | C | Quantum Drive | 0.6 | 0.0049 | 122.4 | 239 |
| 276 | Aegis Gladius | LightFire | C | Quantum Drive | 0.6 | 0.0049 | 122.4 | 239 |
| 277 | Aegis Gladius Valiant | LightFire | C | Quantum Drive | 0.6 | 0.0049 | 122.4 | 239 |
| 278 | Anvil Arrow | LightFire | C | Quantum Drive | 0.6 | 0.0049 | 122.4 | 239 |
| 279 | Anvil Hawk | LightFire | C | Quantum Drive | 0.6 | 0.0049 | 122.4 | 239 |
| 280 | Aopoa Khartu-al | LightFire | C | Quantum Drive | 0.6 | 0.0049 | 122.4 | 239 |
| 281 | C.O. Mustang Alpha | LightFire | C | Quantum Drive | 0.6 | 0.0049 | 122.4 | 239 |
| 282 | C.O. Mustang Delta | LightFire | C | Quantum Drive | 0.6 | 0.0049 | 122.4 | 239 |
| 283 | C.O. Mustang Gamma | LightFire | C | Quantum Drive | 0.6 | 0.0049 | 122.4 | 239 |
| 284 | Esperia Blade | LightFire | C | Quantum Drive | 0.6 | 0.0049 | 122.4 | 239 |
| 285 | Esperia Talon | LightFire | C | Quantum Drive | 0.6 | 0.0049 | 122.4 | 239 |
| 286 | Esperia Talon Shrike | LightFire | C | Quantum Drive | 0.6 | 0.0049 | 122.4 | 239 |
| 287 | Grey's Basher | LightFire | C | Quantum Drive | 0.6 | 0.0049 | 122.4 | 239 |
| 288 | Kruger L-21 Wolf | LightFire | C | Quantum Drive | 0.6 | 0.0049 | 122.4 | 239 |
| 289 | Kruger L-22 Alpha Wolf | LightFire | C | Quantum Drive | 0.6 | 0.0049 | 122.4 | 239 |
| 290 | Mirai Razor | LightFire ★ | C | Quantum Drive | 0.6 | 0.0049 | 122.4 | 239 |
| 291 | Mirai Razor EX | LightFire ★ | C | Quantum Drive | 0.6 | 0.0049 | 122.4 | 239 |
| 292 | Mirai Razor LX | LightFire ★ | C | Quantum Drive | 0.6 | 0.0049 | 122.4 | 239 |
| 293 | MISC Hull A | Expedition | C | Quantum Drive | 1.2 | 0.0098 | 122.4 | 189 |
| 294 | Origin 350r | LightFire | C | Quantum Drive | 0.6 | 0.0049 | 122.4 | 239 |
| 295 | Origin 85X Limited | LightFire | C | Quantum Drive | 0.6 | 0.0049 | 122.4 | 239 |
| 296 | Origin M50 Interceptor | LightFire ★ | C | Quantum Drive | 0.6 | 0.0049 | 122.4 | 239 |
| 297 | C.O. Nomad | Hyperion | B | Quantum Drive | 1 | 0.008232 | 121.5 | 219 |
| 298 | Drake Clipper | Hyperion | B | Quantum Drive | 1 | 0.008232 | 121.5 | 219 |
| 299 | Drake Golem | Hyperion | B | Quantum Drive | 1 | 0.008232 | 121.5 | 219 |
| 300 | Drake Herald | Hyperion | B | Quantum Drive | 1 | 0.008232 | 121.5 | 219 |
| 301 | MISC Starlite | Hyperion | B | Quantum Drive | 1 | 0.008232 | 121.5 | 219 |
| 302 | Anvil Gladiator | Voyage | B | Quantum Drive | 1.1 | 0.009114 | 120.7 | 208 |
| 303 | Anvil Gladiator | Eos | C | Quantum Drive | 1.1 | 0.009114 | 120.7 | 199 |
| 304 | Banu Defender | Voyage | B | Quantum Drive | 1.1 | 0.009114 | 120.7 | 208 |
| 305 | Banu Defender | Eos | C | Quantum Drive | 1.1 | 0.009114 | 120.7 | 199 |
| 306 | Drake Golem OX | Voyage | B | Quantum Drive | 1.1 | 0.009114 | 120.7 | 208 |
| 307 | Drake Golem OX | Eos | C | Quantum Drive | 1.1 | 0.009114 | 120.7 | 199 |
| 308 | C.O. Mustang Beta | Goliath | C | Quantum Drive | 0.7 | 0.0058 | 120.7 | 219 |
| 309 | Drake Buccaneer | Goliath | C | Quantum Drive | 0.7 | 0.0058 | 120.7 | 219 |
| 310 | MISC Reliant Kore | Goliath | C | Quantum Drive | 0.7 | 0.0058 | 120.7 | 219 |
| 311 | MISC Reliant Mako | Goliath | C | Quantum Drive | 0.7 | 0.0058 | 120.7 | 219 |
| 312 | MISC Reliant Tana | Goliath | C | Quantum Drive | 0.7 | 0.0058 | 120.7 | 219 |
| 313 | Origin 300i | Goliath | C | Quantum Drive | 0.7 | 0.0058 | 120.7 | 219 |
| 314 | Origin 325a | Goliath | C | Quantum Drive | 0.7 | 0.0058 | 120.7 | 219 |
| 315 | Aegis Eclipse | Atlas | A | Quantum Drive | 0.9 | 0.007546 | 119.3 | 259 |
| 316 | Aegis Sabre | Atlas | A | Quantum Drive | 0.9 | 0.007546 | 119.3 | 259 |
| 317 | Aegis Sabre Comet | Atlas | A | Quantum Drive | 0.9 | 0.007546 | 119.3 | 259 |
| 318 | Aegis Sabre Firebird | Atlas | A | Quantum Drive | 0.9 | 0.007546 | 119.3 | 259 |
| 319 | Aegis Sabre Peregrine | Atlas | A | Quantum Drive | 0.9 | 0.007546 | 119.3 | 259 |
| 320 | Anvil C8 Pisces | Atlas | A | Quantum Drive | 0.9 | 0.007546 | 119.3 | 259 |
| 321 | Anvil C8R Pisces Rescue | Atlas | A | Quantum Drive | 0.9 | 0.007546 | 119.3 | 259 |
| 322 | Anvil C8X Pisces Expedition | Atlas | A | Quantum Drive | 0.9 | 0.007546 | 119.3 | 259 |
| 323 | Anvil F7C Hornet Mk II | Atlas | A | Quantum Drive | 0.9 | 0.007546 | 119.3 | 259 |
| 324 | Anvil F7C-R Hornet Tracker Mk II | Atlas | A | Quantum Drive | 0.9 | 0.007546 | 119.3 | 259 |
| 325 | Anvil F7C-S Hornet Ghost Mk II | Atlas | A | Quantum Drive | 0.9 | 0.007546 | 119.3 | 259 |
| 326 | Anvil Hurricane | Atlas | A | Quantum Drive | 0.9 | 0.007546 | 119.3 | 259 |
| 327 | Aopoa San'tok.yāi | Atlas | A | Quantum Drive | 0.9 | 0.007546 | 119.3 | 259 |
| 328 | Crusader Intrepid | Atlas | A | Quantum Drive | 0.9 | 0.007546 | 119.3 | 259 |
| 329 | Drake Vulture | Atlas | A | Quantum Drive | 0.9 | 0.007546 | 119.3 | 259 |
| 330 | Gatac Syulen | Atlas | A | Quantum Drive | 0.9 | 0.007546 | 119.3 | 259 |
| 331 | MISC Fortune | Atlas | A | Quantum Drive | 0.9 | 0.007546 | 119.3 | 259 |
| 332 | MISC Prospector | Atlas | A | Quantum Drive | 0.9 | 0.007546 | 119.3 | 259 |
| 333 | Origin 100i | Atlas | A | Quantum Drive | 0.9 | 0.007546 | 119.3 | 259 |
| 334 | Origin 125a | Atlas | A | Quantum Drive | 0.9 | 0.007546 | 119.3 | 259 |
| 335 | Origin 135c | Atlas | A | Quantum Drive | 0.9 | 0.007546 | 119.3 | 259 |
| 336 | Origin 315p | Atlas | A | Quantum Drive | 0.9 | 0.007546 | 119.3 | 259 |
| 337 | RSI Aurora Mk II | Atlas | A | Quantum Drive | 0.9 | 0.007546 | 119.3 | 259 |
| 338 | RSI Mantis | Atlas | A | Quantum Drive | 0.9 | 0.007546 | 119.3 | 259 |
| 339 | RSI Meteor | Atlas | A | Quantum Drive | 0.9 | 0.007546 | 119.3 | 259 |
| 340 | RSI Scorpius | Atlas | A | Quantum Drive | 0.9 | 0.007546 | 119.3 | 259 |
| 341 | RSI Scorpius Antares | Atlas | A | Quantum Drive | 0.9 | 0.007546 | 119.3 | 259 |
| 342 | C.O. Mustang Beta | FoxFire | B | Quantum Drive | 0.7 | 0.00588 | 119.0 | 263 |
| 343 | Drake Buccaneer | FoxFire | B | Quantum Drive | 0.7 | 0.00588 | 119.0 | 263 |
| 344 | MISC Reliant Kore | FoxFire | B | Quantum Drive | 0.7 | 0.00588 | 119.0 | 263 |
| 345 | MISC Reliant Mako | FoxFire | B | Quantum Drive | 0.7 | 0.00588 | 119.0 | 263 |
| 346 | MISC Reliant Tana | FoxFire | B | Quantum Drive | 0.7 | 0.00588 | 119.0 | 263 |
| 347 | Origin 300i | FoxFire | B | Quantum Drive | 0.7 | 0.00588 | 119.0 | 263 |
| 348 | Origin 325a | FoxFire | B | Quantum Drive | 0.7 | 0.00588 | 119.0 | 263 |
| 349 | MISC Hull A | Flood | D | Quantum Drive | 1.2 | 0.010094 | 118.9 | 188 |
| 350 | MISC Hull A | Wayfare | D | Quantum Drive | 1.2 | 0.010094 | 118.9 | 170 |
| 351 | C.O. Mustang Beta | Vulcan | D | Quantum Drive | 0.7 | 0.006076 | 115.2 | 197 |
| 352 | Drake Buccaneer | Vulcan | D | Quantum Drive | 0.7 | 0.006076 | 115.2 | 197 |
| 353 | MISC Reliant Kore | Vulcan | D | Quantum Drive | 0.7 | 0.006076 | 115.2 | 197 |
| 354 | MISC Reliant Mako | Vulcan | D | Quantum Drive | 0.7 | 0.006076 | 115.2 | 197 |
| 355 | MISC Reliant Tana | Vulcan | D | Quantum Drive | 0.7 | 0.006076 | 115.2 | 197 |
| 356 | Origin 300i | Vulcan | D | Quantum Drive | 0.7 | 0.006076 | 115.2 | 197 |
| 357 | Origin 325a | Vulcan | D | Quantum Drive | 0.7 | 0.006076 | 115.2 | 197 |
| 358 | MISC Hull A | Rush | C | Quantum Drive | 1.2 | 0.010682 | 112.3 | 209 |
| 359 | Anvil Gladiator | Expedition | C | Quantum Drive | 1.1 | 0.0098 | 112.2 | 189 |
| 360 | Banu Defender | Expedition | C | Quantum Drive | 1.1 | 0.0098 | 112.2 | 189 |
| 361 | Drake Golem OX | Expedition | C | Quantum Drive | 1.1 | 0.0098 | 112.2 | 189 |
| 362 | C.O. Nomad | Voyage | B | Quantum Drive | 1 | 0.009114 | 109.7 | 208 |
| 363 | C.O. Nomad | Eos | C | Quantum Drive | 1 | 0.009114 | 109.7 | 199 |
| 364 | Drake Clipper | Voyage | B | Quantum Drive | 1 | 0.009114 | 109.7 | 208 |
| 365 | Drake Clipper | Eos | C | Quantum Drive | 1 | 0.009114 | 109.7 | 199 |
| 366 | Drake Golem | Voyage | B | Quantum Drive | 1 | 0.009114 | 109.7 | 208 |
| 367 | Drake Golem | Eos | C | Quantum Drive | 1 | 0.009114 | 109.7 | 199 |
| 368 | Drake Herald | Voyage | B | Quantum Drive | 1 | 0.009114 | 109.7 | 208 |
| 369 | Drake Herald | Eos | C | Quantum Drive | 1 | 0.009114 | 109.7 | 199 |
| 370 | MISC Starlite | Voyage | B | Quantum Drive | 1 | 0.009114 | 109.7 | 208 |
| 371 | MISC Starlite | Eos | C | Quantum Drive | 1 | 0.009114 | 109.7 | 199 |
| 372 | Aegis Avenger Stalker | Colossus | B | Quantum Drive | 0.6 | 0.005488 | 109.3 | 241 |
| 373 | Aegis Avenger Titan | Colossus | B | Quantum Drive | 0.6 | 0.005488 | 109.3 | 241 |
| 374 | Aegis Avenger Titan Renegade | Colossus | B | Quantum Drive | 0.6 | 0.005488 | 109.3 | 241 |
| 375 | Aegis Avenger Warlock | Colossus | B | Quantum Drive | 0.6 | 0.005488 | 109.3 | 241 |
| 376 | Aegis Eclipse | Hyperion | B | Quantum Drive | 0.9 | 0.008232 | 109.3 | 219 |
| 377 | Aegis Gladius | Colossus | B | Quantum Drive | 0.6 | 0.005488 | 109.3 | 241 |
| 378 | Aegis Gladius Valiant | Colossus | B | Quantum Drive | 0.6 | 0.005488 | 109.3 | 241 |
| 379 | Aegis Sabre | Hyperion | B | Quantum Drive | 0.9 | 0.008232 | 109.3 | 219 |
| 380 | Aegis Sabre Comet | Hyperion | B | Quantum Drive | 0.9 | 0.008232 | 109.3 | 219 |
| 381 | Aegis Sabre Firebird | Hyperion | B | Quantum Drive | 0.9 | 0.008232 | 109.3 | 219 |
| 382 | Aegis Sabre Peregrine | Hyperion | B | Quantum Drive | 0.9 | 0.008232 | 109.3 | 219 |
| 383 | Anvil Arrow | Colossus | B | Quantum Drive | 0.6 | 0.005488 | 109.3 | 241 |
| 384 | Anvil C8 Pisces | Hyperion | B | Quantum Drive | 0.9 | 0.008232 | 109.3 | 219 |
| 385 | Anvil C8R Pisces Rescue | Hyperion | B | Quantum Drive | 0.9 | 0.008232 | 109.3 | 219 |
| 386 | Anvil C8X Pisces Expedition | Hyperion | B | Quantum Drive | 0.9 | 0.008232 | 109.3 | 219 |
| 387 | Anvil F7C Hornet Mk II | Hyperion | B | Quantum Drive | 0.9 | 0.008232 | 109.3 | 219 |
| 388 | Anvil F7C-R Hornet Tracker Mk II | Hyperion | B | Quantum Drive | 0.9 | 0.008232 | 109.3 | 219 |
| 389 | Anvil F7C-S Hornet Ghost Mk II | Hyperion | B | Quantum Drive | 0.9 | 0.008232 | 109.3 | 219 |
| 390 | Anvil Hawk | Colossus | B | Quantum Drive | 0.6 | 0.005488 | 109.3 | 241 |
| 391 | Anvil Hurricane | Hyperion | B | Quantum Drive | 0.9 | 0.008232 | 109.3 | 219 |
| 392 | Aopoa Khartu-al | Colossus | B | Quantum Drive | 0.6 | 0.005488 | 109.3 | 241 |
| 393 | Aopoa San'tok.yāi | Hyperion | B | Quantum Drive | 0.9 | 0.008232 | 109.3 | 219 |
| 394 | C.O. Mustang Alpha | Colossus | B | Quantum Drive | 0.6 | 0.005488 | 109.3 | 241 |
| 395 | C.O. Mustang Delta | Colossus | B | Quantum Drive | 0.6 | 0.005488 | 109.3 | 241 |
| 396 | C.O. Mustang Gamma | Colossus | B | Quantum Drive | 0.6 | 0.005488 | 109.3 | 241 |
| 397 | Crusader Intrepid | Hyperion | B | Quantum Drive | 0.9 | 0.008232 | 109.3 | 219 |
| 398 | Drake Vulture | Hyperion | B | Quantum Drive | 0.9 | 0.008232 | 109.3 | 219 |
| 399 | Esperia Blade | Colossus | B | Quantum Drive | 0.6 | 0.005488 | 109.3 | 241 |
| 400 | Esperia Talon | Colossus | B | Quantum Drive | 0.6 | 0.005488 | 109.3 | 241 |
| 401 | Esperia Talon Shrike | Colossus | B | Quantum Drive | 0.6 | 0.005488 | 109.3 | 241 |
| 402 | Gatac Syulen | Hyperion | B | Quantum Drive | 0.9 | 0.008232 | 109.3 | 219 |
| 403 | Grey's Basher | Colossus | B | Quantum Drive | 0.6 | 0.005488 | 109.3 | 241 |
| 404 | Kruger L-21 Wolf | Colossus | B | Quantum Drive | 0.6 | 0.005488 | 109.3 | 241 |
| 405 | Kruger L-22 Alpha Wolf | Colossus | B | Quantum Drive | 0.6 | 0.005488 | 109.3 | 241 |
| 406 | Mirai Razor | Colossus | B | Quantum Drive | 0.6 | 0.005488 | 109.3 | 241 |
| 407 | Mirai Razor EX | Colossus | B | Quantum Drive | 0.6 | 0.005488 | 109.3 | 241 |
| 408 | Mirai Razor LX | Colossus | B | Quantum Drive | 0.6 | 0.005488 | 109.3 | 241 |
| 409 | MISC Fortune | Hyperion | B | Quantum Drive | 0.9 | 0.008232 | 109.3 | 219 |
| 410 | MISC Prospector | Hyperion | B | Quantum Drive | 0.9 | 0.008232 | 109.3 | 219 |
| 411 | Origin 100i | Hyperion | B | Quantum Drive | 0.9 | 0.008232 | 109.3 | 219 |
| 412 | Origin 125a | Hyperion | B | Quantum Drive | 0.9 | 0.008232 | 109.3 | 219 |
| 413 | Origin 135c | Hyperion | B | Quantum Drive | 0.9 | 0.008232 | 109.3 | 219 |
| 414 | Origin 315p | Hyperion | B | Quantum Drive | 0.9 | 0.008232 | 109.3 | 219 |
| 415 | Origin 350r | Colossus | B | Quantum Drive | 0.6 | 0.005488 | 109.3 | 241 |
| 416 | Origin 85X Limited | Colossus | B | Quantum Drive | 0.6 | 0.005488 | 109.3 | 241 |
| 417 | Origin M50 Interceptor | Colossus | B | Quantum Drive | 0.6 | 0.005488 | 109.3 | 241 |
| 418 | RSI Aurora Mk II | Hyperion | B | Quantum Drive | 0.9 | 0.008232 | 109.3 | 219 |
| 419 | RSI Mantis | Hyperion | B | Quantum Drive | 0.9 | 0.008232 | 109.3 | 219 |
| 420 | RSI Meteor | Hyperion | B | Quantum Drive | 0.9 | 0.008232 | 109.3 | 219 |
| 421 | RSI Scorpius | Hyperion | B | Quantum Drive | 0.9 | 0.008232 | 109.3 | 219 |
| 422 | RSI Scorpius Antares | Hyperion | B | Quantum Drive | 0.9 | 0.008232 | 109.3 | 219 |
| 423 | Anvil Gladiator | Flood | D | Quantum Drive | 1.1 | 0.010094 | 109.0 | 188 |
| 424 | Anvil Gladiator | Wayfare | D | Quantum Drive | 1.1 | 0.010094 | 109.0 | 170 |
| 425 | Banu Defender | Flood | D | Quantum Drive | 1.1 | 0.010094 | 109.0 | 188 |
| 426 | Banu Defender | Wayfare | D | Quantum Drive | 1.1 | 0.010094 | 109.0 | 170 |
| 427 | Drake Golem OX | Flood | D | Quantum Drive | 1.1 | 0.010094 | 109.0 | 188 |
| 428 | Drake Golem OX | Wayfare | D | Quantum Drive | 1.1 | 0.010094 | 109.0 | 170 |
| 429 | Drake Cutter | Atlas | A | Quantum Drive | 0.8 | 0.007546 | 106.0 | 259 |
| 430 | Drake Cutter Scout | Atlas | A | Quantum Drive | 0.8 | 0.007546 | 106.0 | 259 |
| 431 | MISC Reliant Sen | Atlas | A | Quantum Drive | 0.8 | 0.007546 | 106.0 | 259 |
| 432 | RSI Salvation | Atlas | A | Quantum Drive | 0.8 | 0.007546 | 106.0 | 259 |
| 433 | MISC Hull A | Burst | B | Quantum Drive | 1.2 | 0.011368 | 105.6 | 230 |
| 434 | Aegis Avenger Stalker | Goliath | C | Quantum Drive | 0.6 | 0.0058 | 103.4 | 219 |
| 435 | Aegis Avenger Titan | Goliath | C | Quantum Drive | 0.6 | 0.0058 | 103.4 | 219 |
| 436 | Aegis Avenger Titan Renegade | Goliath | C | Quantum Drive | 0.6 | 0.0058 | 103.4 | 219 |
| 437 | Aegis Avenger Warlock | Goliath | C | Quantum Drive | 0.6 | 0.0058 | 103.4 | 219 |
| 438 | Aegis Gladius | Goliath | C | Quantum Drive | 0.6 | 0.0058 | 103.4 | 219 |
| 439 | Aegis Gladius Valiant | Goliath | C | Quantum Drive | 0.6 | 0.0058 | 103.4 | 219 |
| 440 | Anvil Arrow | Goliath | C | Quantum Drive | 0.6 | 0.0058 | 103.4 | 219 |
| 441 | Anvil Hawk | Goliath | C | Quantum Drive | 0.6 | 0.0058 | 103.4 | 219 |
| 442 | Aopoa Khartu-al | Goliath | C | Quantum Drive | 0.6 | 0.0058 | 103.4 | 219 |
| 443 | C.O. Mustang Alpha | Goliath | C | Quantum Drive | 0.6 | 0.0058 | 103.4 | 219 |
| 444 | C.O. Mustang Delta | Goliath | C | Quantum Drive | 0.6 | 0.0058 | 103.4 | 219 |
| 445 | C.O. Mustang Gamma | Goliath | C | Quantum Drive | 0.6 | 0.0058 | 103.4 | 219 |
| 446 | Esperia Blade | Goliath | C | Quantum Drive | 0.6 | 0.0058 | 103.4 | 219 |
| 447 | Esperia Talon | Goliath | C | Quantum Drive | 0.6 | 0.0058 | 103.4 | 219 |
| 448 | Esperia Talon Shrike | Goliath | C | Quantum Drive | 0.6 | 0.0058 | 103.4 | 219 |
| 449 | Grey's Basher | Goliath | C | Quantum Drive | 0.6 | 0.0058 | 103.4 | 219 |
| 450 | Kruger L-21 Wolf | Goliath | C | Quantum Drive | 0.6 | 0.0058 | 103.4 | 219 |
| 451 | Kruger L-22 Alpha Wolf | Goliath | C | Quantum Drive | 0.6 | 0.0058 | 103.4 | 219 |
| 452 | Mirai Razor | Goliath | C | Quantum Drive | 0.6 | 0.0058 | 103.4 | 219 |
| 453 | Mirai Razor EX | Goliath | C | Quantum Drive | 0.6 | 0.0058 | 103.4 | 219 |
| 454 | Mirai Razor LX | Goliath | C | Quantum Drive | 0.6 | 0.0058 | 103.4 | 219 |
| 455 | Origin 350r | Goliath | C | Quantum Drive | 0.6 | 0.0058 | 103.4 | 219 |
| 456 | Origin 85X Limited | Goliath | C | Quantum Drive | 0.6 | 0.0058 | 103.4 | 219 |
| 457 | Origin M50 Interceptor | Goliath | C | Quantum Drive | 0.6 | 0.0058 | 103.4 | 219 |
| 458 | Anvil Gladiator | Rush | C | Quantum Drive | 1.1 | 0.010682 | 103.0 | 209 |
| 459 | Banu Defender | Rush | C | Quantum Drive | 1.1 | 0.010682 | 103.0 | 209 |
| 460 | Drake Golem OX | Rush | C | Quantum Drive | 1.1 | 0.010682 | 103.0 | 209 |
| 461 | Aegis Avenger Stalker | FoxFire | B | Quantum Drive | 0.6 | 0.00588 | 102.0 | 263 |
| 462 | Aegis Avenger Titan | FoxFire | B | Quantum Drive | 0.6 | 0.00588 | 102.0 | 263 |
| 463 | Aegis Avenger Titan Renegade | FoxFire | B | Quantum Drive | 0.6 | 0.00588 | 102.0 | 263 |
| 464 | Aegis Avenger Warlock | FoxFire | B | Quantum Drive | 0.6 | 0.00588 | 102.0 | 263 |
| 465 | Aegis Gladius | FoxFire | B | Quantum Drive | 0.6 | 0.00588 | 102.0 | 263 |
| 466 | Aegis Gladius Valiant | FoxFire | B | Quantum Drive | 0.6 | 0.00588 | 102.0 | 263 |
| 467 | Anvil Arrow | FoxFire | B | Quantum Drive | 0.6 | 0.00588 | 102.0 | 263 |
| 468 | Anvil Hawk | FoxFire | B | Quantum Drive | 0.6 | 0.00588 | 102.0 | 263 |
| 469 | Aopoa Khartu-al | FoxFire | B | Quantum Drive | 0.6 | 0.00588 | 102.0 | 263 |
| 470 | C.O. Mustang Alpha | FoxFire | B | Quantum Drive | 0.6 | 0.00588 | 102.0 | 263 |
| 471 | C.O. Mustang Delta | FoxFire | B | Quantum Drive | 0.6 | 0.00588 | 102.0 | 263 |
| 472 | C.O. Mustang Gamma | FoxFire | B | Quantum Drive | 0.6 | 0.00588 | 102.0 | 263 |
| 473 | C.O. Nomad | Expedition ★ | C | Quantum Drive | 1 | 0.0098 | 102.0 | 189 |
| 474 | Drake Clipper | Expedition | C | Quantum Drive | 1 | 0.0098 | 102.0 | 189 |
| 475 | Drake Golem | Expedition | C | Quantum Drive | 1 | 0.0098 | 102.0 | 189 |
| 476 | Drake Herald | Expedition ★ | C | Quantum Drive | 1 | 0.0098 | 102.0 | 189 |
| 477 | Esperia Blade | FoxFire | B | Quantum Drive | 0.6 | 0.00588 | 102.0 | 263 |
| 478 | Esperia Talon | FoxFire | B | Quantum Drive | 0.6 | 0.00588 | 102.0 | 263 |
| 479 | Esperia Talon Shrike | FoxFire | B | Quantum Drive | 0.6 | 0.00588 | 102.0 | 263 |
| 480 | Grey's Basher | FoxFire | B | Quantum Drive | 0.6 | 0.00588 | 102.0 | 263 |
| 481 | Kruger L-21 Wolf | FoxFire ★ | B | Quantum Drive | 0.6 | 0.00588 | 102.0 | 263 |
| 482 | Kruger L-22 Alpha Wolf | FoxFire | B | Quantum Drive | 0.6 | 0.00588 | 102.0 | 263 |
| 483 | Mirai Razor | FoxFire | B | Quantum Drive | 0.6 | 0.00588 | 102.0 | 263 |
| 484 | Mirai Razor EX | FoxFire | B | Quantum Drive | 0.6 | 0.00588 | 102.0 | 263 |
| 485 | Mirai Razor LX | FoxFire | B | Quantum Drive | 0.6 | 0.00588 | 102.0 | 263 |
| 486 | MISC Starlite | Expedition | C | Quantum Drive | 1 | 0.0098 | 102.0 | 189 |
| 487 | Origin 350r | FoxFire | B | Quantum Drive | 0.6 | 0.00588 | 102.0 | 263 |
| 488 | Origin 85X Limited | FoxFire | B | Quantum Drive | 0.6 | 0.00588 | 102.0 | 263 |
| 489 | Origin M50 Interceptor | FoxFire | B | Quantum Drive | 0.6 | 0.00588 | 102.0 | 263 |
| 490 | Drake Cutter Rambler | Drift | C | Quantum Drive | 1.7 | 0.01666 | 102.0 | 167 |
| 491 | C.O. Nomad | Flood | D | Quantum Drive | 1 | 0.010094 | 99.1 | 188 |
| 492 | C.O. Nomad | Wayfare | D | Quantum Drive | 1 | 0.010094 | 99.1 | 170 |
| 493 | Drake Clipper | Flood ★ | D | Quantum Drive | 1 | 0.010094 | 99.1 | 188 |
| 494 | Drake Clipper | Wayfare | D | Quantum Drive | 1 | 0.010094 | 99.1 | 170 |
| 495 | Drake Golem | Flood | D | Quantum Drive | 1 | 0.010094 | 99.1 | 188 |
| 496 | Drake Golem | Wayfare | D | Quantum Drive | 1 | 0.010094 | 99.1 | 170 |
| 497 | Drake Herald | Flood | D | Quantum Drive | 1 | 0.010094 | 99.1 | 188 |
| 498 | Drake Herald | Wayfare | D | Quantum Drive | 1 | 0.010094 | 99.1 | 170 |
| 499 | MISC Starlite | Flood | D | Quantum Drive | 1 | 0.010094 | 99.1 | 188 |
| 500 | MISC Starlite | Wayfare | D | Quantum Drive | 1 | 0.010094 | 99.1 | 170 |
| 501 | Aegis Avenger Stalker | Vulcan | D | Quantum Drive | 0.6 | 0.006076 | 98.7 | 197 |
| 502 | Aegis Avenger Titan | Vulcan | D | Quantum Drive | 0.6 | 0.006076 | 98.7 | 197 |
| 503 | Aegis Avenger Titan Renegade | Vulcan | D | Quantum Drive | 0.6 | 0.006076 | 98.7 | 197 |
| 504 | Aegis Avenger Warlock | Vulcan | D | Quantum Drive | 0.6 | 0.006076 | 98.7 | 197 |
| 505 | Aegis Eclipse | Voyage | B | Quantum Drive | 0.9 | 0.009114 | 98.7 | 208 |
| 506 | Aegis Eclipse | Eos | C | Quantum Drive | 0.9 | 0.009114 | 98.7 | 199 |
| 507 | Aegis Gladius | Vulcan | D | Quantum Drive | 0.6 | 0.006076 | 98.7 | 197 |
| 508 | Aegis Gladius Valiant | Vulcan | D | Quantum Drive | 0.6 | 0.006076 | 98.7 | 197 |
| 509 | Aegis Sabre | Voyage | B | Quantum Drive | 0.9 | 0.009114 | 98.7 | 208 |
| 510 | Aegis Sabre | Eos | C | Quantum Drive | 0.9 | 0.009114 | 98.7 | 199 |
| 511 | Aegis Sabre Comet | Voyage | B | Quantum Drive | 0.9 | 0.009114 | 98.7 | 208 |
| 512 | Aegis Sabre Comet | Eos | C | Quantum Drive | 0.9 | 0.009114 | 98.7 | 199 |
| 513 | Aegis Sabre Firebird | Voyage | B | Quantum Drive | 0.9 | 0.009114 | 98.7 | 208 |
| 514 | Aegis Sabre Firebird | Eos | C | Quantum Drive | 0.9 | 0.009114 | 98.7 | 199 |
| 515 | Aegis Sabre Peregrine | Voyage | B | Quantum Drive | 0.9 | 0.009114 | 98.7 | 208 |
| 516 | Aegis Sabre Peregrine | Eos | C | Quantum Drive | 0.9 | 0.009114 | 98.7 | 199 |
| 517 | Anvil Arrow | Vulcan | D | Quantum Drive | 0.6 | 0.006076 | 98.7 | 197 |
| 518 | Anvil C8 Pisces | Voyage | B | Quantum Drive | 0.9 | 0.009114 | 98.7 | 208 |
| 519 | Anvil C8 Pisces | Eos | C | Quantum Drive | 0.9 | 0.009114 | 98.7 | 199 |
| 520 | Anvil C8R Pisces Rescue | Voyage | B | Quantum Drive | 0.9 | 0.009114 | 98.7 | 208 |
| 521 | Anvil C8R Pisces Rescue | Eos | C | Quantum Drive | 0.9 | 0.009114 | 98.7 | 199 |
| 522 | Anvil C8X Pisces Expedition | Voyage | B | Quantum Drive | 0.9 | 0.009114 | 98.7 | 208 |
| 523 | Anvil C8X Pisces Expedition | Eos | C | Quantum Drive | 0.9 | 0.009114 | 98.7 | 199 |
| 524 | Anvil F7C Hornet Mk II | Voyage | B | Quantum Drive | 0.9 | 0.009114 | 98.7 | 208 |
| 525 | Anvil F7C Hornet Mk II | Eos ★ | C | Quantum Drive | 0.9 | 0.009114 | 98.7 | 199 |
| 526 | Anvil F7C-R Hornet Tracker Mk II | Voyage | B | Quantum Drive | 0.9 | 0.009114 | 98.7 | 208 |
| 527 | Anvil F7C-R Hornet Tracker Mk II | Eos ★ | C | Quantum Drive | 0.9 | 0.009114 | 98.7 | 199 |
| 528 | Anvil F7C-S Hornet Ghost Mk II | Voyage | B | Quantum Drive | 0.9 | 0.009114 | 98.7 | 208 |
| 529 | Anvil F7C-S Hornet Ghost Mk II | Eos | C | Quantum Drive | 0.9 | 0.009114 | 98.7 | 199 |
| 530 | Anvil Hawk | Vulcan | D | Quantum Drive | 0.6 | 0.006076 | 98.7 | 197 |
| 531 | Anvil Hurricane | Voyage | B | Quantum Drive | 0.9 | 0.009114 | 98.7 | 208 |
| 532 | Anvil Hurricane | Eos | C | Quantum Drive | 0.9 | 0.009114 | 98.7 | 199 |
| 533 | Aopoa Khartu-al | Vulcan | D | Quantum Drive | 0.6 | 0.006076 | 98.7 | 197 |
| 534 | Aopoa San'tok.yāi | Voyage | B | Quantum Drive | 0.9 | 0.009114 | 98.7 | 208 |
| 535 | Aopoa San'tok.yāi | Eos | C | Quantum Drive | 0.9 | 0.009114 | 98.7 | 199 |
| 536 | C.O. Mustang Alpha | Vulcan | D | Quantum Drive | 0.6 | 0.006076 | 98.7 | 197 |
| 537 | C.O. Mustang Delta | Vulcan | D | Quantum Drive | 0.6 | 0.006076 | 98.7 | 197 |
| 538 | C.O. Mustang Gamma | Vulcan | D | Quantum Drive | 0.6 | 0.006076 | 98.7 | 197 |
| 539 | Crusader Intrepid | Voyage | B | Quantum Drive | 0.9 | 0.009114 | 98.7 | 208 |
| 540 | Crusader Intrepid | Eos | C | Quantum Drive | 0.9 | 0.009114 | 98.7 | 199 |
| 541 | Drake Vulture | Voyage | B | Quantum Drive | 0.9 | 0.009114 | 98.7 | 208 |
| 542 | Drake Vulture | Eos | C | Quantum Drive | 0.9 | 0.009114 | 98.7 | 199 |
| 543 | Esperia Blade | Vulcan | D | Quantum Drive | 0.6 | 0.006076 | 98.7 | 197 |
| 544 | Esperia Talon | Vulcan | D | Quantum Drive | 0.6 | 0.006076 | 98.7 | 197 |
| 545 | Esperia Talon Shrike | Vulcan | D | Quantum Drive | 0.6 | 0.006076 | 98.7 | 197 |
| 546 | Gatac Syulen | Voyage | B | Quantum Drive | 0.9 | 0.009114 | 98.7 | 208 |
| 547 | Gatac Syulen | Eos | C | Quantum Drive | 0.9 | 0.009114 | 98.7 | 199 |
| 548 | Grey's Basher | Vulcan | D | Quantum Drive | 0.6 | 0.006076 | 98.7 | 197 |
| 549 | Kruger L-21 Wolf | Vulcan | D | Quantum Drive | 0.6 | 0.006076 | 98.7 | 197 |
| 550 | Kruger L-22 Alpha Wolf | Vulcan | D | Quantum Drive | 0.6 | 0.006076 | 98.7 | 197 |
| 551 | Mirai Razor | Vulcan | D | Quantum Drive | 0.6 | 0.006076 | 98.7 | 197 |
| 552 | Mirai Razor EX | Vulcan | D | Quantum Drive | 0.6 | 0.006076 | 98.7 | 197 |
| 553 | Mirai Razor LX | Vulcan | D | Quantum Drive | 0.6 | 0.006076 | 98.7 | 197 |
| 554 | MISC Fortune | Voyage | B | Quantum Drive | 0.9 | 0.009114 | 98.7 | 208 |
| 555 | MISC Fortune | Eos | C | Quantum Drive | 0.9 | 0.009114 | 98.7 | 199 |
| 556 | MISC Prospector | Voyage | B | Quantum Drive | 0.9 | 0.009114 | 98.7 | 208 |
| 557 | MISC Prospector | Eos | C | Quantum Drive | 0.9 | 0.009114 | 98.7 | 199 |
| 558 | Origin 100i | Voyage | B | Quantum Drive | 0.9 | 0.009114 | 98.7 | 208 |
| 559 | Origin 100i | Eos | C | Quantum Drive | 0.9 | 0.009114 | 98.7 | 199 |
| 560 | Origin 125a | Voyage | B | Quantum Drive | 0.9 | 0.009114 | 98.7 | 208 |
| 561 | Origin 125a | Eos | C | Quantum Drive | 0.9 | 0.009114 | 98.7 | 199 |
| 562 | Origin 135c | Voyage | B | Quantum Drive | 0.9 | 0.009114 | 98.7 | 208 |
| 563 | Origin 135c | Eos | C | Quantum Drive | 0.9 | 0.009114 | 98.7 | 199 |
| 564 | Origin 315p | Voyage | B | Quantum Drive | 0.9 | 0.009114 | 98.7 | 208 |
| 565 | Origin 315p | Eos | C | Quantum Drive | 0.9 | 0.009114 | 98.7 | 199 |
| 566 | Origin 350r | Vulcan | D | Quantum Drive | 0.6 | 0.006076 | 98.7 | 197 |
| 567 | Origin 85X Limited | Vulcan | D | Quantum Drive | 0.6 | 0.006076 | 98.7 | 197 |
| 568 | Origin M50 Interceptor | Vulcan | D | Quantum Drive | 0.6 | 0.006076 | 98.7 | 197 |
| 569 | RSI Aurora Mk II | Voyage | B | Quantum Drive | 0.9 | 0.009114 | 98.7 | 208 |
| 570 | RSI Aurora Mk II | Eos ★ | C | Quantum Drive | 0.9 | 0.009114 | 98.7 | 199 |
| 571 | RSI Mantis | Voyage | B | Quantum Drive | 0.9 | 0.009114 | 98.7 | 208 |
| 572 | RSI Mantis | Eos | C | Quantum Drive | 0.9 | 0.009114 | 98.7 | 199 |
| 573 | RSI Meteor | Voyage | B | Quantum Drive | 0.9 | 0.009114 | 98.7 | 208 |
| 574 | RSI Meteor | Eos | C | Quantum Drive | 0.9 | 0.009114 | 98.7 | 199 |
| 575 | RSI Scorpius | Voyage | B | Quantum Drive | 0.9 | 0.009114 | 98.7 | 208 |
| 576 | RSI Scorpius | Eos ★ | C | Quantum Drive | 0.9 | 0.009114 | 98.7 | 199 |
| 577 | RSI Scorpius Antares | Voyage | B | Quantum Drive | 0.9 | 0.009114 | 98.7 | 208 |
| 578 | RSI Scorpius Antares | Eos ★ | C | Quantum Drive | 0.9 | 0.009114 | 98.7 | 199 |
| 579 | Drake Cutter | Hyperion | B | Quantum Drive | 0.8 | 0.008232 | 97.2 | 219 |
| 580 | Drake Cutter Scout | Hyperion | B | Quantum Drive | 0.8 | 0.008232 | 97.2 | 219 |
| 581 | MISC Reliant Sen | Hyperion | B | Quantum Drive | 0.8 | 0.008232 | 97.2 | 219 |
| 582 | RSI Salvation | Hyperion | B | Quantum Drive | 0.8 | 0.008232 | 97.2 | 219 |
| 583 | Anvil Gladiator | Burst | B | Quantum Drive | 1.1 | 0.011368 | 96.8 | 230 |
| 584 | Banu Defender | Burst | B | Quantum Drive | 1.1 | 0.011368 | 96.8 | 230 |
| 585 | Drake Golem OX | Burst | B | Quantum Drive | 1.1 | 0.011368 | 96.8 | 230 |
| 586 | Drake Cutter Rambler | Zephyr | B | Quantum Drive | 1.7 | 0.01764 | 96.4 | 184 |
| 587 | Anvil Terrapin | Drift | C | Quantum Drive | 1.6 | 0.01666 | 96.0 | 167 |
| 588 | C.O. Nomad | Rush | C | Quantum Drive | 1 | 0.010682 | 93.6 | 209 |
| 589 | Drake Clipper | Rush | C | Quantum Drive | 1 | 0.010682 | 93.6 | 209 |
| 590 | Drake Golem | Rush | C | Quantum Drive | 1 | 0.010682 | 93.6 | 209 |
| 591 | Drake Herald | Rush | C | Quantum Drive | 1 | 0.010682 | 93.6 | 209 |
| 592 | MISC Starlite | Rush | C | Quantum Drive | 1 | 0.010682 | 93.6 | 209 |
| 593 | C.O. Mustang Beta | Atlas | A | Quantum Drive | 0.7 | 0.007546 | 92.8 | 259 |
| 594 | Drake Buccaneer | Atlas | A | Quantum Drive | 0.7 | 0.007546 | 92.8 | 259 |
| 595 | MISC Reliant Kore | Atlas | A | Quantum Drive | 0.7 | 0.007546 | 92.8 | 259 |
| 596 | MISC Reliant Mako | Atlas | A | Quantum Drive | 0.7 | 0.007546 | 92.8 | 259 |
| 597 | MISC Reliant Tana | Atlas | A | Quantum Drive | 0.7 | 0.007546 | 92.8 | 259 |
| 598 | Origin 300i | Atlas | A | Quantum Drive | 0.7 | 0.007546 | 92.8 | 259 |
| 599 | Origin 325a | Atlas | A | Quantum Drive | 0.7 | 0.007546 | 92.8 | 259 |
| 600 | Aegis Eclipse | Expedition | C | Quantum Drive | 0.9 | 0.0098 | 91.8 | 189 |
| 601 | Aegis Sabre | Expedition | C | Quantum Drive | 0.9 | 0.0098 | 91.8 | 189 |
| 602 | Aegis Sabre Comet | Expedition | C | Quantum Drive | 0.9 | 0.0098 | 91.8 | 189 |
| 603 | Aegis Sabre Firebird | Expedition | C | Quantum Drive | 0.9 | 0.0098 | 91.8 | 189 |
| 604 | Aegis Sabre Peregrine | Expedition | C | Quantum Drive | 0.9 | 0.0098 | 91.8 | 189 |
| 605 | Anvil C8 Pisces | Expedition ★ | C | Quantum Drive | 0.9 | 0.0098 | 91.8 | 189 |
| 606 | Anvil C8R Pisces Rescue | Expedition ★ | C | Quantum Drive | 0.9 | 0.0098 | 91.8 | 189 |
| 607 | Anvil C8X Pisces Expedition | Expedition ★ | C | Quantum Drive | 0.9 | 0.0098 | 91.8 | 189 |
| 608 | Anvil F7C Hornet Mk II | Expedition | C | Quantum Drive | 0.9 | 0.0098 | 91.8 | 189 |
| 609 | Anvil F7C-R Hornet Tracker Mk II | Expedition | C | Quantum Drive | 0.9 | 0.0098 | 91.8 | 189 |
| 610 | Anvil F7C-S Hornet Ghost Mk II | Expedition | C | Quantum Drive | 0.9 | 0.0098 | 91.8 | 189 |
| 611 | Anvil Hurricane | Expedition ★ | C | Quantum Drive | 0.9 | 0.0098 | 91.8 | 189 |
| 612 | Aopoa San'tok.yāi | Expedition | C | Quantum Drive | 0.9 | 0.0098 | 91.8 | 189 |
| 613 | Crusader Intrepid | Expedition | C | Quantum Drive | 0.9 | 0.0098 | 91.8 | 189 |
| 614 | Drake Vulture | Expedition | C | Quantum Drive | 0.9 | 0.0098 | 91.8 | 189 |
| 615 | Gatac Syulen | Expedition | C | Quantum Drive | 0.9 | 0.0098 | 91.8 | 189 |
| 616 | MISC Fortune | Expedition | C | Quantum Drive | 0.9 | 0.0098 | 91.8 | 189 |
| 617 | MISC Prospector | Expedition | C | Quantum Drive | 0.9 | 0.0098 | 91.8 | 189 |
| 618 | Origin 100i | Expedition ★ | C | Quantum Drive | 0.9 | 0.0098 | 91.8 | 189 |
| 619 | Origin 125a | Expedition ★ | C | Quantum Drive | 0.9 | 0.0098 | 91.8 | 189 |
| 620 | Origin 135c | Expedition ★ | C | Quantum Drive | 0.9 | 0.0098 | 91.8 | 189 |
| 621 | Origin 315p | Expedition | C | Quantum Drive | 0.9 | 0.0098 | 91.8 | 189 |
| 622 | RSI Aurora Mk II | Expedition | C | Quantum Drive | 0.9 | 0.0098 | 91.8 | 189 |
| 623 | RSI Mantis | Expedition | C | Quantum Drive | 0.9 | 0.0098 | 91.8 | 189 |
| 624 | RSI Meteor | Expedition | C | Quantum Drive | 0.9 | 0.0098 | 91.8 | 189 |
| 625 | RSI Scorpius | Expedition | C | Quantum Drive | 0.9 | 0.0098 | 91.8 | 189 |
| 626 | RSI Scorpius Antares | Expedition | C | Quantum Drive | 0.9 | 0.0098 | 91.8 | 189 |
| 627 | Drake Cutter Rambler | Spectre | A | Quantum Drive | 1.7 | 0.01862 | 91.3 | 218 |
| 628 | Drake Cutter Rambler | Beacon | C | Quantum Drive | 1.7 | 0.01862 | 91.3 | 161 |
| 629 | Anvil Terrapin | Zephyr | B | Quantum Drive | 1.6 | 0.01764 | 90.7 | 184 |
| 630 | Aegis Eclipse | Flood | D | Quantum Drive | 0.9 | 0.010094 | 89.2 | 188 |
| 631 | Aegis Eclipse | Wayfare | D | Quantum Drive | 0.9 | 0.010094 | 89.2 | 170 |
| 632 | Aegis Sabre | Flood | D | Quantum Drive | 0.9 | 0.010094 | 89.2 | 188 |
| 633 | Aegis Sabre | Wayfare | D | Quantum Drive | 0.9 | 0.010094 | 89.2 | 170 |
| 634 | Aegis Sabre Comet | Flood | D | Quantum Drive | 0.9 | 0.010094 | 89.2 | 188 |
| 635 | Aegis Sabre Comet | Wayfare | D | Quantum Drive | 0.9 | 0.010094 | 89.2 | 170 |
| 636 | Aegis Sabre Firebird | Flood | D | Quantum Drive | 0.9 | 0.010094 | 89.2 | 188 |
| 637 | Aegis Sabre Firebird | Wayfare | D | Quantum Drive | 0.9 | 0.010094 | 89.2 | 170 |
| 638 | Aegis Sabre Peregrine | Flood | D | Quantum Drive | 0.9 | 0.010094 | 89.2 | 188 |
| 639 | Aegis Sabre Peregrine | Wayfare | D | Quantum Drive | 0.9 | 0.010094 | 89.2 | 170 |
| 640 | Anvil C8 Pisces | Flood | D | Quantum Drive | 0.9 | 0.010094 | 89.2 | 188 |
| 641 | Anvil C8 Pisces | Wayfare | D | Quantum Drive | 0.9 | 0.010094 | 89.2 | 170 |
| 642 | Anvil C8R Pisces Rescue | Flood | D | Quantum Drive | 0.9 | 0.010094 | 89.2 | 188 |
| 643 | Anvil C8R Pisces Rescue | Wayfare | D | Quantum Drive | 0.9 | 0.010094 | 89.2 | 170 |
| 644 | Anvil C8X Pisces Expedition | Flood | D | Quantum Drive | 0.9 | 0.010094 | 89.2 | 188 |
| 645 | Anvil C8X Pisces Expedition | Wayfare | D | Quantum Drive | 0.9 | 0.010094 | 89.2 | 170 |
| 646 | Anvil F7C Hornet Mk II | Flood | D | Quantum Drive | 0.9 | 0.010094 | 89.2 | 188 |
| 647 | Anvil F7C Hornet Mk II | Wayfare | D | Quantum Drive | 0.9 | 0.010094 | 89.2 | 170 |
| 648 | Anvil F7C-R Hornet Tracker Mk II | Flood | D | Quantum Drive | 0.9 | 0.010094 | 89.2 | 188 |
| 649 | Anvil F7C-R Hornet Tracker Mk II | Wayfare | D | Quantum Drive | 0.9 | 0.010094 | 89.2 | 170 |
| 650 | Anvil F7C-S Hornet Ghost Mk II | Flood | D | Quantum Drive | 0.9 | 0.010094 | 89.2 | 188 |
| 651 | Anvil F7C-S Hornet Ghost Mk II | Wayfare | D | Quantum Drive | 0.9 | 0.010094 | 89.2 | 170 |
| 652 | Anvil Hurricane | Flood | D | Quantum Drive | 0.9 | 0.010094 | 89.2 | 188 |
| 653 | Anvil Hurricane | Wayfare | D | Quantum Drive | 0.9 | 0.010094 | 89.2 | 170 |
| 654 | Aopoa San'tok.yāi | Flood | D | Quantum Drive | 0.9 | 0.010094 | 89.2 | 188 |
| 655 | Aopoa San'tok.yāi | Wayfare | D | Quantum Drive | 0.9 | 0.010094 | 89.2 | 170 |
| 656 | Crusader Intrepid | Flood | D | Quantum Drive | 0.9 | 0.010094 | 89.2 | 188 |
| 657 | Crusader Intrepid | Wayfare | D | Quantum Drive | 0.9 | 0.010094 | 89.2 | 170 |
| 658 | Drake Vulture | Flood | D | Quantum Drive | 0.9 | 0.010094 | 89.2 | 188 |
| 659 | Drake Vulture | Wayfare | D | Quantum Drive | 0.9 | 0.010094 | 89.2 | 170 |
| 660 | Gatac Syulen | Flood | D | Quantum Drive | 0.9 | 0.010094 | 89.2 | 188 |
| 661 | Gatac Syulen | Wayfare | D | Quantum Drive | 0.9 | 0.010094 | 89.2 | 170 |
| 662 | MISC Fortune | Flood | D | Quantum Drive | 0.9 | 0.010094 | 89.2 | 188 |
| 663 | MISC Fortune | Wayfare | D | Quantum Drive | 0.9 | 0.010094 | 89.2 | 170 |
| 664 | MISC Prospector | Flood | D | Quantum Drive | 0.9 | 0.010094 | 89.2 | 188 |
| 665 | MISC Prospector | Wayfare | D | Quantum Drive | 0.9 | 0.010094 | 89.2 | 170 |
| 666 | Origin 100i | Flood | D | Quantum Drive | 0.9 | 0.010094 | 89.2 | 188 |
| 667 | Origin 100i | Wayfare | D | Quantum Drive | 0.9 | 0.010094 | 89.2 | 170 |
| 668 | Origin 125a | Flood | D | Quantum Drive | 0.9 | 0.010094 | 89.2 | 188 |
| 669 | Origin 125a | Wayfare | D | Quantum Drive | 0.9 | 0.010094 | 89.2 | 170 |
| 670 | Origin 135c | Flood | D | Quantum Drive | 0.9 | 0.010094 | 89.2 | 188 |
| 671 | Origin 135c | Wayfare | D | Quantum Drive | 0.9 | 0.010094 | 89.2 | 170 |
| 672 | Origin 315p | Flood | D | Quantum Drive | 0.9 | 0.010094 | 89.2 | 188 |
| 673 | Origin 315p | Wayfare | D | Quantum Drive | 0.9 | 0.010094 | 89.2 | 170 |
| 674 | RSI Aurora Mk II | Flood | D | Quantum Drive | 0.9 | 0.010094 | 89.2 | 188 |
| 675 | RSI Aurora Mk II | Wayfare | D | Quantum Drive | 0.9 | 0.010094 | 89.2 | 170 |
| 676 | RSI Mantis | Flood | D | Quantum Drive | 0.9 | 0.010094 | 89.2 | 188 |
| 677 | RSI Mantis | Wayfare | D | Quantum Drive | 0.9 | 0.010094 | 89.2 | 170 |
| 678 | RSI Meteor | Flood | D | Quantum Drive | 0.9 | 0.010094 | 89.2 | 188 |
| 679 | RSI Meteor | Wayfare | D | Quantum Drive | 0.9 | 0.010094 | 89.2 | 170 |
| 680 | RSI Scorpius | Flood | D | Quantum Drive | 0.9 | 0.010094 | 89.2 | 188 |
| 681 | RSI Scorpius | Wayfare | D | Quantum Drive | 0.9 | 0.010094 | 89.2 | 170 |
| 682 | RSI Scorpius Antares | Flood | D | Quantum Drive | 0.9 | 0.010094 | 89.2 | 188 |
| 683 | RSI Scorpius Antares | Wayfare | D | Quantum Drive | 0.9 | 0.010094 | 89.2 | 170 |
| 684 | C.O. Nomad | Burst | B | Quantum Drive | 1 | 0.011368 | 88.0 | 230 |
| 685 | Drake Clipper | Burst | B | Quantum Drive | 1 | 0.011368 | 88.0 | 230 |
| 686 | Drake Golem | Burst | B | Quantum Drive | 1 | 0.011368 | 88.0 | 230 |
| 687 | Drake Herald | Burst | B | Quantum Drive | 1 | 0.011368 | 88.0 | 230 |
| 688 | MISC Starlite | Burst | B | Quantum Drive | 1 | 0.011368 | 88.0 | 230 |
| 689 | Drake Cutter | Voyage | B | Quantum Drive | 0.8 | 0.009114 | 87.8 | 208 |
| 690 | Drake Cutter | Eos | C | Quantum Drive | 0.8 | 0.009114 | 87.8 | 199 |
| 691 | Drake Cutter Scout | Voyage | B | Quantum Drive | 0.8 | 0.009114 | 87.8 | 208 |
| 692 | Drake Cutter Scout | Eos | C | Quantum Drive | 0.8 | 0.009114 | 87.8 | 199 |
| 693 | MISC Reliant Sen | Voyage | B | Quantum Drive | 0.8 | 0.009114 | 87.8 | 208 |
| 694 | MISC Reliant Sen | Eos | C | Quantum Drive | 0.8 | 0.009114 | 87.8 | 199 |
| 695 | RSI Salvation | Voyage | B | Quantum Drive | 0.8 | 0.009114 | 87.8 | 208 |
| 696 | RSI Salvation | Eos | C | Quantum Drive | 0.8 | 0.009114 | 87.8 | 199 |
| 697 | Anvil Terrapin | Spectre | A | Quantum Drive | 1.6 | 0.01862 | 85.9 | 218 |
| 698 | Anvil Terrapin | Beacon | C | Quantum Drive | 1.6 | 0.01862 | 85.9 | 161 |
| 699 | C.O. Mustang Beta | Hyperion | B | Quantum Drive | 0.7 | 0.008232 | 85.0 | 219 |
| 700 | Drake Buccaneer | Hyperion | B | Quantum Drive | 0.7 | 0.008232 | 85.0 | 219 |
| 701 | MISC Reliant Kore | Hyperion | B | Quantum Drive | 0.7 | 0.008232 | 85.0 | 219 |
| 702 | MISC Reliant Mako | Hyperion | B | Quantum Drive | 0.7 | 0.008232 | 85.0 | 219 |
| 703 | MISC Reliant Tana | Hyperion | B | Quantum Drive | 0.7 | 0.008232 | 85.0 | 219 |
| 704 | Origin 300i | Hyperion | B | Quantum Drive | 0.7 | 0.008232 | 85.0 | 219 |
| 705 | Origin 325a | Hyperion | B | Quantum Drive | 0.7 | 0.008232 | 85.0 | 219 |
| 706 | Aegis Eclipse | Rush | C | Quantum Drive | 0.9 | 0.010682 | 84.3 | 209 |
| 707 | Aegis Sabre | Rush | C | Quantum Drive | 0.9 | 0.010682 | 84.3 | 209 |
| 708 | Aegis Sabre Comet | Rush | C | Quantum Drive | 0.9 | 0.010682 | 84.3 | 209 |
| 709 | Aegis Sabre Firebird | Rush | C | Quantum Drive | 0.9 | 0.010682 | 84.3 | 209 |
| 710 | Aegis Sabre Peregrine | Rush | C | Quantum Drive | 0.9 | 0.010682 | 84.3 | 209 |
| 711 | Anvil C8 Pisces | Rush | C | Quantum Drive | 0.9 | 0.010682 | 84.3 | 209 |
| 712 | Anvil C8R Pisces Rescue | Rush | C | Quantum Drive | 0.9 | 0.010682 | 84.3 | 209 |
| 713 | Anvil C8X Pisces Expedition | Rush | C | Quantum Drive | 0.9 | 0.010682 | 84.3 | 209 |
| 714 | Anvil F7C Hornet Mk II | Rush | C | Quantum Drive | 0.9 | 0.010682 | 84.3 | 209 |
| 715 | Anvil F7C-R Hornet Tracker Mk II | Rush | C | Quantum Drive | 0.9 | 0.010682 | 84.3 | 209 |
| 716 | Anvil F7C-S Hornet Ghost Mk II | Rush | C | Quantum Drive | 0.9 | 0.010682 | 84.3 | 209 |
| 717 | Anvil Hurricane | Rush | C | Quantum Drive | 0.9 | 0.010682 | 84.3 | 209 |
| 718 | Aopoa San'tok.yāi | Rush | C | Quantum Drive | 0.9 | 0.010682 | 84.3 | 209 |
| 719 | Crusader Intrepid | Rush | C | Quantum Drive | 0.9 | 0.010682 | 84.3 | 209 |
| 720 | Drake Vulture | Rush | C | Quantum Drive | 0.9 | 0.010682 | 84.3 | 209 |
| 721 | Gatac Syulen | Rush | C | Quantum Drive | 0.9 | 0.010682 | 84.3 | 209 |
| 722 | MISC Fortune | Rush | C | Quantum Drive | 0.9 | 0.010682 | 84.3 | 209 |
| 723 | MISC Prospector | Rush | C | Quantum Drive | 0.9 | 0.010682 | 84.3 | 209 |
| 724 | Origin 100i | Rush | C | Quantum Drive | 0.9 | 0.010682 | 84.3 | 209 |
| 725 | Origin 125a | Rush | C | Quantum Drive | 0.9 | 0.010682 | 84.3 | 209 |
| 726 | Origin 135c | Rush | C | Quantum Drive | 0.9 | 0.010682 | 84.3 | 209 |
| 727 | Origin 315p | Rush | C | Quantum Drive | 0.9 | 0.010682 | 84.3 | 209 |
| 728 | RSI Aurora Mk II | Rush | C | Quantum Drive | 0.9 | 0.010682 | 84.3 | 209 |
| 729 | RSI Mantis | Rush | C | Quantum Drive | 0.9 | 0.010682 | 84.3 | 209 |
| 730 | RSI Meteor | Rush | C | Quantum Drive | 0.9 | 0.010682 | 84.3 | 209 |
| 731 | RSI Scorpius | Rush | C | Quantum Drive | 0.9 | 0.010682 | 84.3 | 209 |
| 732 | RSI Scorpius Antares | Rush | C | Quantum Drive | 0.9 | 0.010682 | 84.3 | 209 |
| 733 | Anvil Terrapin Medic | Drift | C | Quantum Drive | 1.4 | 0.01666 | 84.0 | 167 |
| 734 | Drake Cutter Rambler | Siren | B | Quantum Drive | 1.7 | 0.02058 | 82.6 | 178 |
| 735 | Drake Cutter | Expedition | C | Quantum Drive | 0.8 | 0.0098 | 81.6 | 189 |
| 736 | Drake Cutter Scout | Expedition | C | Quantum Drive | 0.8 | 0.0098 | 81.6 | 189 |
| 737 | MISC Reliant Sen | Expedition | C | Quantum Drive | 0.8 | 0.0098 | 81.6 | 189 |
| 738 | RSI Salvation | Expedition | C | Quantum Drive | 0.8 | 0.0098 | 81.6 | 189 |
| 739 | Aegis Avenger Stalker | Atlas | A | Quantum Drive | 0.6 | 0.007546 | 79.5 | 259 |
| 740 | Aegis Avenger Titan | Atlas | A | Quantum Drive | 0.6 | 0.007546 | 79.5 | 259 |
| 741 | Aegis Avenger Titan Renegade | Atlas | A | Quantum Drive | 0.6 | 0.007546 | 79.5 | 259 |
| 742 | Aegis Avenger Warlock | Atlas | A | Quantum Drive | 0.6 | 0.007546 | 79.5 | 259 |
| 743 | Aegis Gladius | Atlas | A | Quantum Drive | 0.6 | 0.007546 | 79.5 | 259 |
| 744 | Aegis Gladius Valiant | Atlas | A | Quantum Drive | 0.6 | 0.007546 | 79.5 | 259 |
| 745 | Anvil Arrow | Atlas | A | Quantum Drive | 0.6 | 0.007546 | 79.5 | 259 |
| 746 | Anvil Hawk | Atlas | A | Quantum Drive | 0.6 | 0.007546 | 79.5 | 259 |
| 747 | Aopoa Khartu-al | Atlas | A | Quantum Drive | 0.6 | 0.007546 | 79.5 | 259 |
| 748 | C.O. Mustang Alpha | Atlas | A | Quantum Drive | 0.6 | 0.007546 | 79.5 | 259 |
| 749 | C.O. Mustang Delta | Atlas | A | Quantum Drive | 0.6 | 0.007546 | 79.5 | 259 |
| 750 | C.O. Mustang Gamma | Atlas | A | Quantum Drive | 0.6 | 0.007546 | 79.5 | 259 |
| 751 | Esperia Blade | Atlas | A | Quantum Drive | 0.6 | 0.007546 | 79.5 | 259 |
| 752 | Esperia Talon | Atlas | A | Quantum Drive | 0.6 | 0.007546 | 79.5 | 259 |
| 753 | Esperia Talon Shrike | Atlas | A | Quantum Drive | 0.6 | 0.007546 | 79.5 | 259 |
| 754 | Grey's Basher | Atlas | A | Quantum Drive | 0.6 | 0.007546 | 79.5 | 259 |
| 755 | Kruger L-21 Wolf | Atlas | A | Quantum Drive | 0.6 | 0.007546 | 79.5 | 259 |
| 756 | Kruger L-22 Alpha Wolf | Atlas | A | Quantum Drive | 0.6 | 0.007546 | 79.5 | 259 |
| 757 | Mirai Razor | Atlas | A | Quantum Drive | 0.6 | 0.007546 | 79.5 | 259 |
| 758 | Mirai Razor EX | Atlas | A | Quantum Drive | 0.6 | 0.007546 | 79.5 | 259 |
| 759 | Mirai Razor LX | Atlas | A | Quantum Drive | 0.6 | 0.007546 | 79.5 | 259 |
| 760 | Origin 350r | Atlas | A | Quantum Drive | 0.6 | 0.007546 | 79.5 | 259 |
| 761 | Origin 85X Limited | Atlas | A | Quantum Drive | 0.6 | 0.007546 | 79.5 | 259 |
| 762 | Origin M50 Interceptor | Atlas | A | Quantum Drive | 0.6 | 0.007546 | 79.5 | 259 |
| 763 | Anvil Terrapin Medic | Zephyr | B | Quantum Drive | 1.4 | 0.01764 | 79.4 | 184 |
| 764 | Drake Cutter | Flood | D | Quantum Drive | 0.8 | 0.010094 | 79.3 | 188 |
| 765 | Drake Cutter | Wayfare | D | Quantum Drive | 0.8 | 0.010094 | 79.3 | 170 |
| 766 | Drake Cutter Scout | Flood | D | Quantum Drive | 0.8 | 0.010094 | 79.3 | 188 |
| 767 | Drake Cutter Scout | Wayfare | D | Quantum Drive | 0.8 | 0.010094 | 79.3 | 170 |
| 768 | MISC Reliant Sen | Flood | D | Quantum Drive | 0.8 | 0.010094 | 79.3 | 188 |
| 769 | MISC Reliant Sen | Wayfare | D | Quantum Drive | 0.8 | 0.010094 | 79.3 | 170 |
| 770 | RSI Salvation | Flood | D | Quantum Drive | 0.8 | 0.010094 | 79.3 | 188 |
| 771 | RSI Salvation | Wayfare | D | Quantum Drive | 0.8 | 0.010094 | 79.3 | 170 |
| 772 | Aegis Eclipse | Burst | B | Quantum Drive | 0.9 | 0.011368 | 79.2 | 230 |
| 773 | Aegis Sabre | Burst | B | Quantum Drive | 0.9 | 0.011368 | 79.2 | 230 |
| 774 | Aegis Sabre Comet | Burst | B | Quantum Drive | 0.9 | 0.011368 | 79.2 | 230 |
| 775 | Aegis Sabre Firebird | Burst | B | Quantum Drive | 0.9 | 0.011368 | 79.2 | 230 |
| 776 | Aegis Sabre Peregrine | Burst | B | Quantum Drive | 0.9 | 0.011368 | 79.2 | 230 |
| 777 | Anvil C8 Pisces | Burst | B | Quantum Drive | 0.9 | 0.011368 | 79.2 | 230 |
| 778 | Anvil C8R Pisces Rescue | Burst | B | Quantum Drive | 0.9 | 0.011368 | 79.2 | 230 |
| 779 | Anvil C8X Pisces Expedition | Burst | B | Quantum Drive | 0.9 | 0.011368 | 79.2 | 230 |
| 780 | Anvil F7C Hornet Mk II | Burst | B | Quantum Drive | 0.9 | 0.011368 | 79.2 | 230 |
| 781 | Anvil F7C-R Hornet Tracker Mk II | Burst | B | Quantum Drive | 0.9 | 0.011368 | 79.2 | 230 |
| 782 | Anvil F7C-S Hornet Ghost Mk II | Burst | B | Quantum Drive | 0.9 | 0.011368 | 79.2 | 230 |
| 783 | Anvil Hurricane | Burst | B | Quantum Drive | 0.9 | 0.011368 | 79.2 | 230 |
| 784 | Aopoa San'tok.yāi | Burst | B | Quantum Drive | 0.9 | 0.011368 | 79.2 | 230 |
| 785 | Crusader Intrepid | Burst | B | Quantum Drive | 0.9 | 0.011368 | 79.2 | 230 |
| 786 | Drake Vulture | Burst | B | Quantum Drive | 0.9 | 0.011368 | 79.2 | 230 |
| 787 | Gatac Syulen | Burst | B | Quantum Drive | 0.9 | 0.011368 | 79.2 | 230 |
| 788 | MISC Fortune | Burst | B | Quantum Drive | 0.9 | 0.011368 | 79.2 | 230 |
| 789 | MISC Prospector | Burst | B | Quantum Drive | 0.9 | 0.011368 | 79.2 | 230 |
| 790 | Origin 100i | Burst | B | Quantum Drive | 0.9 | 0.011368 | 79.2 | 230 |
| 791 | Origin 125a | Burst | B | Quantum Drive | 0.9 | 0.011368 | 79.2 | 230 |
| 792 | Origin 135c | Burst | B | Quantum Drive | 0.9 | 0.011368 | 79.2 | 230 |
| 793 | Origin 315p | Burst | B | Quantum Drive | 0.9 | 0.011368 | 79.2 | 230 |
| 794 | RSI Aurora Mk II | Burst | B | Quantum Drive | 0.9 | 0.011368 | 79.2 | 230 |
| 795 | RSI Mantis | Burst | B | Quantum Drive | 0.9 | 0.011368 | 79.2 | 230 |
| 796 | RSI Meteor | Burst | B | Quantum Drive | 0.9 | 0.011368 | 79.2 | 230 |
| 797 | RSI Scorpius | Burst | B | Quantum Drive | 0.9 | 0.011368 | 79.2 | 230 |
| 798 | RSI Scorpius Antares | Burst | B | Quantum Drive | 0.9 | 0.011368 | 79.2 | 230 |
| 799 | Drake Cutter Rambler | VK-00 | A | Quantum Drive | 1.7 | 0.02156 | 78.8 | 210 |
| 800 | Anvil Terrapin | Siren | B | Quantum Drive | 1.6 | 0.02058 | 77.7 | 178 |
| 801 | C.O. Mustang Beta | Voyage | B | Quantum Drive | 0.7 | 0.009114 | 76.8 | 208 |
| 802 | C.O. Mustang Beta | Eos | C | Quantum Drive | 0.7 | 0.009114 | 76.8 | 199 |
| 803 | Drake Buccaneer | Voyage | B | Quantum Drive | 0.7 | 0.009114 | 76.8 | 208 |
| 804 | Drake Buccaneer | Eos | C | Quantum Drive | 0.7 | 0.009114 | 76.8 | 199 |
| 805 | MISC Reliant Kore | Voyage | B | Quantum Drive | 0.7 | 0.009114 | 76.8 | 208 |
| 806 | MISC Reliant Kore | Eos | C | Quantum Drive | 0.7 | 0.009114 | 76.8 | 199 |
| 807 | MISC Reliant Mako | Voyage | B | Quantum Drive | 0.7 | 0.009114 | 76.8 | 208 |
| 808 | MISC Reliant Mako | Eos | C | Quantum Drive | 0.7 | 0.009114 | 76.8 | 199 |
| 809 | MISC Reliant Tana | Voyage | B | Quantum Drive | 0.7 | 0.009114 | 76.8 | 208 |
| 810 | MISC Reliant Tana | Eos | C | Quantum Drive | 0.7 | 0.009114 | 76.8 | 199 |
| 811 | Origin 300i | Voyage | B | Quantum Drive | 0.7 | 0.009114 | 76.8 | 208 |
| 812 | Origin 300i | Eos | C | Quantum Drive | 0.7 | 0.009114 | 76.8 | 199 |
| 813 | Origin 325a | Voyage | B | Quantum Drive | 0.7 | 0.009114 | 76.8 | 208 |
| 814 | Origin 325a | Eos | C | Quantum Drive | 0.7 | 0.009114 | 76.8 | 199 |
| 815 | Anvil Terrapin Medic | Spectre | A | Quantum Drive | 1.4 | 0.01862 | 75.2 | 218 |
| 816 | Anvil Terrapin Medic | Beacon | C | Quantum Drive | 1.4 | 0.01862 | 75.2 | 161 |
| 817 | Drake Cutter | Rush | C | Quantum Drive | 0.8 | 0.010682 | 74.9 | 209 |
| 818 | Drake Cutter Scout | Rush | C | Quantum Drive | 0.8 | 0.010682 | 74.9 | 209 |
| 819 | MISC Reliant Sen | Rush | C | Quantum Drive | 0.8 | 0.010682 | 74.9 | 209 |
| 820 | RSI Salvation | Rush | C | Quantum Drive | 0.8 | 0.010682 | 74.9 | 209 |
| 821 | Anvil Terrapin | VK-00 | A | Quantum Drive | 1.6 | 0.02156 | 74.2 | 210 |
| 822 | Aegis Avenger Stalker | Hyperion | B | Quantum Drive | 0.6 | 0.008232 | 72.9 | 219 |
| 823 | Aegis Avenger Titan | Hyperion | B | Quantum Drive | 0.6 | 0.008232 | 72.9 | 219 |
| 824 | Aegis Avenger Titan Renegade | Hyperion | B | Quantum Drive | 0.6 | 0.008232 | 72.9 | 219 |
| 825 | Aegis Avenger Warlock | Hyperion | B | Quantum Drive | 0.6 | 0.008232 | 72.9 | 219 |
| 826 | Aegis Gladius | Hyperion | B | Quantum Drive | 0.6 | 0.008232 | 72.9 | 219 |
| 827 | Aegis Gladius Valiant | Hyperion | B | Quantum Drive | 0.6 | 0.008232 | 72.9 | 219 |
| 828 | Anvil Arrow | Hyperion | B | Quantum Drive | 0.6 | 0.008232 | 72.9 | 219 |
| 829 | Anvil Hawk | Hyperion | B | Quantum Drive | 0.6 | 0.008232 | 72.9 | 219 |
| 830 | Aopoa Khartu-al | Hyperion | B | Quantum Drive | 0.6 | 0.008232 | 72.9 | 219 |
| 831 | C.O. Mustang Alpha | Hyperion | B | Quantum Drive | 0.6 | 0.008232 | 72.9 | 219 |
| 832 | C.O. Mustang Delta | Hyperion | B | Quantum Drive | 0.6 | 0.008232 | 72.9 | 219 |
| 833 | C.O. Mustang Gamma | Hyperion | B | Quantum Drive | 0.6 | 0.008232 | 72.9 | 219 |
| 834 | Esperia Blade | Hyperion | B | Quantum Drive | 0.6 | 0.008232 | 72.9 | 219 |
| 835 | Esperia Talon | Hyperion | B | Quantum Drive | 0.6 | 0.008232 | 72.9 | 219 |
| 836 | Esperia Talon Shrike | Hyperion | B | Quantum Drive | 0.6 | 0.008232 | 72.9 | 219 |
| 837 | Grey's Basher | Hyperion | B | Quantum Drive | 0.6 | 0.008232 | 72.9 | 219 |
| 838 | Kruger L-21 Wolf | Hyperion | B | Quantum Drive | 0.6 | 0.008232 | 72.9 | 219 |
| 839 | Kruger L-22 Alpha Wolf | Hyperion | B | Quantum Drive | 0.6 | 0.008232 | 72.9 | 219 |
| 840 | Mirai Razor | Hyperion | B | Quantum Drive | 0.6 | 0.008232 | 72.9 | 219 |
| 841 | Mirai Razor EX | Hyperion | B | Quantum Drive | 0.6 | 0.008232 | 72.9 | 219 |
| 842 | Mirai Razor LX | Hyperion | B | Quantum Drive | 0.6 | 0.008232 | 72.9 | 219 |
| 843 | Origin 350r | Hyperion | B | Quantum Drive | 0.6 | 0.008232 | 72.9 | 219 |
| 844 | Origin 85X Limited | Hyperion | B | Quantum Drive | 0.6 | 0.008232 | 72.9 | 219 |
| 845 | Origin M50 Interceptor | Hyperion | B | Quantum Drive | 0.6 | 0.008232 | 72.9 | 219 |
| 846 | MISC Hull A | Drift | C | Quantum Drive | 1.2 | 0.01666 | 72.0 | 167 |
| 847 | C.O. Mustang Beta | Expedition | C | Quantum Drive | 0.7 | 0.0098 | 71.4 | 189 |
| 848 | Drake Buccaneer | Expedition | C | Quantum Drive | 0.7 | 0.0098 | 71.4 | 189 |
| 849 | MISC Reliant Kore | Expedition | C | Quantum Drive | 0.7 | 0.0098 | 71.4 | 189 |
| 850 | MISC Reliant Mako | Expedition | C | Quantum Drive | 0.7 | 0.0098 | 71.4 | 189 |
| 851 | MISC Reliant Tana | Expedition | C | Quantum Drive | 0.7 | 0.0098 | 71.4 | 189 |
| 852 | Origin 300i | Expedition ★ | C | Quantum Drive | 0.7 | 0.0098 | 71.4 | 189 |
| 853 | Origin 325a | Expedition | C | Quantum Drive | 0.7 | 0.0098 | 71.4 | 189 |
| 854 | Drake Cutter | Burst | B | Quantum Drive | 0.8 | 0.011368 | 70.4 | 230 |
| 855 | Drake Cutter Scout | Burst | B | Quantum Drive | 0.8 | 0.011368 | 70.4 | 230 |
| 856 | MISC Reliant Sen | Burst | B | Quantum Drive | 0.8 | 0.011368 | 70.4 | 230 |
| 857 | RSI Salvation | Burst | B | Quantum Drive | 0.8 | 0.011368 | 70.4 | 230 |
| 858 | C.O. Mustang Beta | Flood | D | Quantum Drive | 0.7 | 0.010094 | 69.3 | 188 |
| 859 | C.O. Mustang Beta | Wayfare | D | Quantum Drive | 0.7 | 0.010094 | 69.3 | 170 |
| 860 | Drake Buccaneer | Flood | D | Quantum Drive | 0.7 | 0.010094 | 69.3 | 188 |
| 861 | Drake Buccaneer | Wayfare | D | Quantum Drive | 0.7 | 0.010094 | 69.3 | 170 |
| 862 | MISC Reliant Kore | Flood | D | Quantum Drive | 0.7 | 0.010094 | 69.3 | 188 |
| 863 | MISC Reliant Kore | Wayfare | D | Quantum Drive | 0.7 | 0.010094 | 69.3 | 170 |
| 864 | MISC Reliant Mako | Flood | D | Quantum Drive | 0.7 | 0.010094 | 69.3 | 188 |
| 865 | MISC Reliant Mako | Wayfare | D | Quantum Drive | 0.7 | 0.010094 | 69.3 | 170 |
| 866 | MISC Reliant Tana | Flood | D | Quantum Drive | 0.7 | 0.010094 | 69.3 | 188 |
| 867 | MISC Reliant Tana | Wayfare | D | Quantum Drive | 0.7 | 0.010094 | 69.3 | 170 |
| 868 | Origin 300i | Flood | D | Quantum Drive | 0.7 | 0.010094 | 69.3 | 188 |
| 869 | Origin 300i | Wayfare | D | Quantum Drive | 0.7 | 0.010094 | 69.3 | 170 |
| 870 | Origin 325a | Flood | D | Quantum Drive | 0.7 | 0.010094 | 69.3 | 188 |
| 871 | Origin 325a | Wayfare | D | Quantum Drive | 0.7 | 0.010094 | 69.3 | 170 |
| 872 | Anvil Terrapin Medic | Siren | B | Quantum Drive | 1.4 | 0.02058 | 68.0 | 178 |
| 873 | MISC Hull A | Zephyr | B | Quantum Drive | 1.2 | 0.01764 | 68.0 | 184 |
| 874 | Anvil Gladiator | Drift | C | Quantum Drive | 1.1 | 0.01666 | 66.0 | 167 |
| 875 | Banu Defender | Drift | C | Quantum Drive | 1.1 | 0.01666 | 66.0 | 167 |
| 876 | Drake Golem OX | Drift | C | Quantum Drive | 1.1 | 0.01666 | 66.0 | 167 |
| 877 | Aegis Avenger Stalker | Voyage | B | Quantum Drive | 0.6 | 0.009114 | 65.8 | 208 |
| 878 | Aegis Avenger Stalker | Eos | C | Quantum Drive | 0.6 | 0.009114 | 65.8 | 199 |
| 879 | Aegis Avenger Titan | Voyage | B | Quantum Drive | 0.6 | 0.009114 | 65.8 | 208 |
| 880 | Aegis Avenger Titan | Eos | C | Quantum Drive | 0.6 | 0.009114 | 65.8 | 199 |
| 881 | Aegis Avenger Titan Renegade | Voyage | B | Quantum Drive | 0.6 | 0.009114 | 65.8 | 208 |
| 882 | Aegis Avenger Titan Renegade | Eos | C | Quantum Drive | 0.6 | 0.009114 | 65.8 | 199 |
| 883 | Aegis Avenger Warlock | Voyage | B | Quantum Drive | 0.6 | 0.009114 | 65.8 | 208 |
| 884 | Aegis Avenger Warlock | Eos | C | Quantum Drive | 0.6 | 0.009114 | 65.8 | 199 |
| 885 | Aegis Gladius | Voyage | B | Quantum Drive | 0.6 | 0.009114 | 65.8 | 208 |
| 886 | Aegis Gladius | Eos | C | Quantum Drive | 0.6 | 0.009114 | 65.8 | 199 |
| 887 | Aegis Gladius Valiant | Voyage | B | Quantum Drive | 0.6 | 0.009114 | 65.8 | 208 |
| 888 | Aegis Gladius Valiant | Eos | C | Quantum Drive | 0.6 | 0.009114 | 65.8 | 199 |
| 889 | Anvil Arrow | Voyage | B | Quantum Drive | 0.6 | 0.009114 | 65.8 | 208 |
| 890 | Anvil Arrow | Eos | C | Quantum Drive | 0.6 | 0.009114 | 65.8 | 199 |
| 891 | Anvil Hawk | Voyage | B | Quantum Drive | 0.6 | 0.009114 | 65.8 | 208 |
| 892 | Anvil Hawk | Eos | C | Quantum Drive | 0.6 | 0.009114 | 65.8 | 199 |
| 893 | Aopoa Khartu-al | Voyage | B | Quantum Drive | 0.6 | 0.009114 | 65.8 | 208 |
| 894 | Aopoa Khartu-al | Eos ★ | C | Quantum Drive | 0.6 | 0.009114 | 65.8 | 199 |
| 895 | C.O. Mustang Alpha | Voyage | B | Quantum Drive | 0.6 | 0.009114 | 65.8 | 208 |
| 896 | C.O. Mustang Alpha | Eos | C | Quantum Drive | 0.6 | 0.009114 | 65.8 | 199 |
| 897 | C.O. Mustang Delta | Voyage | B | Quantum Drive | 0.6 | 0.009114 | 65.8 | 208 |
| 898 | C.O. Mustang Delta | Eos | C | Quantum Drive | 0.6 | 0.009114 | 65.8 | 199 |
| 899 | C.O. Mustang Gamma | Voyage | B | Quantum Drive | 0.6 | 0.009114 | 65.8 | 208 |
| 900 | C.O. Mustang Gamma | Eos | C | Quantum Drive | 0.6 | 0.009114 | 65.8 | 199 |
| 901 | Esperia Blade | Voyage | B | Quantum Drive | 0.6 | 0.009114 | 65.8 | 208 |
| 902 | Esperia Blade | Eos | C | Quantum Drive | 0.6 | 0.009114 | 65.8 | 199 |
| 903 | Esperia Talon | Voyage | B | Quantum Drive | 0.6 | 0.009114 | 65.8 | 208 |
| 904 | Esperia Talon | Eos | C | Quantum Drive | 0.6 | 0.009114 | 65.8 | 199 |
| 905 | Esperia Talon Shrike | Voyage | B | Quantum Drive | 0.6 | 0.009114 | 65.8 | 208 |
| 906 | Esperia Talon Shrike | Eos | C | Quantum Drive | 0.6 | 0.009114 | 65.8 | 199 |
| 907 | Grey's Basher | Voyage | B | Quantum Drive | 0.6 | 0.009114 | 65.8 | 208 |
| 908 | Grey's Basher | Eos ★ | C | Quantum Drive | 0.6 | 0.009114 | 65.8 | 199 |
| 909 | Kruger L-21 Wolf | Voyage | B | Quantum Drive | 0.6 | 0.009114 | 65.8 | 208 |
| 910 | Kruger L-21 Wolf | Eos | C | Quantum Drive | 0.6 | 0.009114 | 65.8 | 199 |
| 911 | Kruger L-22 Alpha Wolf | Voyage | B | Quantum Drive | 0.6 | 0.009114 | 65.8 | 208 |
| 912 | Kruger L-22 Alpha Wolf | Eos | C | Quantum Drive | 0.6 | 0.009114 | 65.8 | 199 |
| 913 | Mirai Razor | Voyage | B | Quantum Drive | 0.6 | 0.009114 | 65.8 | 208 |
| 914 | Mirai Razor | Eos | C | Quantum Drive | 0.6 | 0.009114 | 65.8 | 199 |
| 915 | Mirai Razor EX | Voyage | B | Quantum Drive | 0.6 | 0.009114 | 65.8 | 208 |
| 916 | Mirai Razor EX | Eos | C | Quantum Drive | 0.6 | 0.009114 | 65.8 | 199 |
| 917 | Mirai Razor LX | Voyage | B | Quantum Drive | 0.6 | 0.009114 | 65.8 | 208 |
| 918 | Mirai Razor LX | Eos | C | Quantum Drive | 0.6 | 0.009114 | 65.8 | 199 |
| 919 | Origin 350r | Voyage | B | Quantum Drive | 0.6 | 0.009114 | 65.8 | 208 |
| 920 | Origin 350r | Eos ★ | C | Quantum Drive | 0.6 | 0.009114 | 65.8 | 199 |
| 921 | Origin 85X Limited | Voyage | B | Quantum Drive | 0.6 | 0.009114 | 65.8 | 208 |
| 922 | Origin 85X Limited | Eos | C | Quantum Drive | 0.6 | 0.009114 | 65.8 | 199 |
| 923 | Origin M50 Interceptor | Voyage | B | Quantum Drive | 0.6 | 0.009114 | 65.8 | 208 |
| 924 | Origin M50 Interceptor | Eos | C | Quantum Drive | 0.6 | 0.009114 | 65.8 | 199 |
| 925 | C.O. Mustang Beta | Rush ★ | C | Quantum Drive | 0.7 | 0.010682 | 65.5 | 209 |
| 926 | Drake Buccaneer | Rush ★ | C | Quantum Drive | 0.7 | 0.010682 | 65.5 | 209 |
| 927 | MISC Reliant Kore | Rush ★ | C | Quantum Drive | 0.7 | 0.010682 | 65.5 | 209 |
| 928 | MISC Reliant Mako | Rush | C | Quantum Drive | 0.7 | 0.010682 | 65.5 | 209 |
| 929 | MISC Reliant Tana | Rush | C | Quantum Drive | 0.7 | 0.010682 | 65.5 | 209 |
| 930 | Origin 300i | Rush | C | Quantum Drive | 0.7 | 0.010682 | 65.5 | 209 |
| 931 | Origin 325a | Rush | C | Quantum Drive | 0.7 | 0.010682 | 65.5 | 209 |
| 932 | Anvil Terrapin Medic | VK-00 | A | Quantum Drive | 1.4 | 0.02156 | 64.9 | 210 |
| 933 | MISC Hull A | Spectre | A | Quantum Drive | 1.2 | 0.01862 | 64.4 | 218 |
| 934 | MISC Hull A | Beacon | C | Quantum Drive | 1.2 | 0.01862 | 64.4 | 161 |
| 935 | Anvil Gladiator | Zephyr | B | Quantum Drive | 1.1 | 0.01764 | 62.4 | 184 |
| 936 | Banu Defender | Zephyr | B | Quantum Drive | 1.1 | 0.01764 | 62.4 | 184 |
| 937 | Drake Golem OX | Zephyr | B | Quantum Drive | 1.1 | 0.01764 | 62.4 | 184 |
| 938 | C.O. Mustang Beta | Burst | B | Quantum Drive | 0.7 | 0.011368 | 61.6 | 230 |
| 939 | Drake Buccaneer | Burst | B | Quantum Drive | 0.7 | 0.011368 | 61.6 | 230 |
| 940 | MISC Reliant Kore | Burst | B | Quantum Drive | 0.7 | 0.011368 | 61.6 | 230 |
| 941 | MISC Reliant Mako | Burst | B | Quantum Drive | 0.7 | 0.011368 | 61.6 | 230 |
| 942 | MISC Reliant Tana | Burst | B | Quantum Drive | 0.7 | 0.011368 | 61.6 | 230 |
| 943 | Origin 300i | Burst | B | Quantum Drive | 0.7 | 0.011368 | 61.6 | 230 |
| 944 | Origin 325a | Burst | B | Quantum Drive | 0.7 | 0.011368 | 61.6 | 230 |
| 945 | Aegis Avenger Stalker | Expedition ★ | C | Quantum Drive | 0.6 | 0.0098 | 61.2 | 189 |
| 946 | Aegis Avenger Titan | Expedition ★ | C | Quantum Drive | 0.6 | 0.0098 | 61.2 | 189 |
| 947 | Aegis Avenger Titan Renegade | Expedition ★ | C | Quantum Drive | 0.6 | 0.0098 | 61.2 | 189 |
| 948 | Aegis Avenger Warlock | Expedition ★ | C | Quantum Drive | 0.6 | 0.0098 | 61.2 | 189 |
| 949 | Aegis Gladius | Expedition | C | Quantum Drive | 0.6 | 0.0098 | 61.2 | 189 |
| 950 | Aegis Gladius Valiant | Expedition | C | Quantum Drive | 0.6 | 0.0098 | 61.2 | 189 |
| 951 | Anvil Arrow | Expedition | C | Quantum Drive | 0.6 | 0.0098 | 61.2 | 189 |
| 952 | Anvil Hawk | Expedition | C | Quantum Drive | 0.6 | 0.0098 | 61.2 | 189 |
| 953 | Aopoa Khartu-al | Expedition | C | Quantum Drive | 0.6 | 0.0098 | 61.2 | 189 |
| 954 | C.O. Mustang Alpha | Expedition | C | Quantum Drive | 0.6 | 0.0098 | 61.2 | 189 |
| 955 | C.O. Mustang Delta | Expedition | C | Quantum Drive | 0.6 | 0.0098 | 61.2 | 189 |
| 956 | C.O. Mustang Gamma | Expedition | C | Quantum Drive | 0.6 | 0.0098 | 61.2 | 189 |
| 957 | Esperia Blade | Expedition | C | Quantum Drive | 0.6 | 0.0098 | 61.2 | 189 |
| 958 | Esperia Talon | Expedition | C | Quantum Drive | 0.6 | 0.0098 | 61.2 | 189 |
| 959 | Esperia Talon Shrike | Expedition | C | Quantum Drive | 0.6 | 0.0098 | 61.2 | 189 |
| 960 | Grey's Basher | Expedition | C | Quantum Drive | 0.6 | 0.0098 | 61.2 | 189 |
| 961 | Kruger L-21 Wolf | Expedition | C | Quantum Drive | 0.6 | 0.0098 | 61.2 | 189 |
| 962 | Kruger L-22 Alpha Wolf | Expedition | C | Quantum Drive | 0.6 | 0.0098 | 61.2 | 189 |
| 963 | Mirai Razor | Expedition | C | Quantum Drive | 0.6 | 0.0098 | 61.2 | 189 |
| 964 | Mirai Razor EX | Expedition | C | Quantum Drive | 0.6 | 0.0098 | 61.2 | 189 |
| 965 | Mirai Razor LX | Expedition | C | Quantum Drive | 0.6 | 0.0098 | 61.2 | 189 |
| 966 | Origin 350r | Expedition | C | Quantum Drive | 0.6 | 0.0098 | 61.2 | 189 |
| 967 | Origin 85X Limited | Expedition | C | Quantum Drive | 0.6 | 0.0098 | 61.2 | 189 |
| 968 | Origin M50 Interceptor | Expedition | C | Quantum Drive | 0.6 | 0.0098 | 61.2 | 189 |
| 969 | C.O. Nomad | Drift | C | Quantum Drive | 1 | 0.01666 | 60.0 | 167 |
| 970 | Drake Clipper | Drift | C | Quantum Drive | 1 | 0.01666 | 60.0 | 167 |
| 971 | Drake Golem | Drift | C | Quantum Drive | 1 | 0.01666 | 60.0 | 167 |
| 972 | Drake Herald | Drift | C | Quantum Drive | 1 | 0.01666 | 60.0 | 167 |
| 973 | MISC Starlite | Drift | C | Quantum Drive | 1 | 0.01666 | 60.0 | 167 |
| 974 | Aegis Avenger Stalker | Flood | D | Quantum Drive | 0.6 | 0.010094 | 59.4 | 188 |
| 975 | Aegis Avenger Stalker | Wayfare | D | Quantum Drive | 0.6 | 0.010094 | 59.4 | 170 |
| 976 | Aegis Avenger Titan | Flood | D | Quantum Drive | 0.6 | 0.010094 | 59.4 | 188 |
| 977 | Aegis Avenger Titan | Wayfare | D | Quantum Drive | 0.6 | 0.010094 | 59.4 | 170 |
| 978 | Aegis Avenger Titan Renegade | Flood | D | Quantum Drive | 0.6 | 0.010094 | 59.4 | 188 |
| 979 | Aegis Avenger Titan Renegade | Wayfare | D | Quantum Drive | 0.6 | 0.010094 | 59.4 | 170 |
| 980 | Aegis Avenger Warlock | Flood | D | Quantum Drive | 0.6 | 0.010094 | 59.4 | 188 |
| 981 | Aegis Avenger Warlock | Wayfare | D | Quantum Drive | 0.6 | 0.010094 | 59.4 | 170 |
| 982 | Aegis Gladius | Flood | D | Quantum Drive | 0.6 | 0.010094 | 59.4 | 188 |
| 983 | Aegis Gladius | Wayfare | D | Quantum Drive | 0.6 | 0.010094 | 59.4 | 170 |
| 984 | Aegis Gladius Valiant | Flood | D | Quantum Drive | 0.6 | 0.010094 | 59.4 | 188 |
| 985 | Aegis Gladius Valiant | Wayfare | D | Quantum Drive | 0.6 | 0.010094 | 59.4 | 170 |
| 986 | Anvil Arrow | Flood | D | Quantum Drive | 0.6 | 0.010094 | 59.4 | 188 |
| 987 | Anvil Arrow | Wayfare | D | Quantum Drive | 0.6 | 0.010094 | 59.4 | 170 |
| 988 | Anvil Hawk | Flood | D | Quantum Drive | 0.6 | 0.010094 | 59.4 | 188 |
| 989 | Anvil Hawk | Wayfare | D | Quantum Drive | 0.6 | 0.010094 | 59.4 | 170 |
| 990 | Aopoa Khartu-al | Flood | D | Quantum Drive | 0.6 | 0.010094 | 59.4 | 188 |
| 991 | Aopoa Khartu-al | Wayfare | D | Quantum Drive | 0.6 | 0.010094 | 59.4 | 170 |
| 992 | C.O. Mustang Alpha | Flood | D | Quantum Drive | 0.6 | 0.010094 | 59.4 | 188 |
| 993 | C.O. Mustang Alpha | Wayfare | D | Quantum Drive | 0.6 | 0.010094 | 59.4 | 170 |
| 994 | C.O. Mustang Delta | Flood | D | Quantum Drive | 0.6 | 0.010094 | 59.4 | 188 |
| 995 | C.O. Mustang Delta | Wayfare | D | Quantum Drive | 0.6 | 0.010094 | 59.4 | 170 |
| 996 | C.O. Mustang Gamma | Flood | D | Quantum Drive | 0.6 | 0.010094 | 59.4 | 188 |
| 997 | C.O. Mustang Gamma | Wayfare | D | Quantum Drive | 0.6 | 0.010094 | 59.4 | 170 |
| 998 | Esperia Blade | Flood | D | Quantum Drive | 0.6 | 0.010094 | 59.4 | 188 |
| 999 | Esperia Blade | Wayfare | D | Quantum Drive | 0.6 | 0.010094 | 59.4 | 170 |
| 1000 | Esperia Talon | Flood | D | Quantum Drive | 0.6 | 0.010094 | 59.4 | 188 |
| 1001 | Esperia Talon | Wayfare | D | Quantum Drive | 0.6 | 0.010094 | 59.4 | 170 |
| 1002 | Esperia Talon Shrike | Flood | D | Quantum Drive | 0.6 | 0.010094 | 59.4 | 188 |
| 1003 | Esperia Talon Shrike | Wayfare | D | Quantum Drive | 0.6 | 0.010094 | 59.4 | 170 |
| 1004 | Grey's Basher | Flood | D | Quantum Drive | 0.6 | 0.010094 | 59.4 | 188 |
| 1005 | Grey's Basher | Wayfare | D | Quantum Drive | 0.6 | 0.010094 | 59.4 | 170 |
| 1006 | Kruger L-21 Wolf | Flood | D | Quantum Drive | 0.6 | 0.010094 | 59.4 | 188 |
| 1007 | Kruger L-21 Wolf | Wayfare | D | Quantum Drive | 0.6 | 0.010094 | 59.4 | 170 |
| 1008 | Kruger L-22 Alpha Wolf | Flood | D | Quantum Drive | 0.6 | 0.010094 | 59.4 | 188 |
| 1009 | Kruger L-22 Alpha Wolf | Wayfare | D | Quantum Drive | 0.6 | 0.010094 | 59.4 | 170 |
| 1010 | Mirai Razor | Flood | D | Quantum Drive | 0.6 | 0.010094 | 59.4 | 188 |
| 1011 | Mirai Razor | Wayfare | D | Quantum Drive | 0.6 | 0.010094 | 59.4 | 170 |
| 1012 | Mirai Razor EX | Flood | D | Quantum Drive | 0.6 | 0.010094 | 59.4 | 188 |
| 1013 | Mirai Razor EX | Wayfare | D | Quantum Drive | 0.6 | 0.010094 | 59.4 | 170 |
| 1014 | Mirai Razor LX | Flood | D | Quantum Drive | 0.6 | 0.010094 | 59.4 | 188 |
| 1015 | Mirai Razor LX | Wayfare | D | Quantum Drive | 0.6 | 0.010094 | 59.4 | 170 |
| 1016 | Origin 350r | Flood | D | Quantum Drive | 0.6 | 0.010094 | 59.4 | 188 |
| 1017 | Origin 350r | Wayfare | D | Quantum Drive | 0.6 | 0.010094 | 59.4 | 170 |
| 1018 | Origin 85X Limited | Flood | D | Quantum Drive | 0.6 | 0.010094 | 59.4 | 188 |
| 1019 | Origin 85X Limited | Wayfare | D | Quantum Drive | 0.6 | 0.010094 | 59.4 | 170 |
| 1020 | Origin M50 Interceptor | Flood | D | Quantum Drive | 0.6 | 0.010094 | 59.4 | 188 |
| 1021 | Origin M50 Interceptor | Wayfare | D | Quantum Drive | 0.6 | 0.010094 | 59.4 | 170 |
| 1022 | Anvil Gladiator | Spectre | A | Quantum Drive | 1.1 | 0.01862 | 59.1 | 218 |
| 1023 | Anvil Gladiator | Beacon ★ | C | Quantum Drive | 1.1 | 0.01862 | 59.1 | 161 |
| 1024 | Banu Defender | Spectre | A | Quantum Drive | 1.1 | 0.01862 | 59.1 | 218 |
| 1025 | Banu Defender | Beacon ★ | C | Quantum Drive | 1.1 | 0.01862 | 59.1 | 161 |
| 1026 | Drake Golem OX | Spectre | A | Quantum Drive | 1.1 | 0.01862 | 59.1 | 218 |
| 1027 | Drake Golem OX | Beacon | C | Quantum Drive | 1.1 | 0.01862 | 59.1 | 161 |
| 1028 | MISC Hull A | Siren | B | Quantum Drive | 1.2 | 0.02058 | 58.3 | 178 |
| 1029 | C.O. Nomad | Zephyr | B | Quantum Drive | 1 | 0.01764 | 56.7 | 184 |
| 1030 | Drake Clipper | Zephyr | B | Quantum Drive | 1 | 0.01764 | 56.7 | 184 |
| 1031 | Drake Golem | Zephyr | B | Quantum Drive | 1 | 0.01764 | 56.7 | 184 |
| 1032 | Drake Herald | Zephyr | B | Quantum Drive | 1 | 0.01764 | 56.7 | 184 |
| 1033 | MISC Starlite | Zephyr | B | Quantum Drive | 1 | 0.01764 | 56.7 | 184 |
| 1034 | Aegis Avenger Stalker | Rush | C | Quantum Drive | 0.6 | 0.010682 | 56.2 | 209 |
| 1035 | Aegis Avenger Titan | Rush | C | Quantum Drive | 0.6 | 0.010682 | 56.2 | 209 |
| 1036 | Aegis Avenger Titan Renegade | Rush | C | Quantum Drive | 0.6 | 0.010682 | 56.2 | 209 |
| 1037 | Aegis Avenger Warlock | Rush | C | Quantum Drive | 0.6 | 0.010682 | 56.2 | 209 |
| 1038 | Aegis Gladius | Rush | C | Quantum Drive | 0.6 | 0.010682 | 56.2 | 209 |
| 1039 | Aegis Gladius Valiant | Rush | C | Quantum Drive | 0.6 | 0.010682 | 56.2 | 209 |
| 1040 | Anvil Arrow | Rush | C | Quantum Drive | 0.6 | 0.010682 | 56.2 | 209 |
| 1041 | Anvil Hawk | Rush ★ | C | Quantum Drive | 0.6 | 0.010682 | 56.2 | 209 |
| 1042 | Aopoa Khartu-al | Rush | C | Quantum Drive | 0.6 | 0.010682 | 56.2 | 209 |
| 1043 | C.O. Mustang Alpha | Rush ★ | C | Quantum Drive | 0.6 | 0.010682 | 56.2 | 209 |
| 1044 | C.O. Mustang Delta | Rush ★ | C | Quantum Drive | 0.6 | 0.010682 | 56.2 | 209 |
| 1045 | C.O. Mustang Gamma | Rush ★ | C | Quantum Drive | 0.6 | 0.010682 | 56.2 | 209 |
| 1046 | Esperia Blade | Rush ★ | C | Quantum Drive | 0.6 | 0.010682 | 56.2 | 209 |
| 1047 | Esperia Talon | Rush | C | Quantum Drive | 0.6 | 0.010682 | 56.2 | 209 |
| 1048 | Esperia Talon Shrike | Rush | C | Quantum Drive | 0.6 | 0.010682 | 56.2 | 209 |
| 1049 | Grey's Basher | Rush | C | Quantum Drive | 0.6 | 0.010682 | 56.2 | 209 |
| 1050 | Kruger L-21 Wolf | Rush | C | Quantum Drive | 0.6 | 0.010682 | 56.2 | 209 |
| 1051 | Kruger L-22 Alpha Wolf | Rush | C | Quantum Drive | 0.6 | 0.010682 | 56.2 | 209 |
| 1052 | Mirai Razor | Rush | C | Quantum Drive | 0.6 | 0.010682 | 56.2 | 209 |
| 1053 | Mirai Razor EX | Rush | C | Quantum Drive | 0.6 | 0.010682 | 56.2 | 209 |
| 1054 | Mirai Razor LX | Rush | C | Quantum Drive | 0.6 | 0.010682 | 56.2 | 209 |
| 1055 | Origin 350r | Rush | C | Quantum Drive | 0.6 | 0.010682 | 56.2 | 209 |
| 1056 | Origin 85X Limited | Rush | C | Quantum Drive | 0.6 | 0.010682 | 56.2 | 209 |
| 1057 | Origin M50 Interceptor | Rush | C | Quantum Drive | 0.6 | 0.010682 | 56.2 | 209 |
| 1058 | MISC Hull A | VK-00 | A | Quantum Drive | 1.2 | 0.02156 | 55.7 | 210 |
| 1059 | Aegis Eclipse | Drift ★ | C | Quantum Drive | 0.9 | 0.01666 | 54.0 | 167 |
| 1060 | Aegis Sabre | Drift ★ | C | Quantum Drive | 0.9 | 0.01666 | 54.0 | 167 |
| 1061 | Aegis Sabre Comet | Drift ★ | C | Quantum Drive | 0.9 | 0.01666 | 54.0 | 167 |
| 1062 | Aegis Sabre Firebird | Drift ★ | C | Quantum Drive | 0.9 | 0.01666 | 54.0 | 167 |
| 1063 | Aegis Sabre Peregrine | Drift ★ | C | Quantum Drive | 0.9 | 0.01666 | 54.0 | 167 |
| 1064 | Anvil C8 Pisces | Drift | C | Quantum Drive | 0.9 | 0.01666 | 54.0 | 167 |
| 1065 | Anvil C8R Pisces Rescue | Drift | C | Quantum Drive | 0.9 | 0.01666 | 54.0 | 167 |
| 1066 | Anvil C8X Pisces Expedition | Drift | C | Quantum Drive | 0.9 | 0.01666 | 54.0 | 167 |
| 1067 | Anvil F7C Hornet Mk II | Drift | C | Quantum Drive | 0.9 | 0.01666 | 54.0 | 167 |
| 1068 | Anvil F7C-R Hornet Tracker Mk II | Drift | C | Quantum Drive | 0.9 | 0.01666 | 54.0 | 167 |
| 1069 | Anvil F7C-S Hornet Ghost Mk II | Drift ★ | C | Quantum Drive | 0.9 | 0.01666 | 54.0 | 167 |
| 1070 | Anvil Hurricane | Drift | C | Quantum Drive | 0.9 | 0.01666 | 54.0 | 167 |
| 1071 | Aopoa San'tok.yāi | Drift | C | Quantum Drive | 0.9 | 0.01666 | 54.0 | 167 |
| 1072 | Crusader Intrepid | Drift | C | Quantum Drive | 0.9 | 0.01666 | 54.0 | 167 |
| 1073 | Drake Vulture | Drift | C | Quantum Drive | 0.9 | 0.01666 | 54.0 | 167 |
| 1074 | Gatac Syulen | Drift | C | Quantum Drive | 0.9 | 0.01666 | 54.0 | 167 |
| 1075 | MISC Fortune | Drift | C | Quantum Drive | 0.9 | 0.01666 | 54.0 | 167 |
| 1076 | MISC Prospector | Drift | C | Quantum Drive | 0.9 | 0.01666 | 54.0 | 167 |
| 1077 | Origin 100i | Drift | C | Quantum Drive | 0.9 | 0.01666 | 54.0 | 167 |
| 1078 | Origin 125a | Drift | C | Quantum Drive | 0.9 | 0.01666 | 54.0 | 167 |
| 1079 | Origin 135c | Drift | C | Quantum Drive | 0.9 | 0.01666 | 54.0 | 167 |
| 1080 | Origin 315p | Drift | C | Quantum Drive | 0.9 | 0.01666 | 54.0 | 167 |
| 1081 | RSI Aurora Mk II | Drift | C | Quantum Drive | 0.9 | 0.01666 | 54.0 | 167 |
| 1082 | RSI Mantis | Drift | C | Quantum Drive | 0.9 | 0.01666 | 54.0 | 167 |
| 1083 | RSI Meteor | Drift | C | Quantum Drive | 0.9 | 0.01666 | 54.0 | 167 |
| 1084 | RSI Scorpius | Drift | C | Quantum Drive | 0.9 | 0.01666 | 54.0 | 167 |
| 1085 | RSI Scorpius Antares | Drift | C | Quantum Drive | 0.9 | 0.01666 | 54.0 | 167 |
| 1086 | C.O. Nomad | Spectre | A | Quantum Drive | 1 | 0.01862 | 53.7 | 218 |
| 1087 | C.O. Nomad | Beacon | C | Quantum Drive | 1 | 0.01862 | 53.7 | 161 |
| 1088 | Drake Clipper | Spectre | A | Quantum Drive | 1 | 0.01862 | 53.7 | 218 |
| 1089 | Drake Clipper | Beacon | C | Quantum Drive | 1 | 0.01862 | 53.7 | 161 |
| 1090 | Drake Golem | Spectre | A | Quantum Drive | 1 | 0.01862 | 53.7 | 218 |
| 1091 | Drake Golem | Beacon | C | Quantum Drive | 1 | 0.01862 | 53.7 | 161 |
| 1092 | Drake Herald | Spectre | A | Quantum Drive | 1 | 0.01862 | 53.7 | 218 |
| 1093 | Drake Herald | Beacon | C | Quantum Drive | 1 | 0.01862 | 53.7 | 161 |
| 1094 | MISC Starlite | Spectre | A | Quantum Drive | 1 | 0.01862 | 53.7 | 218 |
| 1095 | MISC Starlite | Beacon | C | Quantum Drive | 1 | 0.01862 | 53.7 | 161 |
| 1096 | Anvil Gladiator | Siren | B | Quantum Drive | 1.1 | 0.02058 | 53.4 | 178 |
| 1097 | Banu Defender | Siren | B | Quantum Drive | 1.1 | 0.02058 | 53.4 | 178 |
| 1098 | Drake Golem OX | Siren | B | Quantum Drive | 1.1 | 0.02058 | 53.4 | 178 |
| 1099 | Aegis Avenger Stalker | Burst | B | Quantum Drive | 0.6 | 0.011368 | 52.8 | 230 |
| 1100 | Aegis Avenger Titan | Burst | B | Quantum Drive | 0.6 | 0.011368 | 52.8 | 230 |
| 1101 | Aegis Avenger Titan Renegade | Burst | B | Quantum Drive | 0.6 | 0.011368 | 52.8 | 230 |
| 1102 | Aegis Avenger Warlock | Burst | B | Quantum Drive | 0.6 | 0.011368 | 52.8 | 230 |
| 1103 | Aegis Gladius | Burst | B | Quantum Drive | 0.6 | 0.011368 | 52.8 | 230 |
| 1104 | Aegis Gladius Valiant | Burst | B | Quantum Drive | 0.6 | 0.011368 | 52.8 | 230 |
| 1105 | Anvil Arrow | Burst | B | Quantum Drive | 0.6 | 0.011368 | 52.8 | 230 |
| 1106 | Anvil Hawk | Burst | B | Quantum Drive | 0.6 | 0.011368 | 52.8 | 230 |
| 1107 | Aopoa Khartu-al | Burst | B | Quantum Drive | 0.6 | 0.011368 | 52.8 | 230 |
| 1108 | C.O. Mustang Alpha | Burst | B | Quantum Drive | 0.6 | 0.011368 | 52.8 | 230 |
| 1109 | C.O. Mustang Delta | Burst | B | Quantum Drive | 0.6 | 0.011368 | 52.8 | 230 |
| 1110 | C.O. Mustang Gamma | Burst | B | Quantum Drive | 0.6 | 0.011368 | 52.8 | 230 |
| 1111 | Esperia Blade | Burst | B | Quantum Drive | 0.6 | 0.011368 | 52.8 | 230 |
| 1112 | Esperia Talon | Burst | B | Quantum Drive | 0.6 | 0.011368 | 52.8 | 230 |
| 1113 | Esperia Talon Shrike | Burst | B | Quantum Drive | 0.6 | 0.011368 | 52.8 | 230 |
| 1114 | Grey's Basher | Burst | B | Quantum Drive | 0.6 | 0.011368 | 52.8 | 230 |
| 1115 | Kruger L-21 Wolf | Burst | B | Quantum Drive | 0.6 | 0.011368 | 52.8 | 230 |
| 1116 | Kruger L-22 Alpha Wolf | Burst | B | Quantum Drive | 0.6 | 0.011368 | 52.8 | 230 |
| 1117 | Mirai Razor | Burst | B | Quantum Drive | 0.6 | 0.011368 | 52.8 | 230 |
| 1118 | Mirai Razor EX | Burst | B | Quantum Drive | 0.6 | 0.011368 | 52.8 | 230 |
| 1119 | Mirai Razor LX | Burst | B | Quantum Drive | 0.6 | 0.011368 | 52.8 | 230 |
| 1120 | Origin 350r | Burst | B | Quantum Drive | 0.6 | 0.011368 | 52.8 | 230 |
| 1121 | Origin 85X Limited | Burst | B | Quantum Drive | 0.6 | 0.011368 | 52.8 | 230 |
| 1122 | Origin M50 Interceptor | Burst | B | Quantum Drive | 0.6 | 0.011368 | 52.8 | 230 |
| 1123 | Aegis Eclipse | Zephyr | B | Quantum Drive | 0.9 | 0.01764 | 51.0 | 184 |
| 1124 | Aegis Sabre | Zephyr | B | Quantum Drive | 0.9 | 0.01764 | 51.0 | 184 |
| 1125 | Aegis Sabre Comet | Zephyr | B | Quantum Drive | 0.9 | 0.01764 | 51.0 | 184 |
| 1126 | Aegis Sabre Firebird | Zephyr | B | Quantum Drive | 0.9 | 0.01764 | 51.0 | 184 |
| 1127 | Aegis Sabre Peregrine | Zephyr | B | Quantum Drive | 0.9 | 0.01764 | 51.0 | 184 |
| 1128 | Anvil C8 Pisces | Zephyr | B | Quantum Drive | 0.9 | 0.01764 | 51.0 | 184 |
| 1129 | Anvil C8R Pisces Rescue | Zephyr | B | Quantum Drive | 0.9 | 0.01764 | 51.0 | 184 |
| 1130 | Anvil C8X Pisces Expedition | Zephyr | B | Quantum Drive | 0.9 | 0.01764 | 51.0 | 184 |
| 1131 | Anvil F7C Hornet Mk II | Zephyr | B | Quantum Drive | 0.9 | 0.01764 | 51.0 | 184 |
| 1132 | Anvil F7C-R Hornet Tracker Mk II | Zephyr | B | Quantum Drive | 0.9 | 0.01764 | 51.0 | 184 |
| 1133 | Anvil F7C-S Hornet Ghost Mk II | Zephyr | B | Quantum Drive | 0.9 | 0.01764 | 51.0 | 184 |
| 1134 | Anvil Gladiator | VK-00 | A | Quantum Drive | 1.1 | 0.02156 | 51.0 | 210 |
| 1135 | Anvil Hurricane | Zephyr | B | Quantum Drive | 0.9 | 0.01764 | 51.0 | 184 |
| 1136 | Aopoa San'tok.yāi | Zephyr | B | Quantum Drive | 0.9 | 0.01764 | 51.0 | 184 |
| 1137 | Banu Defender | VK-00 | A | Quantum Drive | 1.1 | 0.02156 | 51.0 | 210 |
| 1138 | Crusader Intrepid | Zephyr | B | Quantum Drive | 0.9 | 0.01764 | 51.0 | 184 |
| 1139 | Drake Golem OX | VK-00 | A | Quantum Drive | 1.1 | 0.02156 | 51.0 | 210 |
| 1140 | Drake Vulture | Zephyr | B | Quantum Drive | 0.9 | 0.01764 | 51.0 | 184 |
| 1141 | Gatac Syulen | Zephyr | B | Quantum Drive | 0.9 | 0.01764 | 51.0 | 184 |
| 1142 | MISC Fortune | Zephyr | B | Quantum Drive | 0.9 | 0.01764 | 51.0 | 184 |
| 1143 | MISC Prospector | Zephyr | B | Quantum Drive | 0.9 | 0.01764 | 51.0 | 184 |
| 1144 | Origin 100i | Zephyr | B | Quantum Drive | 0.9 | 0.01764 | 51.0 | 184 |
| 1145 | Origin 125a | Zephyr | B | Quantum Drive | 0.9 | 0.01764 | 51.0 | 184 |
| 1146 | Origin 135c | Zephyr | B | Quantum Drive | 0.9 | 0.01764 | 51.0 | 184 |
| 1147 | Origin 315p | Zephyr | B | Quantum Drive | 0.9 | 0.01764 | 51.0 | 184 |
| 1148 | RSI Aurora Mk II | Zephyr | B | Quantum Drive | 0.9 | 0.01764 | 51.0 | 184 |
| 1149 | RSI Mantis | Zephyr | B | Quantum Drive | 0.9 | 0.01764 | 51.0 | 184 |
| 1150 | RSI Meteor | Zephyr | B | Quantum Drive | 0.9 | 0.01764 | 51.0 | 184 |
| 1151 | RSI Scorpius | Zephyr | B | Quantum Drive | 0.9 | 0.01764 | 51.0 | 184 |
| 1152 | RSI Scorpius Antares | Zephyr | B | Quantum Drive | 0.9 | 0.01764 | 51.0 | 184 |
| 1153 | C.O. Nomad | Siren | B | Quantum Drive | 1 | 0.02058 | 48.6 | 178 |
| 1154 | Drake Clipper | Siren | B | Quantum Drive | 1 | 0.02058 | 48.6 | 178 |
| 1155 | Drake Golem | Siren | B | Quantum Drive | 1 | 0.02058 | 48.6 | 178 |
| 1156 | Drake Herald | Siren | B | Quantum Drive | 1 | 0.02058 | 48.6 | 178 |
| 1157 | MISC Starlite | Siren | B | Quantum Drive | 1 | 0.02058 | 48.6 | 178 |
| 1158 | Aegis Eclipse | Spectre | A | Quantum Drive | 0.9 | 0.01862 | 48.3 | 218 |
| 1159 | Aegis Eclipse | Beacon | C | Quantum Drive | 0.9 | 0.01862 | 48.3 | 161 |
| 1160 | Aegis Sabre | Spectre | A | Quantum Drive | 0.9 | 0.01862 | 48.3 | 218 |
| 1161 | Aegis Sabre | Beacon | C | Quantum Drive | 0.9 | 0.01862 | 48.3 | 161 |
| 1162 | Aegis Sabre Comet | Spectre | A | Quantum Drive | 0.9 | 0.01862 | 48.3 | 218 |
| 1163 | Aegis Sabre Comet | Beacon | C | Quantum Drive | 0.9 | 0.01862 | 48.3 | 161 |
| 1164 | Aegis Sabre Firebird | Spectre | A | Quantum Drive | 0.9 | 0.01862 | 48.3 | 218 |
| 1165 | Aegis Sabre Firebird | Beacon | C | Quantum Drive | 0.9 | 0.01862 | 48.3 | 161 |
| 1166 | Aegis Sabre Peregrine | Spectre | A | Quantum Drive | 0.9 | 0.01862 | 48.3 | 218 |
| 1167 | Aegis Sabre Peregrine | Beacon | C | Quantum Drive | 0.9 | 0.01862 | 48.3 | 161 |
| 1168 | Anvil C8 Pisces | Spectre | A | Quantum Drive | 0.9 | 0.01862 | 48.3 | 218 |
| 1169 | Anvil C8 Pisces | Beacon | C | Quantum Drive | 0.9 | 0.01862 | 48.3 | 161 |
| 1170 | Anvil C8R Pisces Rescue | Spectre | A | Quantum Drive | 0.9 | 0.01862 | 48.3 | 218 |
| 1171 | Anvil C8R Pisces Rescue | Beacon | C | Quantum Drive | 0.9 | 0.01862 | 48.3 | 161 |
| 1172 | Anvil C8X Pisces Expedition | Spectre | A | Quantum Drive | 0.9 | 0.01862 | 48.3 | 218 |
| 1173 | Anvil C8X Pisces Expedition | Beacon | C | Quantum Drive | 0.9 | 0.01862 | 48.3 | 161 |
| 1174 | Anvil F7C Hornet Mk II | Spectre | A | Quantum Drive | 0.9 | 0.01862 | 48.3 | 218 |
| 1175 | Anvil F7C Hornet Mk II | Beacon | C | Quantum Drive | 0.9 | 0.01862 | 48.3 | 161 |
| 1176 | Anvil F7C-R Hornet Tracker Mk II | Spectre | A | Quantum Drive | 0.9 | 0.01862 | 48.3 | 218 |
| 1177 | Anvil F7C-R Hornet Tracker Mk II | Beacon | C | Quantum Drive | 0.9 | 0.01862 | 48.3 | 161 |
| 1178 | Anvil F7C-S Hornet Ghost Mk II | Spectre | A | Quantum Drive | 0.9 | 0.01862 | 48.3 | 218 |
| 1179 | Anvil F7C-S Hornet Ghost Mk II | Beacon | C | Quantum Drive | 0.9 | 0.01862 | 48.3 | 161 |
| 1180 | Anvil Hurricane | Spectre | A | Quantum Drive | 0.9 | 0.01862 | 48.3 | 218 |
| 1181 | Anvil Hurricane | Beacon | C | Quantum Drive | 0.9 | 0.01862 | 48.3 | 161 |
| 1182 | Aopoa San'tok.yāi | Spectre | A | Quantum Drive | 0.9 | 0.01862 | 48.3 | 218 |
| 1183 | Aopoa San'tok.yāi | Beacon ★ | C | Quantum Drive | 0.9 | 0.01862 | 48.3 | 161 |
| 1184 | Crusader Intrepid | Spectre | A | Quantum Drive | 0.9 | 0.01862 | 48.3 | 218 |
| 1185 | Crusader Intrepid | Beacon | C | Quantum Drive | 0.9 | 0.01862 | 48.3 | 161 |
| 1186 | Drake Vulture | Spectre | A | Quantum Drive | 0.9 | 0.01862 | 48.3 | 218 |
| 1187 | Drake Vulture | Beacon | C | Quantum Drive | 0.9 | 0.01862 | 48.3 | 161 |
| 1188 | Gatac Syulen | Spectre | A | Quantum Drive | 0.9 | 0.01862 | 48.3 | 218 |
| 1189 | Gatac Syulen | Beacon | C | Quantum Drive | 0.9 | 0.01862 | 48.3 | 161 |
| 1190 | MISC Fortune | Spectre | A | Quantum Drive | 0.9 | 0.01862 | 48.3 | 218 |
| 1191 | MISC Fortune | Beacon | C | Quantum Drive | 0.9 | 0.01862 | 48.3 | 161 |
| 1192 | MISC Prospector | Spectre | A | Quantum Drive | 0.9 | 0.01862 | 48.3 | 218 |
| 1193 | MISC Prospector | Beacon | C | Quantum Drive | 0.9 | 0.01862 | 48.3 | 161 |
| 1194 | Origin 100i | Spectre | A | Quantum Drive | 0.9 | 0.01862 | 48.3 | 218 |
| 1195 | Origin 100i | Beacon | C | Quantum Drive | 0.9 | 0.01862 | 48.3 | 161 |
| 1196 | Origin 125a | Spectre | A | Quantum Drive | 0.9 | 0.01862 | 48.3 | 218 |
| 1197 | Origin 125a | Beacon | C | Quantum Drive | 0.9 | 0.01862 | 48.3 | 161 |
| 1198 | Origin 135c | Spectre | A | Quantum Drive | 0.9 | 0.01862 | 48.3 | 218 |
| 1199 | Origin 135c | Beacon | C | Quantum Drive | 0.9 | 0.01862 | 48.3 | 161 |
| 1200 | Origin 315p | Spectre | A | Quantum Drive | 0.9 | 0.01862 | 48.3 | 218 |
| 1201 | Origin 315p | Beacon | C | Quantum Drive | 0.9 | 0.01862 | 48.3 | 161 |
| 1202 | RSI Aurora Mk II | Spectre | A | Quantum Drive | 0.9 | 0.01862 | 48.3 | 218 |
| 1203 | RSI Aurora Mk II | Beacon | C | Quantum Drive | 0.9 | 0.01862 | 48.3 | 161 |
| 1204 | RSI Mantis | Spectre | A | Quantum Drive | 0.9 | 0.01862 | 48.3 | 218 |
| 1205 | RSI Mantis | Beacon ★ | C | Quantum Drive | 0.9 | 0.01862 | 48.3 | 161 |
| 1206 | RSI Meteor | Spectre | A | Quantum Drive | 0.9 | 0.01862 | 48.3 | 218 |
| 1207 | RSI Meteor | Beacon ★ | C | Quantum Drive | 0.9 | 0.01862 | 48.3 | 161 |
| 1208 | RSI Scorpius | Spectre | A | Quantum Drive | 0.9 | 0.01862 | 48.3 | 218 |
| 1209 | RSI Scorpius | Beacon | C | Quantum Drive | 0.9 | 0.01862 | 48.3 | 161 |
| 1210 | RSI Scorpius Antares | Spectre | A | Quantum Drive | 0.9 | 0.01862 | 48.3 | 218 |
| 1211 | RSI Scorpius Antares | Beacon | C | Quantum Drive | 0.9 | 0.01862 | 48.3 | 161 |
| 1212 | Drake Cutter | Drift | C | Quantum Drive | 0.8 | 0.01666 | 48.0 | 167 |
| 1213 | Drake Cutter Scout | Drift | C | Quantum Drive | 0.8 | 0.01666 | 48.0 | 167 |
| 1214 | MISC Reliant Sen | Drift | C | Quantum Drive | 0.8 | 0.01666 | 48.0 | 167 |
| 1215 | RSI Salvation | Drift | C | Quantum Drive | 0.8 | 0.01666 | 48.0 | 167 |
| 1216 | C.O. Nomad | VK-00 | A | Quantum Drive | 1 | 0.02156 | 46.4 | 210 |
| 1217 | Drake Clipper | VK-00 | A | Quantum Drive | 1 | 0.02156 | 46.4 | 210 |
| 1218 | Drake Golem | VK-00 | A | Quantum Drive | 1 | 0.02156 | 46.4 | 210 |
| 1219 | Drake Herald | VK-00 | A | Quantum Drive | 1 | 0.02156 | 46.4 | 210 |
| 1220 | MISC Starlite | VK-00 | A | Quantum Drive | 1 | 0.02156 | 46.4 | 210 |
| 1221 | Drake Cutter | Zephyr | B | Quantum Drive | 0.8 | 0.01764 | 45.4 | 184 |
| 1222 | Drake Cutter Scout | Zephyr | B | Quantum Drive | 0.8 | 0.01764 | 45.4 | 184 |
| 1223 | MISC Reliant Sen | Zephyr | B | Quantum Drive | 0.8 | 0.01764 | 45.4 | 184 |
| 1224 | RSI Salvation | Zephyr | B | Quantum Drive | 0.8 | 0.01764 | 45.4 | 184 |
| 1225 | Aegis Eclipse | Siren | B | Quantum Drive | 0.9 | 0.02058 | 43.7 | 178 |
| 1226 | Aegis Sabre | Siren | B | Quantum Drive | 0.9 | 0.02058 | 43.7 | 178 |
| 1227 | Aegis Sabre Comet | Siren | B | Quantum Drive | 0.9 | 0.02058 | 43.7 | 178 |
| 1228 | Aegis Sabre Firebird | Siren | B | Quantum Drive | 0.9 | 0.02058 | 43.7 | 178 |
| 1229 | Aegis Sabre Peregrine | Siren | B | Quantum Drive | 0.9 | 0.02058 | 43.7 | 178 |
| 1230 | Anvil C8 Pisces | Siren | B | Quantum Drive | 0.9 | 0.02058 | 43.7 | 178 |
| 1231 | Anvil C8R Pisces Rescue | Siren | B | Quantum Drive | 0.9 | 0.02058 | 43.7 | 178 |
| 1232 | Anvil C8X Pisces Expedition | Siren | B | Quantum Drive | 0.9 | 0.02058 | 43.7 | 178 |
| 1233 | Anvil F7C Hornet Mk II | Siren | B | Quantum Drive | 0.9 | 0.02058 | 43.7 | 178 |
| 1234 | Anvil F7C-R Hornet Tracker Mk II | Siren | B | Quantum Drive | 0.9 | 0.02058 | 43.7 | 178 |
| 1235 | Anvil F7C-S Hornet Ghost Mk II | Siren | B | Quantum Drive | 0.9 | 0.02058 | 43.7 | 178 |
| 1236 | Anvil Hurricane | Siren | B | Quantum Drive | 0.9 | 0.02058 | 43.7 | 178 |
| 1237 | Aopoa San'tok.yāi | Siren | B | Quantum Drive | 0.9 | 0.02058 | 43.7 | 178 |
| 1238 | Crusader Intrepid | Siren | B | Quantum Drive | 0.9 | 0.02058 | 43.7 | 178 |
| 1239 | Drake Vulture | Siren | B | Quantum Drive | 0.9 | 0.02058 | 43.7 | 178 |
| 1240 | Gatac Syulen | Siren | B | Quantum Drive | 0.9 | 0.02058 | 43.7 | 178 |
| 1241 | MISC Fortune | Siren | B | Quantum Drive | 0.9 | 0.02058 | 43.7 | 178 |
| 1242 | MISC Prospector | Siren | B | Quantum Drive | 0.9 | 0.02058 | 43.7 | 178 |
| 1243 | Origin 100i | Siren | B | Quantum Drive | 0.9 | 0.02058 | 43.7 | 178 |
| 1244 | Origin 125a | Siren | B | Quantum Drive | 0.9 | 0.02058 | 43.7 | 178 |
| 1245 | Origin 135c | Siren | B | Quantum Drive | 0.9 | 0.02058 | 43.7 | 178 |
| 1246 | Origin 315p | Siren | B | Quantum Drive | 0.9 | 0.02058 | 43.7 | 178 |
| 1247 | RSI Aurora Mk II | Siren | B | Quantum Drive | 0.9 | 0.02058 | 43.7 | 178 |
| 1248 | RSI Mantis | Siren | B | Quantum Drive | 0.9 | 0.02058 | 43.7 | 178 |
| 1249 | RSI Meteor | Siren | B | Quantum Drive | 0.9 | 0.02058 | 43.7 | 178 |
| 1250 | RSI Scorpius | Siren | B | Quantum Drive | 0.9 | 0.02058 | 43.7 | 178 |
| 1251 | RSI Scorpius Antares | Siren | B | Quantum Drive | 0.9 | 0.02058 | 43.7 | 178 |
| 1252 | Drake Cutter | Spectre | A | Quantum Drive | 0.8 | 0.01862 | 43.0 | 218 |
| 1253 | Drake Cutter | Beacon | C | Quantum Drive | 0.8 | 0.01862 | 43.0 | 161 |
| 1254 | Drake Cutter Scout | Spectre | A | Quantum Drive | 0.8 | 0.01862 | 43.0 | 218 |
| 1255 | Drake Cutter Scout | Beacon | C | Quantum Drive | 0.8 | 0.01862 | 43.0 | 161 |
| 1256 | MISC Reliant Sen | Spectre | A | Quantum Drive | 0.8 | 0.01862 | 43.0 | 218 |
| 1257 | MISC Reliant Sen | Beacon | C | Quantum Drive | 0.8 | 0.01862 | 43.0 | 161 |
| 1258 | RSI Salvation | Spectre | A | Quantum Drive | 0.8 | 0.01862 | 43.0 | 218 |
| 1259 | RSI Salvation | Beacon | C | Quantum Drive | 0.8 | 0.01862 | 43.0 | 161 |
| 1260 | C.O. Mustang Beta | Drift | C | Quantum Drive | 0.7 | 0.01666 | 42.0 | 167 |
| 1261 | Drake Buccaneer | Drift | C | Quantum Drive | 0.7 | 0.01666 | 42.0 | 167 |
| 1262 | MISC Reliant Kore | Drift | C | Quantum Drive | 0.7 | 0.01666 | 42.0 | 167 |
| 1263 | MISC Reliant Mako | Drift ★ | C | Quantum Drive | 0.7 | 0.01666 | 42.0 | 167 |
| 1264 | MISC Reliant Tana | Drift | C | Quantum Drive | 0.7 | 0.01666 | 42.0 | 167 |
| 1265 | Origin 300i | Drift | C | Quantum Drive | 0.7 | 0.01666 | 42.0 | 167 |
| 1266 | Origin 325a | Drift | C | Quantum Drive | 0.7 | 0.01666 | 42.0 | 167 |
| 1267 | Aegis Eclipse | VK-00 | A | Quantum Drive | 0.9 | 0.02156 | 41.7 | 210 |
| 1268 | Aegis Sabre | VK-00 | A | Quantum Drive | 0.9 | 0.02156 | 41.7 | 210 |
| 1269 | Aegis Sabre Comet | VK-00 | A | Quantum Drive | 0.9 | 0.02156 | 41.7 | 210 |
| 1270 | Aegis Sabre Firebird | VK-00 | A | Quantum Drive | 0.9 | 0.02156 | 41.7 | 210 |
| 1271 | Aegis Sabre Peregrine | VK-00 | A | Quantum Drive | 0.9 | 0.02156 | 41.7 | 210 |
| 1272 | Anvil C8 Pisces | VK-00 | A | Quantum Drive | 0.9 | 0.02156 | 41.7 | 210 |
| 1273 | Anvil C8R Pisces Rescue | VK-00 | A | Quantum Drive | 0.9 | 0.02156 | 41.7 | 210 |
| 1274 | Anvil C8X Pisces Expedition | VK-00 | A | Quantum Drive | 0.9 | 0.02156 | 41.7 | 210 |
| 1275 | Anvil F7C Hornet Mk II | VK-00 | A | Quantum Drive | 0.9 | 0.02156 | 41.7 | 210 |
| 1276 | Anvil F7C-R Hornet Tracker Mk II | VK-00 | A | Quantum Drive | 0.9 | 0.02156 | 41.7 | 210 |
| 1277 | Anvil F7C-S Hornet Ghost Mk II | VK-00 | A | Quantum Drive | 0.9 | 0.02156 | 41.7 | 210 |
| 1278 | Anvil Hurricane | VK-00 | A | Quantum Drive | 0.9 | 0.02156 | 41.7 | 210 |
| 1279 | Aopoa San'tok.yāi | VK-00 | A | Quantum Drive | 0.9 | 0.02156 | 41.7 | 210 |
| 1280 | Crusader Intrepid | VK-00 | A | Quantum Drive | 0.9 | 0.02156 | 41.7 | 210 |
| 1281 | Drake Vulture | VK-00 | A | Quantum Drive | 0.9 | 0.02156 | 41.7 | 210 |
| 1282 | Gatac Syulen | VK-00 | A | Quantum Drive | 0.9 | 0.02156 | 41.7 | 210 |
| 1283 | MISC Fortune | VK-00 | A | Quantum Drive | 0.9 | 0.02156 | 41.7 | 210 |
| 1284 | MISC Prospector | VK-00 | A | Quantum Drive | 0.9 | 0.02156 | 41.7 | 210 |
| 1285 | Origin 100i | VK-00 | A | Quantum Drive | 0.9 | 0.02156 | 41.7 | 210 |
| 1286 | Origin 125a | VK-00 | A | Quantum Drive | 0.9 | 0.02156 | 41.7 | 210 |
| 1287 | Origin 135c | VK-00 | A | Quantum Drive | 0.9 | 0.02156 | 41.7 | 210 |
| 1288 | Origin 315p | VK-00 | A | Quantum Drive | 0.9 | 0.02156 | 41.7 | 210 |
| 1289 | RSI Aurora Mk II | VK-00 | A | Quantum Drive | 0.9 | 0.02156 | 41.7 | 210 |
| 1290 | RSI Mantis | VK-00 | A | Quantum Drive | 0.9 | 0.02156 | 41.7 | 210 |
| 1291 | RSI Meteor | VK-00 | A | Quantum Drive | 0.9 | 0.02156 | 41.7 | 210 |
| 1292 | RSI Scorpius | VK-00 | A | Quantum Drive | 0.9 | 0.02156 | 41.7 | 210 |
| 1293 | RSI Scorpius Antares | VK-00 | A | Quantum Drive | 0.9 | 0.02156 | 41.7 | 210 |
| 1294 | C.O. Mustang Beta | Zephyr | B | Quantum Drive | 0.7 | 0.01764 | 39.7 | 184 |
| 1295 | Drake Buccaneer | Zephyr | B | Quantum Drive | 0.7 | 0.01764 | 39.7 | 184 |
| 1296 | MISC Reliant Kore | Zephyr | B | Quantum Drive | 0.7 | 0.01764 | 39.7 | 184 |
| 1297 | MISC Reliant Mako | Zephyr | B | Quantum Drive | 0.7 | 0.01764 | 39.7 | 184 |
| 1298 | MISC Reliant Tana | Zephyr | B | Quantum Drive | 0.7 | 0.01764 | 39.7 | 184 |
| 1299 | Origin 300i | Zephyr | B | Quantum Drive | 0.7 | 0.01764 | 39.7 | 184 |
| 1300 | Origin 325a | Zephyr | B | Quantum Drive | 0.7 | 0.01764 | 39.7 | 184 |
| 1301 | Drake Cutter | Siren | B | Quantum Drive | 0.8 | 0.02058 | 38.9 | 178 |
| 1302 | Drake Cutter Scout | Siren | B | Quantum Drive | 0.8 | 0.02058 | 38.9 | 178 |
| 1303 | MISC Reliant Sen | Siren | B | Quantum Drive | 0.8 | 0.02058 | 38.9 | 178 |
| 1304 | RSI Salvation | Siren | B | Quantum Drive | 0.8 | 0.02058 | 38.9 | 178 |
| 1305 | C.O. Mustang Beta | Spectre | A | Quantum Drive | 0.7 | 0.01862 | 37.6 | 218 |
| 1306 | C.O. Mustang Beta | Beacon | C | Quantum Drive | 0.7 | 0.01862 | 37.6 | 161 |
| 1307 | Drake Buccaneer | Spectre | A | Quantum Drive | 0.7 | 0.01862 | 37.6 | 218 |
| 1308 | Drake Buccaneer | Beacon | C | Quantum Drive | 0.7 | 0.01862 | 37.6 | 161 |
| 1309 | MISC Reliant Kore | Spectre | A | Quantum Drive | 0.7 | 0.01862 | 37.6 | 218 |
| 1310 | MISC Reliant Kore | Beacon | C | Quantum Drive | 0.7 | 0.01862 | 37.6 | 161 |
| 1311 | MISC Reliant Mako | Spectre | A | Quantum Drive | 0.7 | 0.01862 | 37.6 | 218 |
| 1312 | MISC Reliant Mako | Beacon | C | Quantum Drive | 0.7 | 0.01862 | 37.6 | 161 |
| 1313 | MISC Reliant Tana | Spectre | A | Quantum Drive | 0.7 | 0.01862 | 37.6 | 218 |
| 1314 | MISC Reliant Tana | Beacon ★ | C | Quantum Drive | 0.7 | 0.01862 | 37.6 | 161 |
| 1315 | Origin 300i | Spectre | A | Quantum Drive | 0.7 | 0.01862 | 37.6 | 218 |
| 1316 | Origin 300i | Beacon | C | Quantum Drive | 0.7 | 0.01862 | 37.6 | 161 |
| 1317 | Origin 325a | Spectre | A | Quantum Drive | 0.7 | 0.01862 | 37.6 | 218 |
| 1318 | Origin 325a | Beacon ★ | C | Quantum Drive | 0.7 | 0.01862 | 37.6 | 161 |
| 1319 | Drake Cutter | VK-00 | A | Quantum Drive | 0.8 | 0.02156 | 37.1 | 210 |
| 1320 | Drake Cutter Scout | VK-00 | A | Quantum Drive | 0.8 | 0.02156 | 37.1 | 210 |
| 1321 | MISC Reliant Sen | VK-00 | A | Quantum Drive | 0.8 | 0.02156 | 37.1 | 210 |
| 1322 | RSI Salvation | VK-00 | A | Quantum Drive | 0.8 | 0.02156 | 37.1 | 210 |
| 1323 | Aegis Avenger Stalker | Drift | C | Quantum Drive | 0.6 | 0.01666 | 36.0 | 167 |
| 1324 | Aegis Avenger Titan | Drift | C | Quantum Drive | 0.6 | 0.01666 | 36.0 | 167 |
| 1325 | Aegis Avenger Titan Renegade | Drift | C | Quantum Drive | 0.6 | 0.01666 | 36.0 | 167 |
| 1326 | Aegis Avenger Warlock | Drift | C | Quantum Drive | 0.6 | 0.01666 | 36.0 | 167 |
| 1327 | Aegis Gladius | Drift | C | Quantum Drive | 0.6 | 0.01666 | 36.0 | 167 |
| 1328 | Aegis Gladius Valiant | Drift | C | Quantum Drive | 0.6 | 0.01666 | 36.0 | 167 |
| 1329 | Anvil Arrow | Drift | C | Quantum Drive | 0.6 | 0.01666 | 36.0 | 167 |
| 1330 | Anvil Hawk | Drift | C | Quantum Drive | 0.6 | 0.01666 | 36.0 | 167 |
| 1331 | Aopoa Khartu-al | Drift | C | Quantum Drive | 0.6 | 0.01666 | 36.0 | 167 |
| 1332 | C.O. Mustang Alpha | Drift | C | Quantum Drive | 0.6 | 0.01666 | 36.0 | 167 |
| 1333 | C.O. Mustang Delta | Drift | C | Quantum Drive | 0.6 | 0.01666 | 36.0 | 167 |
| 1334 | C.O. Mustang Gamma | Drift | C | Quantum Drive | 0.6 | 0.01666 | 36.0 | 167 |
| 1335 | Esperia Blade | Drift | C | Quantum Drive | 0.6 | 0.01666 | 36.0 | 167 |
| 1336 | Esperia Talon | Drift ★ | C | Quantum Drive | 0.6 | 0.01666 | 36.0 | 167 |
| 1337 | Esperia Talon Shrike | Drift ★ | C | Quantum Drive | 0.6 | 0.01666 | 36.0 | 167 |
| 1338 | Grey's Basher | Drift | C | Quantum Drive | 0.6 | 0.01666 | 36.0 | 167 |
| 1339 | Kruger L-21 Wolf | Drift | C | Quantum Drive | 0.6 | 0.01666 | 36.0 | 167 |
| 1340 | Kruger L-22 Alpha Wolf | Drift | C | Quantum Drive | 0.6 | 0.01666 | 36.0 | 167 |
| 1341 | Mirai Razor | Drift | C | Quantum Drive | 0.6 | 0.01666 | 36.0 | 167 |
| 1342 | Mirai Razor EX | Drift | C | Quantum Drive | 0.6 | 0.01666 | 36.0 | 167 |
| 1343 | Mirai Razor LX | Drift | C | Quantum Drive | 0.6 | 0.01666 | 36.0 | 167 |
| 1344 | Origin 350r | Drift | C | Quantum Drive | 0.6 | 0.01666 | 36.0 | 167 |
| 1345 | Origin 85X Limited | Drift | C | Quantum Drive | 0.6 | 0.01666 | 36.0 | 167 |
| 1346 | Origin M50 Interceptor | Drift | C | Quantum Drive | 0.6 | 0.01666 | 36.0 | 167 |
| 1347 | Aegis Avenger Stalker | Zephyr | B | Quantum Drive | 0.6 | 0.01764 | 34.0 | 184 |
| 1348 | Aegis Avenger Titan | Zephyr | B | Quantum Drive | 0.6 | 0.01764 | 34.0 | 184 |
| 1349 | Aegis Avenger Titan Renegade | Zephyr | B | Quantum Drive | 0.6 | 0.01764 | 34.0 | 184 |
| 1350 | Aegis Avenger Warlock | Zephyr | B | Quantum Drive | 0.6 | 0.01764 | 34.0 | 184 |
| 1351 | Aegis Gladius | Zephyr | B | Quantum Drive | 0.6 | 0.01764 | 34.0 | 184 |
| 1352 | Aegis Gladius Valiant | Zephyr | B | Quantum Drive | 0.6 | 0.01764 | 34.0 | 184 |
| 1353 | Anvil Arrow | Zephyr | B | Quantum Drive | 0.6 | 0.01764 | 34.0 | 184 |
| 1354 | Anvil Hawk | Zephyr | B | Quantum Drive | 0.6 | 0.01764 | 34.0 | 184 |
| 1355 | Aopoa Khartu-al | Zephyr | B | Quantum Drive | 0.6 | 0.01764 | 34.0 | 184 |
| 1356 | C.O. Mustang Alpha | Zephyr | B | Quantum Drive | 0.6 | 0.01764 | 34.0 | 184 |
| 1357 | C.O. Mustang Beta | Siren | B | Quantum Drive | 0.7 | 0.02058 | 34.0 | 178 |
| 1358 | C.O. Mustang Delta | Zephyr | B | Quantum Drive | 0.6 | 0.01764 | 34.0 | 184 |
| 1359 | C.O. Mustang Gamma | Zephyr | B | Quantum Drive | 0.6 | 0.01764 | 34.0 | 184 |
| 1360 | Drake Buccaneer | Siren | B | Quantum Drive | 0.7 | 0.02058 | 34.0 | 178 |
| 1361 | Esperia Blade | Zephyr | B | Quantum Drive | 0.6 | 0.01764 | 34.0 | 184 |
| 1362 | Esperia Talon | Zephyr | B | Quantum Drive | 0.6 | 0.01764 | 34.0 | 184 |
| 1363 | Esperia Talon Shrike | Zephyr | B | Quantum Drive | 0.6 | 0.01764 | 34.0 | 184 |
| 1364 | Grey's Basher | Zephyr | B | Quantum Drive | 0.6 | 0.01764 | 34.0 | 184 |
| 1365 | Kruger L-21 Wolf | Zephyr | B | Quantum Drive | 0.6 | 0.01764 | 34.0 | 184 |
| 1366 | Kruger L-22 Alpha Wolf | Zephyr | B | Quantum Drive | 0.6 | 0.01764 | 34.0 | 184 |
| 1367 | Mirai Razor | Zephyr | B | Quantum Drive | 0.6 | 0.01764 | 34.0 | 184 |
| 1368 | Mirai Razor EX | Zephyr | B | Quantum Drive | 0.6 | 0.01764 | 34.0 | 184 |
| 1369 | Mirai Razor LX | Zephyr | B | Quantum Drive | 0.6 | 0.01764 | 34.0 | 184 |
| 1370 | MISC Reliant Kore | Siren | B | Quantum Drive | 0.7 | 0.02058 | 34.0 | 178 |
| 1371 | MISC Reliant Mako | Siren | B | Quantum Drive | 0.7 | 0.02058 | 34.0 | 178 |
| 1372 | MISC Reliant Tana | Siren | B | Quantum Drive | 0.7 | 0.02058 | 34.0 | 178 |
| 1373 | Origin 300i | Siren | B | Quantum Drive | 0.7 | 0.02058 | 34.0 | 178 |
| 1374 | Origin 325a | Siren | B | Quantum Drive | 0.7 | 0.02058 | 34.0 | 178 |
| 1375 | Origin 350r | Zephyr | B | Quantum Drive | 0.6 | 0.01764 | 34.0 | 184 |
| 1376 | Origin 85X Limited | Zephyr | B | Quantum Drive | 0.6 | 0.01764 | 34.0 | 184 |
| 1377 | Origin M50 Interceptor | Zephyr | B | Quantum Drive | 0.6 | 0.01764 | 34.0 | 184 |
| 1378 | C.O. Mustang Beta | VK-00 | A | Quantum Drive | 0.7 | 0.02156 | 32.5 | 210 |
| 1379 | Drake Buccaneer | VK-00 | A | Quantum Drive | 0.7 | 0.02156 | 32.5 | 210 |
| 1380 | MISC Reliant Kore | VK-00 | A | Quantum Drive | 0.7 | 0.02156 | 32.5 | 210 |
| 1381 | MISC Reliant Mako | VK-00 | A | Quantum Drive | 0.7 | 0.02156 | 32.5 | 210 |
| 1382 | MISC Reliant Tana | VK-00 | A | Quantum Drive | 0.7 | 0.02156 | 32.5 | 210 |
| 1383 | Origin 300i | VK-00 | A | Quantum Drive | 0.7 | 0.02156 | 32.5 | 210 |
| 1384 | Origin 325a | VK-00 | A | Quantum Drive | 0.7 | 0.02156 | 32.5 | 210 |
| 1385 | Aegis Avenger Stalker | Spectre | A | Quantum Drive | 0.6 | 0.01862 | 32.2 | 218 |
| 1386 | Aegis Avenger Stalker | Beacon | C | Quantum Drive | 0.6 | 0.01862 | 32.2 | 161 |
| 1387 | Aegis Avenger Titan | Spectre | A | Quantum Drive | 0.6 | 0.01862 | 32.2 | 218 |
| 1388 | Aegis Avenger Titan | Beacon | C | Quantum Drive | 0.6 | 0.01862 | 32.2 | 161 |
| 1389 | Aegis Avenger Titan Renegade | Spectre | A | Quantum Drive | 0.6 | 0.01862 | 32.2 | 218 |
| 1390 | Aegis Avenger Titan Renegade | Beacon | C | Quantum Drive | 0.6 | 0.01862 | 32.2 | 161 |
| 1391 | Aegis Avenger Warlock | Spectre | A | Quantum Drive | 0.6 | 0.01862 | 32.2 | 218 |
| 1392 | Aegis Avenger Warlock | Beacon | C | Quantum Drive | 0.6 | 0.01862 | 32.2 | 161 |
| 1393 | Aegis Gladius | Spectre | A | Quantum Drive | 0.6 | 0.01862 | 32.2 | 218 |
| 1394 | Aegis Gladius | Beacon ★ | C | Quantum Drive | 0.6 | 0.01862 | 32.2 | 161 |
| 1395 | Aegis Gladius Valiant | Spectre | A | Quantum Drive | 0.6 | 0.01862 | 32.2 | 218 |
| 1396 | Aegis Gladius Valiant | Beacon ★ | C | Quantum Drive | 0.6 | 0.01862 | 32.2 | 161 |
| 1397 | Anvil Arrow | Spectre | A | Quantum Drive | 0.6 | 0.01862 | 32.2 | 218 |
| 1398 | Anvil Arrow | Beacon ★ | C | Quantum Drive | 0.6 | 0.01862 | 32.2 | 161 |
| 1399 | Anvil Hawk | Spectre | A | Quantum Drive | 0.6 | 0.01862 | 32.2 | 218 |
| 1400 | Anvil Hawk | Beacon | C | Quantum Drive | 0.6 | 0.01862 | 32.2 | 161 |
| 1401 | Aopoa Khartu-al | Spectre | A | Quantum Drive | 0.6 | 0.01862 | 32.2 | 218 |
| 1402 | Aopoa Khartu-al | Beacon | C | Quantum Drive | 0.6 | 0.01862 | 32.2 | 161 |
| 1403 | C.O. Mustang Alpha | Spectre | A | Quantum Drive | 0.6 | 0.01862 | 32.2 | 218 |
| 1404 | C.O. Mustang Alpha | Beacon | C | Quantum Drive | 0.6 | 0.01862 | 32.2 | 161 |
| 1405 | C.O. Mustang Delta | Spectre | A | Quantum Drive | 0.6 | 0.01862 | 32.2 | 218 |
| 1406 | C.O. Mustang Delta | Beacon | C | Quantum Drive | 0.6 | 0.01862 | 32.2 | 161 |
| 1407 | C.O. Mustang Gamma | Spectre | A | Quantum Drive | 0.6 | 0.01862 | 32.2 | 218 |
| 1408 | C.O. Mustang Gamma | Beacon | C | Quantum Drive | 0.6 | 0.01862 | 32.2 | 161 |
| 1409 | Esperia Blade | Spectre | A | Quantum Drive | 0.6 | 0.01862 | 32.2 | 218 |
| 1410 | Esperia Blade | Beacon | C | Quantum Drive | 0.6 | 0.01862 | 32.2 | 161 |
| 1411 | Esperia Talon | Spectre | A | Quantum Drive | 0.6 | 0.01862 | 32.2 | 218 |
| 1412 | Esperia Talon | Beacon | C | Quantum Drive | 0.6 | 0.01862 | 32.2 | 161 |
| 1413 | Esperia Talon Shrike | Spectre | A | Quantum Drive | 0.6 | 0.01862 | 32.2 | 218 |
| 1414 | Esperia Talon Shrike | Beacon | C | Quantum Drive | 0.6 | 0.01862 | 32.2 | 161 |
| 1415 | Grey's Basher | Spectre | A | Quantum Drive | 0.6 | 0.01862 | 32.2 | 218 |
| 1416 | Grey's Basher | Beacon | C | Quantum Drive | 0.6 | 0.01862 | 32.2 | 161 |
| 1417 | Kruger L-21 Wolf | Spectre | A | Quantum Drive | 0.6 | 0.01862 | 32.2 | 218 |
| 1418 | Kruger L-21 Wolf | Beacon | C | Quantum Drive | 0.6 | 0.01862 | 32.2 | 161 |
| 1419 | Kruger L-22 Alpha Wolf | Spectre | A | Quantum Drive | 0.6 | 0.01862 | 32.2 | 218 |
| 1420 | Kruger L-22 Alpha Wolf | Beacon | C | Quantum Drive | 0.6 | 0.01862 | 32.2 | 161 |
| 1421 | Mirai Razor | Spectre | A | Quantum Drive | 0.6 | 0.01862 | 32.2 | 218 |
| 1422 | Mirai Razor | Beacon | C | Quantum Drive | 0.6 | 0.01862 | 32.2 | 161 |
| 1423 | Mirai Razor EX | Spectre | A | Quantum Drive | 0.6 | 0.01862 | 32.2 | 218 |
| 1424 | Mirai Razor EX | Beacon | C | Quantum Drive | 0.6 | 0.01862 | 32.2 | 161 |
| 1425 | Mirai Razor LX | Spectre | A | Quantum Drive | 0.6 | 0.01862 | 32.2 | 218 |
| 1426 | Mirai Razor LX | Beacon | C | Quantum Drive | 0.6 | 0.01862 | 32.2 | 161 |
| 1427 | Origin 350r | Spectre | A | Quantum Drive | 0.6 | 0.01862 | 32.2 | 218 |
| 1428 | Origin 350r | Beacon | C | Quantum Drive | 0.6 | 0.01862 | 32.2 | 161 |
| 1429 | Origin 85X Limited | Spectre | A | Quantum Drive | 0.6 | 0.01862 | 32.2 | 218 |
| 1430 | Origin 85X Limited | Beacon ★ | C | Quantum Drive | 0.6 | 0.01862 | 32.2 | 161 |
| 1431 | Origin M50 Interceptor | Spectre | A | Quantum Drive | 0.6 | 0.01862 | 32.2 | 218 |
| 1432 | Origin M50 Interceptor | Beacon | C | Quantum Drive | 0.6 | 0.01862 | 32.2 | 161 |
| 1433 | Aegis Avenger Stalker | Siren | B | Quantum Drive | 0.6 | 0.02058 | 29.2 | 178 |
| 1434 | Aegis Avenger Titan | Siren | B | Quantum Drive | 0.6 | 0.02058 | 29.2 | 178 |
| 1435 | Aegis Avenger Titan Renegade | Siren | B | Quantum Drive | 0.6 | 0.02058 | 29.2 | 178 |
| 1436 | Aegis Avenger Warlock | Siren | B | Quantum Drive | 0.6 | 0.02058 | 29.2 | 178 |
| 1437 | Aegis Gladius | Siren | B | Quantum Drive | 0.6 | 0.02058 | 29.2 | 178 |
| 1438 | Aegis Gladius Valiant | Siren | B | Quantum Drive | 0.6 | 0.02058 | 29.2 | 178 |
| 1439 | Anvil Arrow | Siren | B | Quantum Drive | 0.6 | 0.02058 | 29.2 | 178 |
| 1440 | Anvil Hawk | Siren | B | Quantum Drive | 0.6 | 0.02058 | 29.2 | 178 |
| 1441 | Aopoa Khartu-al | Siren | B | Quantum Drive | 0.6 | 0.02058 | 29.2 | 178 |
| 1442 | C.O. Mustang Alpha | Siren | B | Quantum Drive | 0.6 | 0.02058 | 29.2 | 178 |
| 1443 | C.O. Mustang Delta | Siren | B | Quantum Drive | 0.6 | 0.02058 | 29.2 | 178 |
| 1444 | C.O. Mustang Gamma | Siren | B | Quantum Drive | 0.6 | 0.02058 | 29.2 | 178 |
| 1445 | Esperia Blade | Siren | B | Quantum Drive | 0.6 | 0.02058 | 29.2 | 178 |
| 1446 | Esperia Talon | Siren | B | Quantum Drive | 0.6 | 0.02058 | 29.2 | 178 |
| 1447 | Esperia Talon Shrike | Siren | B | Quantum Drive | 0.6 | 0.02058 | 29.2 | 178 |
| 1448 | Grey's Basher | Siren | B | Quantum Drive | 0.6 | 0.02058 | 29.2 | 178 |
| 1449 | Kruger L-21 Wolf | Siren | B | Quantum Drive | 0.6 | 0.02058 | 29.2 | 178 |
| 1450 | Kruger L-22 Alpha Wolf | Siren | B | Quantum Drive | 0.6 | 0.02058 | 29.2 | 178 |
| 1451 | Mirai Razor | Siren | B | Quantum Drive | 0.6 | 0.02058 | 29.2 | 178 |
| 1452 | Mirai Razor EX | Siren | B | Quantum Drive | 0.6 | 0.02058 | 29.2 | 178 |
| 1453 | Mirai Razor LX | Siren | B | Quantum Drive | 0.6 | 0.02058 | 29.2 | 178 |
| 1454 | Origin 350r | Siren | B | Quantum Drive | 0.6 | 0.02058 | 29.2 | 178 |
| 1455 | Origin 85X Limited | Siren | B | Quantum Drive | 0.6 | 0.02058 | 29.2 | 178 |
| 1456 | Origin M50 Interceptor | Siren | B | Quantum Drive | 0.6 | 0.02058 | 29.2 | 178 |
| 1457 | Aegis Avenger Stalker | VK-00 | A | Quantum Drive | 0.6 | 0.02156 | 27.8 | 210 |
| 1458 | Aegis Avenger Titan | VK-00 | A | Quantum Drive | 0.6 | 0.02156 | 27.8 | 210 |
| 1459 | Aegis Avenger Titan Renegade | VK-00 | A | Quantum Drive | 0.6 | 0.02156 | 27.8 | 210 |
| 1460 | Aegis Avenger Warlock | VK-00 | A | Quantum Drive | 0.6 | 0.02156 | 27.8 | 210 |
| 1461 | Aegis Gladius | VK-00 | A | Quantum Drive | 0.6 | 0.02156 | 27.8 | 210 |
| 1462 | Aegis Gladius Valiant | VK-00 | A | Quantum Drive | 0.6 | 0.02156 | 27.8 | 210 |
| 1463 | Anvil Arrow | VK-00 | A | Quantum Drive | 0.6 | 0.02156 | 27.8 | 210 |
| 1464 | Anvil Hawk | VK-00 | A | Quantum Drive | 0.6 | 0.02156 | 27.8 | 210 |
| 1465 | Aopoa Khartu-al | VK-00 | A | Quantum Drive | 0.6 | 0.02156 | 27.8 | 210 |
| 1466 | C.O. Mustang Alpha | VK-00 | A | Quantum Drive | 0.6 | 0.02156 | 27.8 | 210 |
| 1467 | C.O. Mustang Delta | VK-00 | A | Quantum Drive | 0.6 | 0.02156 | 27.8 | 210 |
| 1468 | C.O. Mustang Gamma | VK-00 | A | Quantum Drive | 0.6 | 0.02156 | 27.8 | 210 |
| 1469 | Esperia Blade | VK-00 | A | Quantum Drive | 0.6 | 0.02156 | 27.8 | 210 |
| 1470 | Esperia Talon | VK-00 | A | Quantum Drive | 0.6 | 0.02156 | 27.8 | 210 |
| 1471 | Esperia Talon Shrike | VK-00 | A | Quantum Drive | 0.6 | 0.02156 | 27.8 | 210 |
| 1472 | Grey's Basher | VK-00 | A | Quantum Drive | 0.6 | 0.02156 | 27.8 | 210 |
| 1473 | Kruger L-21 Wolf | VK-00 | A | Quantum Drive | 0.6 | 0.02156 | 27.8 | 210 |
| 1474 | Kruger L-22 Alpha Wolf | VK-00 ★ | A | Quantum Drive | 0.6 | 0.02156 | 27.8 | 210 |
| 1475 | Mirai Razor | VK-00 | A | Quantum Drive | 0.6 | 0.02156 | 27.8 | 210 |
| 1476 | Mirai Razor EX | VK-00 | A | Quantum Drive | 0.6 | 0.02156 | 27.8 | 210 |
| 1477 | Mirai Razor LX | VK-00 | A | Quantum Drive | 0.6 | 0.02156 | 27.8 | 210 |
| 1478 | Origin 350r | VK-00 | A | Quantum Drive | 0.6 | 0.02156 | 27.8 | 210 |
| 1479 | Origin 85X Limited | VK-00 | A | Quantum Drive | 0.6 | 0.02156 | 27.8 | 210 |
| 1480 | Origin M50 Interceptor | VK-00 | A | Quantum Drive | 0.6 | 0.02156 | 27.8 | 210 |

## Quantum drive size 2 (46 ships, 920 combinations)

| # | Ship | Quantum drive | Grade | Class | Tank SCU | SCU/Gm | Range Gm | Speed Mm/s |
|--|--|--|--|--|--|--|--|--|
| 1 | Origin 600i | SparkFire | C | Quantum Drive | 9.9 | 0.00545 | 1816.5 | 301 |
| 2 | Origin 600i Touring | SparkFire | C | Quantum Drive | 9.9 | 0.00545 | 1816.5 | 301 |
| 3 | RSI Apollo Medivac | SparkFire | C | Quantum Drive | 9.4 | 0.00545 | 1724.8 | 301 |
| 4 | RSI Apollo Triage | SparkFire | C | Quantum Drive | 9.4 | 0.00545 | 1724.8 | 301 |
| 5 | RSI Hermes | SparkFire | C | Quantum Drive | 9.4 | 0.00545 | 1724.8 | 301 |
| 6 | Origin 600i | Huracan | B | Quantum Drive | 9.9 | 0.006104 | 1621.9 | 304 |
| 7 | Origin 600i Touring | Huracan | B | Quantum Drive | 9.9 | 0.006104 | 1621.9 | 304 |
| 8 | MISC Starlancer MAX | SparkFire ★ | C | Quantum Drive | 8.6 | 0.00545 | 1578.0 | 301 |
| 9 | MISC Starlancer TAC | SparkFire ★ | C | Quantum Drive | 8.6 | 0.00545 | 1578.0 | 301 |
| 10 | MISC Hull B | SparkFire ★ | C | Quantum Drive | 8.4 | 0.00545 | 1541.3 | 301 |
| 11 | RSI Apollo Medivac | Huracan | B | Quantum Drive | 9.4 | 0.006104 | 1540.0 | 304 |
| 12 | RSI Apollo Triage | Huracan | B | Quantum Drive | 9.4 | 0.006104 | 1540.0 | 304 |
| 13 | RSI Hermes | Huracan | B | Quantum Drive | 9.4 | 0.006104 | 1540.0 | 304 |
| 14 | Origin 600i | SunFire | B | Quantum Drive | 9.9 | 0.00654 | 1513.8 | 331 |
| 15 | Origin 600i | Bolon | C | Quantum Drive | 9.9 | 0.00654 | 1513.8 | 276 |
| 16 | Origin 600i Touring | SunFire | B | Quantum Drive | 9.9 | 0.00654 | 1513.8 | 331 |
| 17 | Origin 600i Touring | Bolon | C | Quantum Drive | 9.9 | 0.00654 | 1513.8 | 276 |
| 18 | Crusader Mercury Star Runner | SparkFire | C | Quantum Drive | 8.1 | 0.00545 | 1486.2 | 301 |
| 19 | Drake Corsair | SparkFire | C | Quantum Drive | 8.1 | 0.00545 | 1486.2 | 301 |
| 20 | Origin 400i | SparkFire | C | Quantum Drive | 8.1 | 0.00545 | 1486.2 | 301 |
| 21 | Origin 600i | Yaluk | D | Quantum Drive | 9.9 | 0.006758 | 1464.9 | 248 |
| 22 | Origin 600i Touring | Yaluk | D | Quantum Drive | 9.9 | 0.006758 | 1464.9 | 248 |
| 23 | RSI Apollo Medivac | SunFire | B | Quantum Drive | 9.4 | 0.00654 | 1437.3 | 331 |
| 24 | RSI Apollo Medivac | Bolon | C | Quantum Drive | 9.4 | 0.00654 | 1437.3 | 276 |
| 25 | RSI Apollo Triage | SunFire | B | Quantum Drive | 9.4 | 0.00654 | 1437.3 | 331 |
| 26 | RSI Apollo Triage | Bolon | C | Quantum Drive | 9.4 | 0.00654 | 1437.3 | 276 |
| 27 | RSI Hermes | SunFire | B | Quantum Drive | 9.4 | 0.00654 | 1437.3 | 331 |
| 28 | RSI Hermes | Bolon | C | Quantum Drive | 9.4 | 0.00654 | 1437.3 | 276 |
| 29 | Anvil Asgard | SparkFire | C | Quantum Drive | 7.7 | 0.00545 | 1412.8 | 301 |
| 30 | Anvil Valkyrie | SparkFire | C | Quantum Drive | 7.7 | 0.00545 | 1412.8 | 301 |
| 31 | RSI Constellation Mk IV Taurus | SparkFire | C | Quantum Drive | 7.7 | 0.00545 | 1412.8 | 301 |
| 32 | MISC Starlancer MAX | Huracan | B | Quantum Drive | 8.6 | 0.006104 | 1408.9 | 304 |
| 33 | MISC Starlancer TAC | Huracan | B | Quantum Drive | 8.6 | 0.006104 | 1408.9 | 304 |
| 34 | RSI Apollo Medivac | Yaluk | D | Quantum Drive | 9.4 | 0.006758 | 1390.9 | 248 |
| 35 | RSI Apollo Triage | Yaluk | D | Quantum Drive | 9.4 | 0.006758 | 1390.9 | 248 |
| 36 | RSI Hermes | Yaluk | D | Quantum Drive | 9.4 | 0.006758 | 1390.9 | 248 |
| 37 | MISC Hull B | Huracan | B | Quantum Drive | 8.4 | 0.006104 | 1376.1 | 304 |
| 38 | Esperia Prowler Utility | SparkFire | C | Quantum Drive | 7.5 | 0.00545 | 1376.1 | 301 |
| 39 | Crusader Mercury Star Runner | Huracan | B | Quantum Drive | 8.1 | 0.006104 | 1327.0 | 304 |
| 40 | Drake Corsair | Huracan | B | Quantum Drive | 8.1 | 0.006104 | 1327.0 | 304 |
| 41 | Origin 400i | Huracan | B | Quantum Drive | 8.1 | 0.006104 | 1327.0 | 304 |
| 42 | Argo RAFT | SparkFire | C | Quantum Drive | 7.2 | 0.00545 | 1321.1 | 301 |
| 43 | Drake Cutlass Steel | SparkFire | C | Quantum Drive | 7.2 | 0.00545 | 1321.1 | 301 |
| 44 | MISC Starlancer MAX | SunFire | B | Quantum Drive | 8.6 | 0.00654 | 1315.0 | 331 |
| 45 | MISC Starlancer MAX | Bolon | C | Quantum Drive | 8.6 | 0.00654 | 1315.0 | 276 |
| 46 | MISC Starlancer TAC | SunFire | B | Quantum Drive | 8.6 | 0.00654 | 1315.0 | 331 |
| 47 | MISC Starlancer TAC | Bolon | C | Quantum Drive | 8.6 | 0.00654 | 1315.0 | 276 |
| 48 | Aegis Retaliator | SparkFire | C | Quantum Drive | 7 | 0.00545 | 1284.4 | 301 |
| 49 | Anvil Paladin | SparkFire ★ | C | Quantum Drive | 7 | 0.00545 | 1284.4 | 301 |
| 50 | MISC Hull B | SunFire | B | Quantum Drive | 8.4 | 0.00654 | 1284.4 | 331 |
| 51 | MISC Hull B | Bolon | C | Quantum Drive | 8.4 | 0.00654 | 1284.4 | 276 |
| 52 | RSI Constellation Mk IV Phoenix | SparkFire | C | Quantum Drive | 7 | 0.00545 | 1284.4 | 301 |
| 53 | MISC Starlancer MAX | Yaluk | D | Quantum Drive | 8.6 | 0.006758 | 1272.6 | 248 |
| 54 | MISC Starlancer TAC | Yaluk | D | Quantum Drive | 8.6 | 0.006758 | 1272.6 | 248 |
| 55 | Anvil Asgard | Huracan | B | Quantum Drive | 7.7 | 0.006104 | 1261.5 | 304 |
| 56 | Anvil Valkyrie | Huracan | B | Quantum Drive | 7.7 | 0.006104 | 1261.5 | 304 |
| 57 | RSI Constellation Mk IV Taurus | Huracan | B | Quantum Drive | 7.7 | 0.006104 | 1261.5 | 304 |
| 58 | MISC Hull B | Yaluk | D | Quantum Drive | 8.4 | 0.006758 | 1243.0 | 248 |
| 59 | Crusader Mercury Star Runner | SunFire | B | Quantum Drive | 8.1 | 0.00654 | 1238.5 | 331 |
| 60 | Crusader Mercury Star Runner | Bolon ★ | C | Quantum Drive | 8.1 | 0.00654 | 1238.5 | 276 |
| 61 | Drake Corsair | SunFire | B | Quantum Drive | 8.1 | 0.00654 | 1238.5 | 331 |
| 62 | Drake Corsair | Bolon | C | Quantum Drive | 8.1 | 0.00654 | 1238.5 | 276 |
| 63 | Origin 400i | SunFire | B | Quantum Drive | 8.1 | 0.00654 | 1238.5 | 331 |
| 64 | Origin 400i | Bolon | C | Quantum Drive | 8.1 | 0.00654 | 1238.5 | 276 |
| 65 | MISC Freelancer DUR | SparkFire | C | Quantum Drive | 6.7 | 0.00545 | 1229.4 | 301 |
| 66 | RSI Zeus Mk II ES | SparkFire | C | Quantum Drive | 6.7 | 0.00545 | 1229.4 | 301 |
| 67 | Esperia Prowler Utility | Huracan | B | Quantum Drive | 7.5 | 0.006104 | 1228.7 | 304 |
| 68 | Crusader Mercury Star Runner | Yaluk | D | Quantum Drive | 8.1 | 0.006758 | 1198.6 | 248 |
| 69 | Drake Corsair | Yaluk | D | Quantum Drive | 8.1 | 0.006758 | 1198.6 | 248 |
| 70 | Origin 400i | Yaluk | D | Quantum Drive | 8.1 | 0.006758 | 1198.6 | 248 |
| 71 | Argo RAFT | Huracan | B | Quantum Drive | 7.2 | 0.006104 | 1179.6 | 304 |
| 72 | Drake Cutlass Steel | Huracan | B | Quantum Drive | 7.2 | 0.006104 | 1179.6 | 304 |
| 73 | Origin 600i | Hemera | A | Quantum Drive | 9.9 | 0.008393 | 1179.6 | 326 |
| 74 | Origin 600i Touring | Hemera | A | Quantum Drive | 9.9 | 0.008393 | 1179.6 | 326 |
| 75 | Anvil Asgard | SunFire | B | Quantum Drive | 7.7 | 0.00654 | 1177.4 | 331 |
| 76 | Anvil Asgard | Bolon | C | Quantum Drive | 7.7 | 0.00654 | 1177.4 | 276 |
| 77 | Anvil Valkyrie | SunFire | B | Quantum Drive | 7.7 | 0.00654 | 1177.4 | 331 |
| 78 | Anvil Valkyrie | Bolon | C | Quantum Drive | 7.7 | 0.00654 | 1177.4 | 276 |
| 79 | RSI Constellation Mk IV Taurus | SunFire | B | Quantum Drive | 7.7 | 0.00654 | 1177.4 | 331 |
| 80 | RSI Constellation Mk IV Taurus | Bolon ★ | C | Quantum Drive | 7.7 | 0.00654 | 1177.4 | 276 |
| 81 | Argo MOLE | SparkFire | C | Quantum Drive | 6.4 | 0.00545 | 1174.3 | 301 |
| 82 | Argo MOTH | SparkFire | C | Quantum Drive | 6.4 | 0.00545 | 1174.3 | 301 |
| 83 | Argo SRV | SparkFire | C | Quantum Drive | 6.4 | 0.00545 | 1174.3 | 301 |
| 84 | MISC Freelancer MAX | SparkFire | C | Quantum Drive | 6.4 | 0.00545 | 1174.3 | 301 |
| 85 | RSI Zeus Mk II CL | SparkFire | C | Quantum Drive | 6.4 | 0.00545 | 1174.3 | 301 |
| 86 | Aegis Redeemer | SparkFire | C | Quantum Drive | 6.3 | 0.00545 | 1156.0 | 301 |
| 87 | Esperia Prowler Utility | SunFire | B | Quantum Drive | 7.5 | 0.00654 | 1146.8 | 331 |
| 88 | Esperia Prowler Utility | Bolon | C | Quantum Drive | 7.5 | 0.00654 | 1146.8 | 276 |
| 89 | Aegis Retaliator | Huracan | B | Quantum Drive | 7 | 0.006104 | 1146.8 | 304 |
| 90 | Anvil Paladin | Huracan | B | Quantum Drive | 7 | 0.006104 | 1146.8 | 304 |
| 91 | RSI Constellation Mk IV Phoenix | Huracan | B | Quantum Drive | 7 | 0.006104 | 1146.8 | 304 |
| 92 | Anvil Asgard | Yaluk | D | Quantum Drive | 7.7 | 0.006758 | 1139.4 | 248 |
| 93 | Anvil Valkyrie | Yaluk | D | Quantum Drive | 7.7 | 0.006758 | 1139.4 | 248 |
| 94 | RSI Constellation Mk IV Taurus | Yaluk | D | Quantum Drive | 7.7 | 0.006758 | 1139.4 | 248 |
| 95 | RSI Apollo Medivac | Hemera | A | Quantum Drive | 9.4 | 0.008393 | 1120.0 | 326 |
| 96 | RSI Apollo Triage | Hemera | A | Quantum Drive | 9.4 | 0.008393 | 1120.0 | 326 |
| 97 | RSI Hermes | Hemera | A | Quantum Drive | 9.4 | 0.008393 | 1120.0 | 326 |
| 98 | Esperia Prowler Utility | Yaluk | D | Quantum Drive | 7.5 | 0.006758 | 1109.8 | 248 |
| 99 | Argo RAFT | SunFire | B | Quantum Drive | 7.2 | 0.00654 | 1100.9 | 331 |
| 100 | Argo RAFT | Bolon ★ | C | Quantum Drive | 7.2 | 0.00654 | 1100.9 | 276 |
| 101 | Drake Cutlass Steel | SunFire | B | Quantum Drive | 7.2 | 0.00654 | 1100.9 | 331 |
| 102 | Drake Cutlass Steel | Bolon | C | Quantum Drive | 7.2 | 0.00654 | 1100.9 | 276 |
| 103 | MISC Freelancer DUR | Huracan | B | Quantum Drive | 6.7 | 0.006104 | 1097.6 | 304 |
| 104 | RSI Zeus Mk II ES | Huracan | B | Quantum Drive | 6.7 | 0.006104 | 1097.6 | 304 |
| 105 | Crusader A1 Spirit | SparkFire | C | Quantum Drive | 5.9 | 0.00545 | 1082.6 | 301 |
| 106 | Crusader Ares Star Fighter Inferno | SparkFire | C | Quantum Drive | 5.9 | 0.00545 | 1082.6 | 301 |
| 107 | Crusader Ares Star Fighter Ion | SparkFire | C | Quantum Drive | 5.9 | 0.00545 | 1082.6 | 301 |
| 108 | Crusader C1 Spirit | SparkFire | C | Quantum Drive | 5.9 | 0.00545 | 1082.6 | 301 |
| 109 | MISC Freelancer | SparkFire | C | Quantum Drive | 5.9 | 0.00545 | 1082.6 | 301 |
| 110 | MISC Freelancer MIS | SparkFire | C | Quantum Drive | 5.9 | 0.00545 | 1082.6 | 301 |
| 111 | Origin 600i | Aither | B | Quantum Drive | 9.9 | 0.009156 | 1081.3 | 276 |
| 112 | Origin 600i Touring | Aither | B | Quantum Drive | 9.9 | 0.009156 | 1081.3 | 276 |
| 113 | Aegis Retaliator | SunFire | B | Quantum Drive | 7 | 0.00654 | 1070.3 | 331 |
| 114 | Aegis Retaliator | Bolon | C | Quantum Drive | 7 | 0.00654 | 1070.3 | 276 |
| 115 | Anvil Paladin | SunFire | B | Quantum Drive | 7 | 0.00654 | 1070.3 | 331 |
| 116 | Anvil Paladin | Bolon | C | Quantum Drive | 7 | 0.00654 | 1070.3 | 276 |
| 117 | RSI Constellation Mk IV Phoenix | SunFire | B | Quantum Drive | 7 | 0.00654 | 1070.3 | 331 |
| 118 | RSI Constellation Mk IV Phoenix | Bolon ★ | C | Quantum Drive | 7 | 0.00654 | 1070.3 | 276 |
| 119 | Argo RAFT | Yaluk | D | Quantum Drive | 7.2 | 0.006758 | 1065.4 | 248 |
| 120 | Drake Cutlass Steel | Yaluk | D | Quantum Drive | 7.2 | 0.006758 | 1065.4 | 248 |
| 121 | Argo MOLE | Huracan ★ | B | Quantum Drive | 6.4 | 0.006104 | 1048.5 | 304 |
| 122 | Argo MOTH | Huracan ★ | B | Quantum Drive | 6.4 | 0.006104 | 1048.5 | 304 |
| 123 | Argo SRV | Huracan ★ | B | Quantum Drive | 6.4 | 0.006104 | 1048.5 | 304 |
| 124 | MISC Freelancer MAX | Huracan | B | Quantum Drive | 6.4 | 0.006104 | 1048.5 | 304 |
| 125 | RSI Zeus Mk II CL | Huracan | B | Quantum Drive | 6.4 | 0.006104 | 1048.5 | 304 |
| 126 | Aegis Retaliator | Yaluk | D | Quantum Drive | 7 | 0.006758 | 1035.8 | 248 |
| 127 | Anvil Paladin | Yaluk | D | Quantum Drive | 7 | 0.006758 | 1035.8 | 248 |
| 128 | RSI Constellation Mk IV Phoenix | Yaluk | D | Quantum Drive | 7 | 0.006758 | 1035.8 | 248 |
| 129 | Aegis Redeemer | Huracan | B | Quantum Drive | 6.3 | 0.006104 | 1032.1 | 304 |
| 130 | RSI Apollo Medivac | Aither | B | Quantum Drive | 9.4 | 0.009156 | 1026.6 | 276 |
| 131 | RSI Apollo Triage | Aither | B | Quantum Drive | 9.4 | 0.009156 | 1026.6 | 276 |
| 132 | RSI Hermes | Aither | B | Quantum Drive | 9.4 | 0.009156 | 1026.6 | 276 |
| 133 | MISC Starlancer MAX | Hemera | A | Quantum Drive | 8.6 | 0.008393 | 1024.7 | 326 |
| 134 | MISC Starlancer TAC | Hemera | A | Quantum Drive | 8.6 | 0.008393 | 1024.7 | 326 |
| 135 | MISC Freelancer DUR | SunFire | B | Quantum Drive | 6.7 | 0.00654 | 1024.5 | 331 |
| 136 | MISC Freelancer DUR | Bolon | C | Quantum Drive | 6.7 | 0.00654 | 1024.5 | 276 |
| 137 | RSI Zeus Mk II ES | SunFire | B | Quantum Drive | 6.7 | 0.00654 | 1024.5 | 331 |
| 138 | RSI Zeus Mk II ES | Bolon | C | Quantum Drive | 6.7 | 0.00654 | 1024.5 | 276 |
| 139 | Aegis Vanguard Harbinger | SparkFire | C | Quantum Drive | 5.5 | 0.00545 | 1009.2 | 301 |
| 140 | Aegis Vanguard Sentinel | SparkFire | C | Quantum Drive | 5.5 | 0.00545 | 1009.2 | 301 |
| 141 | Aegis Vanguard Warden | SparkFire | C | Quantum Drive | 5.5 | 0.00545 | 1009.2 | 301 |
| 142 | MISC Hull B | Hemera | A | Quantum Drive | 8.4 | 0.008393 | 1000.8 | 326 |
| 143 | MISC Freelancer DUR | Yaluk | D | Quantum Drive | 6.7 | 0.006758 | 991.4 | 248 |
| 144 | RSI Zeus Mk II ES | Yaluk | D | Quantum Drive | 6.7 | 0.006758 | 991.4 | 248 |
| 145 | Argo MOLE | SunFire | B | Quantum Drive | 6.4 | 0.00654 | 978.6 | 331 |
| 146 | Argo MOLE | Bolon | C | Quantum Drive | 6.4 | 0.00654 | 978.6 | 276 |
| 147 | Argo MOTH | SunFire | B | Quantum Drive | 6.4 | 0.00654 | 978.6 | 331 |
| 148 | Argo MOTH | Bolon | C | Quantum Drive | 6.4 | 0.00654 | 978.6 | 276 |
| 149 | Argo SRV | SunFire | B | Quantum Drive | 6.4 | 0.00654 | 978.6 | 331 |
| 150 | Argo SRV | Bolon | C | Quantum Drive | 6.4 | 0.00654 | 978.6 | 276 |
| 151 | MISC Freelancer MAX | SunFire | B | Quantum Drive | 6.4 | 0.00654 | 978.6 | 331 |
| 152 | MISC Freelancer MAX | Bolon | C | Quantum Drive | 6.4 | 0.00654 | 978.6 | 276 |
| 153 | RSI Zeus Mk II CL | SunFire | B | Quantum Drive | 6.4 | 0.00654 | 978.6 | 331 |
| 154 | RSI Zeus Mk II CL | Bolon | C | Quantum Drive | 6.4 | 0.00654 | 978.6 | 276 |
| 155 | Origin 600i | Khaos | C | Quantum Drive | 9.9 | 0.010137 | 976.6 | 251 |
| 156 | Origin 600i Touring | Khaos | C | Quantum Drive | 9.9 | 0.010137 | 976.6 | 251 |
| 157 | Crusader A1 Spirit | Huracan | B | Quantum Drive | 5.9 | 0.006104 | 966.6 | 304 |
| 158 | Crusader Ares Star Fighter Inferno | Huracan | B | Quantum Drive | 5.9 | 0.006104 | 966.6 | 304 |
| 159 | Crusader Ares Star Fighter Ion | Huracan | B | Quantum Drive | 5.9 | 0.006104 | 966.6 | 304 |
| 160 | Crusader C1 Spirit | Huracan | B | Quantum Drive | 5.9 | 0.006104 | 966.6 | 304 |
| 161 | MISC Freelancer | Huracan | B | Quantum Drive | 5.9 | 0.006104 | 966.6 | 304 |
| 162 | MISC Freelancer MIS | Huracan | B | Quantum Drive | 5.9 | 0.006104 | 966.6 | 304 |
| 163 | Crusader Mercury Star Runner | Hemera | A | Quantum Drive | 8.1 | 0.008393 | 965.1 | 326 |
| 164 | Drake Corsair | Hemera | A | Quantum Drive | 8.1 | 0.008393 | 965.1 | 326 |
| 165 | Origin 400i | Hemera | A | Quantum Drive | 8.1 | 0.008393 | 965.1 | 326 |
| 166 | Aegis Redeemer | SunFire | B | Quantum Drive | 6.3 | 0.00654 | 963.3 | 331 |
| 167 | Aegis Redeemer | Bolon | C | Quantum Drive | 6.3 | 0.00654 | 963.3 | 276 |
| 168 | Origin 600i | Sojourn | B | Quantum Drive | 9.9 | 0.010355 | 956.1 | 262 |
| 169 | Origin 600i Touring | Sojourn | B | Quantum Drive | 9.9 | 0.010355 | 956.1 | 262 |
| 170 | Argo MOLE | Yaluk | D | Quantum Drive | 6.4 | 0.006758 | 947.0 | 248 |
| 171 | Argo MOTH | Yaluk | D | Quantum Drive | 6.4 | 0.006758 | 947.0 | 248 |
| 172 | Argo SRV | Yaluk | D | Quantum Drive | 6.4 | 0.006758 | 947.0 | 248 |
| 173 | MISC Freelancer MAX | Yaluk | D | Quantum Drive | 6.4 | 0.006758 | 947.0 | 248 |
| 174 | RSI Zeus Mk II CL | Yaluk | D | Quantum Drive | 6.4 | 0.006758 | 947.0 | 248 |
| 175 | MISC Starlancer MAX | Aither | B | Quantum Drive | 8.6 | 0.009156 | 939.3 | 276 |
| 176 | MISC Starlancer TAC | Aither | B | Quantum Drive | 8.6 | 0.009156 | 939.3 | 276 |
| 177 | Aegis Vanguard Hoplite | SparkFire | C | Quantum Drive | 5.1 | 0.00545 | 935.8 | 301 |
| 178 | Aegis Redeemer | Yaluk | D | Quantum Drive | 6.3 | 0.006758 | 932.2 | 248 |
| 179 | RSI Apollo Medivac | Khaos | C | Quantum Drive | 9.4 | 0.010137 | 927.3 | 251 |
| 180 | RSI Apollo Triage | Khaos | C | Quantum Drive | 9.4 | 0.010137 | 927.3 | 251 |
| 181 | RSI Hermes | Khaos | C | Quantum Drive | 9.4 | 0.010137 | 927.3 | 251 |
| 182 | Anvil Asgard | Hemera | A | Quantum Drive | 7.7 | 0.008393 | 917.4 | 326 |
| 183 | Anvil Valkyrie | Hemera | A | Quantum Drive | 7.7 | 0.008393 | 917.4 | 326 |
| 184 | MISC Hull B | Aither | B | Quantum Drive | 8.4 | 0.009156 | 917.4 | 276 |
| 185 | RSI Constellation Mk IV Taurus | Hemera | A | Quantum Drive | 7.7 | 0.008393 | 917.4 | 326 |
| 186 | Origin 600i | Odyssey ★ | C | Quantum Drive | 9.9 | 0.0109 | 908.3 | 238 |
| 187 | Origin 600i Touring | Odyssey ★ | C | Quantum Drive | 9.9 | 0.0109 | 908.3 | 238 |
| 188 | RSI Apollo Medivac | Sojourn | B | Quantum Drive | 9.4 | 0.010355 | 907.8 | 262 |
| 189 | RSI Apollo Triage | Sojourn | B | Quantum Drive | 9.4 | 0.010355 | 907.8 | 262 |
| 190 | RSI Hermes | Sojourn | B | Quantum Drive | 9.4 | 0.010355 | 907.8 | 262 |
| 191 | Crusader A1 Spirit | SunFire | B | Quantum Drive | 5.9 | 0.00654 | 902.1 | 331 |
| 192 | Crusader A1 Spirit | Bolon | C | Quantum Drive | 5.9 | 0.00654 | 902.1 | 276 |
| 193 | Crusader Ares Star Fighter Inferno | SunFire | B | Quantum Drive | 5.9 | 0.00654 | 902.1 | 331 |
| 194 | Crusader Ares Star Fighter Inferno | Bolon | C | Quantum Drive | 5.9 | 0.00654 | 902.1 | 276 |
| 195 | Crusader Ares Star Fighter Ion | SunFire | B | Quantum Drive | 5.9 | 0.00654 | 902.1 | 331 |
| 196 | Crusader Ares Star Fighter Ion | Bolon | C | Quantum Drive | 5.9 | 0.00654 | 902.1 | 276 |
| 197 | Crusader C1 Spirit | SunFire | B | Quantum Drive | 5.9 | 0.00654 | 902.1 | 331 |
| 198 | Crusader C1 Spirit | Bolon | C | Quantum Drive | 5.9 | 0.00654 | 902.1 | 276 |
| 199 | MISC Freelancer | SunFire | B | Quantum Drive | 5.9 | 0.00654 | 902.1 | 331 |
| 200 | MISC Freelancer | Bolon | C | Quantum Drive | 5.9 | 0.00654 | 902.1 | 276 |
| 201 | MISC Freelancer MIS | SunFire | B | Quantum Drive | 5.9 | 0.00654 | 902.1 | 331 |
| 202 | MISC Freelancer MIS | Bolon | C | Quantum Drive | 5.9 | 0.00654 | 902.1 | 276 |
| 203 | Aegis Vanguard Harbinger | Huracan | B | Quantum Drive | 5.5 | 0.006104 | 901.0 | 304 |
| 204 | Aegis Vanguard Sentinel | Huracan | B | Quantum Drive | 5.5 | 0.006104 | 901.0 | 304 |
| 205 | Aegis Vanguard Warden | Huracan | B | Quantum Drive | 5.5 | 0.006104 | 901.0 | 304 |
| 206 | Esperia Prowler Utility | Hemera | A | Quantum Drive | 7.5 | 0.008393 | 893.6 | 326 |
| 207 | Crusader Mercury Star Runner | Aither | B | Quantum Drive | 8.1 | 0.009156 | 884.7 | 276 |
| 208 | Drake Corsair | Aither | B | Quantum Drive | 8.1 | 0.009156 | 884.7 | 276 |
| 209 | Origin 400i | Aither | B | Quantum Drive | 8.1 | 0.009156 | 884.7 | 276 |
| 210 | Origin 600i | Cascade | D | Quantum Drive | 9.9 | 0.011227 | 881.8 | 237 |
| 211 | Origin 600i | Quest | D | Quantum Drive | 9.9 | 0.011227 | 881.8 | 214 |
| 212 | Origin 600i Touring | Cascade | D | Quantum Drive | 9.9 | 0.011227 | 881.8 | 237 |
| 213 | Origin 600i Touring | Quest | D | Quantum Drive | 9.9 | 0.011227 | 881.8 | 214 |
| 214 | Crusader A1 Spirit | Yaluk | D | Quantum Drive | 5.9 | 0.006758 | 873.0 | 248 |
| 215 | Crusader Ares Star Fighter Inferno | Yaluk | D | Quantum Drive | 5.9 | 0.006758 | 873.0 | 248 |
| 216 | Crusader Ares Star Fighter Ion | Yaluk | D | Quantum Drive | 5.9 | 0.006758 | 873.0 | 248 |
| 217 | Crusader C1 Spirit | Yaluk | D | Quantum Drive | 5.9 | 0.006758 | 873.0 | 248 |
| 218 | MISC Freelancer | Yaluk | D | Quantum Drive | 5.9 | 0.006758 | 873.0 | 248 |
| 219 | MISC Freelancer MIS | Yaluk | D | Quantum Drive | 5.9 | 0.006758 | 873.0 | 248 |
| 220 | RSI Apollo Medivac | Odyssey ★ | C | Quantum Drive | 9.4 | 0.0109 | 862.4 | 238 |
| 221 | RSI Apollo Triage | Odyssey ★ | C | Quantum Drive | 9.4 | 0.0109 | 862.4 | 238 |
| 222 | RSI Hermes | Odyssey ★ | C | Quantum Drive | 9.4 | 0.0109 | 862.4 | 238 |
| 223 | Argo RAFT | Hemera | A | Quantum Drive | 7.2 | 0.008393 | 857.9 | 326 |
| 224 | Drake Cutlass Steel | Hemera | A | Quantum Drive | 7.2 | 0.008393 | 857.9 | 326 |
| 225 | MISC Starlancer MAX | Khaos | C | Quantum Drive | 8.6 | 0.010137 | 848.4 | 251 |
| 226 | MISC Starlancer TAC | Khaos | C | Quantum Drive | 8.6 | 0.010137 | 848.4 | 251 |
| 227 | Drake Cutlass Black | SparkFire | C | Quantum Drive | 4.6 | 0.00545 | 844.0 | 301 |
| 228 | Drake Cutlass Blue | SparkFire | C | Quantum Drive | 4.6 | 0.00545 | 844.0 | 301 |
| 229 | Drake Cutlass Red | SparkFire | C | Quantum Drive | 4.6 | 0.00545 | 844.0 | 301 |
| 230 | Esperia Stinger | SparkFire | C | Quantum Drive | 4.6 | 0.00545 | 844.0 | 301 |
| 231 | Mirai Guardian | SparkFire | C | Quantum Drive | 4.6 | 0.00545 | 844.0 | 301 |
| 232 | Mirai Guardian MX | SparkFire | C | Quantum Drive | 4.6 | 0.00545 | 844.0 | 301 |
| 233 | Origin M80 | SparkFire | C | Quantum Drive | 4.6 | 0.00545 | 844.0 | 301 |
| 234 | Anvil Asgard | Aither | B | Quantum Drive | 7.7 | 0.009156 | 841.0 | 276 |
| 235 | Anvil Valkyrie | Aither | B | Quantum Drive | 7.7 | 0.009156 | 841.0 | 276 |
| 236 | RSI Constellation Mk IV Taurus | Aither | B | Quantum Drive | 7.7 | 0.009156 | 841.0 | 276 |
| 237 | Aegis Vanguard Harbinger | SunFire | B | Quantum Drive | 5.5 | 0.00654 | 841.0 | 331 |
| 238 | Aegis Vanguard Harbinger | Bolon | C | Quantum Drive | 5.5 | 0.00654 | 841.0 | 276 |
| 239 | Aegis Vanguard Sentinel | SunFire | B | Quantum Drive | 5.5 | 0.00654 | 841.0 | 331 |
| 240 | Aegis Vanguard Sentinel | Bolon | C | Quantum Drive | 5.5 | 0.00654 | 841.0 | 276 |
| 241 | Aegis Vanguard Warden | SunFire | B | Quantum Drive | 5.5 | 0.00654 | 841.0 | 331 |
| 242 | Aegis Vanguard Warden | Bolon | C | Quantum Drive | 5.5 | 0.00654 | 841.0 | 276 |
| 243 | RSI Apollo Medivac | Cascade | D | Quantum Drive | 9.4 | 0.011227 | 837.3 | 237 |
| 244 | RSI Apollo Medivac | Quest | D | Quantum Drive | 9.4 | 0.011227 | 837.3 | 214 |
| 245 | RSI Apollo Triage | Cascade | D | Quantum Drive | 9.4 | 0.011227 | 837.3 | 237 |
| 246 | RSI Apollo Triage | Quest | D | Quantum Drive | 9.4 | 0.011227 | 837.3 | 214 |
| 247 | RSI Hermes | Cascade | D | Quantum Drive | 9.4 | 0.011227 | 837.3 | 237 |
| 248 | RSI Hermes | Quest | D | Quantum Drive | 9.4 | 0.011227 | 837.3 | 214 |
| 249 | Aegis Vanguard Hoplite | Huracan | B | Quantum Drive | 5.1 | 0.006104 | 835.5 | 304 |
| 250 | Aegis Retaliator | Hemera | A | Quantum Drive | 7 | 0.008393 | 834.0 | 326 |
| 251 | Anvil Paladin | Hemera | A | Quantum Drive | 7 | 0.008393 | 834.0 | 326 |
| 252 | RSI Constellation Mk IV Phoenix | Hemera | A | Quantum Drive | 7 | 0.008393 | 834.0 | 326 |
| 253 | Origin 600i | Torrent | C | Quantum Drive | 9.9 | 0.011881 | 833.3 | 263 |
| 254 | Origin 600i Touring | Torrent | C | Quantum Drive | 9.9 | 0.011881 | 833.3 | 263 |
| 255 | MISC Starlancer MAX | Sojourn | B | Quantum Drive | 8.6 | 0.010355 | 830.5 | 262 |
| 256 | MISC Starlancer TAC | Sojourn | B | Quantum Drive | 8.6 | 0.010355 | 830.5 | 262 |
| 257 | MISC Hull B | Khaos | C | Quantum Drive | 8.4 | 0.010137 | 828.6 | 251 |
| 258 | Esperia Prowler Utility | Aither | B | Quantum Drive | 7.5 | 0.009156 | 819.1 | 276 |
| 259 | Aegis Vanguard Harbinger | Yaluk | D | Quantum Drive | 5.5 | 0.006758 | 813.9 | 248 |
| 260 | Aegis Vanguard Sentinel | Yaluk | D | Quantum Drive | 5.5 | 0.006758 | 813.9 | 248 |
| 261 | Aegis Vanguard Warden | Yaluk | D | Quantum Drive | 5.5 | 0.006758 | 813.9 | 248 |
| 262 | MISC Hull B | Sojourn | B | Quantum Drive | 8.4 | 0.010355 | 811.2 | 262 |
| 263 | Crusader Mercury Star Runner | Khaos | C | Quantum Drive | 8.1 | 0.010137 | 799.1 | 251 |
| 264 | Drake Corsair | Khaos | C | Quantum Drive | 8.1 | 0.010137 | 799.1 | 251 |
| 265 | Origin 400i | Khaos | C | Quantum Drive | 8.1 | 0.010137 | 799.1 | 251 |
| 266 | MISC Freelancer DUR | Hemera | A | Quantum Drive | 6.7 | 0.008393 | 798.3 | 326 |
| 267 | RSI Zeus Mk II ES | Hemera | A | Quantum Drive | 6.7 | 0.008393 | 798.3 | 326 |
| 268 | RSI Apollo Medivac | Torrent | C | Quantum Drive | 9.4 | 0.011881 | 791.2 | 263 |
| 269 | RSI Apollo Triage | Torrent | C | Quantum Drive | 9.4 | 0.011881 | 791.2 | 263 |
| 270 | RSI Hermes | Torrent | C | Quantum Drive | 9.4 | 0.011881 | 791.2 | 263 |
| 271 | MISC Starlancer MAX | Odyssey | C | Quantum Drive | 8.6 | 0.0109 | 789.0 | 238 |
| 272 | MISC Starlancer TAC | Odyssey | C | Quantum Drive | 8.6 | 0.0109 | 789.0 | 238 |
| 273 | Argo RAFT | Aither | B | Quantum Drive | 7.2 | 0.009156 | 786.4 | 276 |
| 274 | Drake Cutlass Steel | Aither | B | Quantum Drive | 7.2 | 0.009156 | 786.4 | 276 |
| 275 | Origin 600i | Flash | B | Quantum Drive | 9.9 | 0.012644 | 783.0 | 290 |
| 276 | Origin 600i Touring | Flash | B | Quantum Drive | 9.9 | 0.012644 | 783.0 | 290 |
| 277 | Crusader Mercury Star Runner | Sojourn | B | Quantum Drive | 8.1 | 0.010355 | 782.2 | 262 |
| 278 | Drake Corsair | Sojourn | B | Quantum Drive | 8.1 | 0.010355 | 782.2 | 262 |
| 279 | Origin 400i | Sojourn | B | Quantum Drive | 8.1 | 0.010355 | 782.2 | 262 |
| 280 | Aegis Vanguard Hoplite | SunFire | B | Quantum Drive | 5.1 | 0.00654 | 779.8 | 331 |
| 281 | Aegis Vanguard Hoplite | Bolon | C | Quantum Drive | 5.1 | 0.00654 | 779.8 | 276 |
| 282 | MISC Hull B | Odyssey | C | Quantum Drive | 8.4 | 0.0109 | 770.6 | 238 |
| 283 | MISC Starlancer MAX | Cascade | D | Quantum Drive | 8.6 | 0.011227 | 766.0 | 237 |
| 284 | MISC Starlancer MAX | Quest | D | Quantum Drive | 8.6 | 0.011227 | 766.0 | 214 |
| 285 | MISC Starlancer TAC | Cascade | D | Quantum Drive | 8.6 | 0.011227 | 766.0 | 237 |
| 286 | MISC Starlancer TAC | Quest | D | Quantum Drive | 8.6 | 0.011227 | 766.0 | 214 |
| 287 | Aegis Retaliator | Aither | B | Quantum Drive | 7 | 0.009156 | 764.5 | 276 |
| 288 | Anvil Paladin | Aither | B | Quantum Drive | 7 | 0.009156 | 764.5 | 276 |
| 289 | RSI Constellation Mk IV Phoenix | Aither | B | Quantum Drive | 7 | 0.009156 | 764.5 | 276 |
| 290 | Argo MOLE | Hemera | A | Quantum Drive | 6.4 | 0.008393 | 762.5 | 326 |
| 291 | Argo MOTH | Hemera | A | Quantum Drive | 6.4 | 0.008393 | 762.5 | 326 |
| 292 | Argo SRV | Hemera | A | Quantum Drive | 6.4 | 0.008393 | 762.5 | 326 |
| 293 | MISC Freelancer MAX | Hemera | A | Quantum Drive | 6.4 | 0.008393 | 762.5 | 326 |
| 294 | RSI Zeus Mk II CL | Hemera | A | Quantum Drive | 6.4 | 0.008393 | 762.5 | 326 |
| 295 | Anvil Asgard | Khaos | C | Quantum Drive | 7.7 | 0.010137 | 759.6 | 251 |
| 296 | Anvil Valkyrie | Khaos | C | Quantum Drive | 7.7 | 0.010137 | 759.6 | 251 |
| 297 | RSI Constellation Mk IV Taurus | Khaos | C | Quantum Drive | 7.7 | 0.010137 | 759.6 | 251 |
| 298 | Aegis Vanguard Hoplite | Yaluk | D | Quantum Drive | 5.1 | 0.006758 | 754.7 | 248 |
| 299 | Drake Cutlass Black | Huracan | B | Quantum Drive | 4.6 | 0.006104 | 753.6 | 304 |
| 300 | Drake Cutlass Blue | Huracan | B | Quantum Drive | 4.6 | 0.006104 | 753.6 | 304 |
| 301 | Drake Cutlass Red | Huracan | B | Quantum Drive | 4.6 | 0.006104 | 753.6 | 304 |
| 302 | Esperia Stinger | Huracan | B | Quantum Drive | 4.6 | 0.006104 | 753.6 | 304 |
| 303 | Mirai Guardian | Huracan | B | Quantum Drive | 4.6 | 0.006104 | 753.6 | 304 |
| 304 | Mirai Guardian MX | Huracan | B | Quantum Drive | 4.6 | 0.006104 | 753.6 | 304 |
| 305 | Origin M80 | Huracan | B | Quantum Drive | 4.6 | 0.006104 | 753.6 | 304 |
| 306 | Grey's Shiv | SparkFire | C | Quantum Drive | 4.1 | 0.00545 | 752.3 | 301 |
| 307 | Aegis Redeemer | Hemera | A | Quantum Drive | 6.3 | 0.008393 | 750.6 | 326 |
| 308 | MISC Hull B | Cascade | D | Quantum Drive | 8.4 | 0.011227 | 748.2 | 237 |
| 309 | MISC Hull B | Quest | D | Quantum Drive | 8.4 | 0.011227 | 748.2 | 214 |
| 310 | Anvil Asgard | Sojourn | B | Quantum Drive | 7.7 | 0.010355 | 743.6 | 262 |
| 311 | Anvil Valkyrie | Sojourn | B | Quantum Drive | 7.7 | 0.010355 | 743.6 | 262 |
| 312 | RSI Constellation Mk IV Taurus | Sojourn | B | Quantum Drive | 7.7 | 0.010355 | 743.6 | 262 |
| 313 | RSI Apollo Medivac | Flash | B | Quantum Drive | 9.4 | 0.012644 | 743.4 | 290 |
| 314 | RSI Apollo Triage | Flash | B | Quantum Drive | 9.4 | 0.012644 | 743.4 | 290 |
| 315 | RSI Hermes | Flash | B | Quantum Drive | 9.4 | 0.012644 | 743.4 | 290 |
| 316 | Crusader Mercury Star Runner | Odyssey | C | Quantum Drive | 8.1 | 0.0109 | 743.1 | 238 |
| 317 | Drake Corsair | Odyssey | C | Quantum Drive | 8.1 | 0.0109 | 743.1 | 238 |
| 318 | Origin 400i | Odyssey | C | Quantum Drive | 8.1 | 0.0109 | 743.1 | 238 |
| 319 | Esperia Prowler Utility | Khaos | C | Quantum Drive | 7.5 | 0.010137 | 739.9 | 251 |
| 320 | MISC Freelancer DUR | Aither | B | Quantum Drive | 6.7 | 0.009156 | 731.8 | 276 |
| 321 | RSI Zeus Mk II ES | Aither | B | Quantum Drive | 6.7 | 0.009156 | 731.8 | 276 |
| 322 | Esperia Prowler Utility | Sojourn | B | Quantum Drive | 7.5 | 0.010355 | 724.3 | 262 |
| 323 | MISC Starlancer MAX | Torrent | C | Quantum Drive | 8.6 | 0.011881 | 723.8 | 263 |
| 324 | MISC Starlancer TAC | Torrent | C | Quantum Drive | 8.6 | 0.011881 | 723.8 | 263 |
| 325 | Crusader Mercury Star Runner | Cascade | D | Quantum Drive | 8.1 | 0.011227 | 721.5 | 237 |
| 326 | Crusader Mercury Star Runner | Quest | D | Quantum Drive | 8.1 | 0.011227 | 721.5 | 214 |
| 327 | Drake Corsair | Cascade | D | Quantum Drive | 8.1 | 0.011227 | 721.5 | 237 |
| 328 | Drake Corsair | Quest | D | Quantum Drive | 8.1 | 0.011227 | 721.5 | 214 |
| 329 | Origin 400i | Cascade | D | Quantum Drive | 8.1 | 0.011227 | 721.5 | 237 |
| 330 | Origin 400i | Quest | D | Quantum Drive | 8.1 | 0.011227 | 721.5 | 214 |
| 331 | Argo RAFT | Khaos | C | Quantum Drive | 7.2 | 0.010137 | 710.3 | 251 |
| 332 | Drake Cutlass Steel | Khaos | C | Quantum Drive | 7.2 | 0.010137 | 710.3 | 251 |
| 333 | MISC Hull B | Torrent | C | Quantum Drive | 8.4 | 0.011881 | 707.0 | 263 |
| 334 | Anvil Asgard | Odyssey ★ | C | Quantum Drive | 7.7 | 0.0109 | 706.4 | 238 |
| 335 | Anvil Valkyrie | Odyssey ★ | C | Quantum Drive | 7.7 | 0.0109 | 706.4 | 238 |
| 336 | RSI Constellation Mk IV Taurus | Odyssey | C | Quantum Drive | 7.7 | 0.0109 | 706.4 | 238 |
| 337 | Drake Cutlass Black | SunFire | B | Quantum Drive | 4.6 | 0.00654 | 703.4 | 331 |
| 338 | Drake Cutlass Black | Bolon | C | Quantum Drive | 4.6 | 0.00654 | 703.4 | 276 |
| 339 | Drake Cutlass Blue | SunFire | B | Quantum Drive | 4.6 | 0.00654 | 703.4 | 331 |
| 340 | Drake Cutlass Blue | Bolon ★ | C | Quantum Drive | 4.6 | 0.00654 | 703.4 | 276 |
| 341 | Drake Cutlass Red | SunFire | B | Quantum Drive | 4.6 | 0.00654 | 703.4 | 331 |
| 342 | Drake Cutlass Red | Bolon ★ | C | Quantum Drive | 4.6 | 0.00654 | 703.4 | 276 |
| 343 | Esperia Stinger | SunFire | B | Quantum Drive | 4.6 | 0.00654 | 703.4 | 331 |
| 344 | Esperia Stinger | Bolon ★ | C | Quantum Drive | 4.6 | 0.00654 | 703.4 | 276 |
| 345 | Mirai Guardian | SunFire | B | Quantum Drive | 4.6 | 0.00654 | 703.4 | 331 |
| 346 | Mirai Guardian | Bolon | C | Quantum Drive | 4.6 | 0.00654 | 703.4 | 276 |
| 347 | Mirai Guardian MX | SunFire | B | Quantum Drive | 4.6 | 0.00654 | 703.4 | 331 |
| 348 | Mirai Guardian MX | Bolon | C | Quantum Drive | 4.6 | 0.00654 | 703.4 | 276 |
| 349 | Origin M80 | SunFire | B | Quantum Drive | 4.6 | 0.00654 | 703.4 | 331 |
| 350 | Origin M80 | Bolon | C | Quantum Drive | 4.6 | 0.00654 | 703.4 | 276 |
| 351 | Crusader A1 Spirit | Hemera | A | Quantum Drive | 5.9 | 0.008393 | 703.0 | 326 |
| 352 | Crusader Ares Star Fighter Inferno | Hemera | A | Quantum Drive | 5.9 | 0.008393 | 703.0 | 326 |
| 353 | Crusader Ares Star Fighter Ion | Hemera | A | Quantum Drive | 5.9 | 0.008393 | 703.0 | 326 |
| 354 | Crusader C1 Spirit | Hemera | A | Quantum Drive | 5.9 | 0.008393 | 703.0 | 326 |
| 355 | MISC Freelancer | Hemera | A | Quantum Drive | 5.9 | 0.008393 | 703.0 | 326 |
| 356 | MISC Freelancer MIS | Hemera | A | Quantum Drive | 5.9 | 0.008393 | 703.0 | 326 |
| 357 | Argo MOLE | Aither | B | Quantum Drive | 6.4 | 0.009156 | 699.0 | 276 |
| 358 | Argo MOTH | Aither | B | Quantum Drive | 6.4 | 0.009156 | 699.0 | 276 |
| 359 | Argo SRV | Aither | B | Quantum Drive | 6.4 | 0.009156 | 699.0 | 276 |
| 360 | MISC Freelancer MAX | Aither | B | Quantum Drive | 6.4 | 0.009156 | 699.0 | 276 |
| 361 | RSI Zeus Mk II CL | Aither | B | Quantum Drive | 6.4 | 0.009156 | 699.0 | 276 |
| 362 | Argo RAFT | Sojourn | B | Quantum Drive | 7.2 | 0.010355 | 695.3 | 262 |
| 363 | Drake Cutlass Steel | Sojourn | B | Quantum Drive | 7.2 | 0.010355 | 695.3 | 262 |
| 364 | Aegis Retaliator | Khaos | C | Quantum Drive | 7 | 0.010137 | 690.5 | 251 |
| 365 | Anvil Paladin | Khaos | C | Quantum Drive | 7 | 0.010137 | 690.5 | 251 |
| 366 | RSI Constellation Mk IV Phoenix | Khaos | C | Quantum Drive | 7 | 0.010137 | 690.5 | 251 |
| 367 | Aegis Redeemer | Aither | B | Quantum Drive | 6.3 | 0.009156 | 688.1 | 276 |
| 368 | Esperia Prowler Utility | Odyssey | C | Quantum Drive | 7.5 | 0.0109 | 688.1 | 238 |
| 369 | Anvil Asgard | Cascade | D | Quantum Drive | 7.7 | 0.011227 | 685.8 | 237 |
| 370 | Anvil Asgard | Quest | D | Quantum Drive | 7.7 | 0.011227 | 685.8 | 214 |
| 371 | Anvil Valkyrie | Cascade | D | Quantum Drive | 7.7 | 0.011227 | 685.8 | 237 |
| 372 | Anvil Valkyrie | Quest | D | Quantum Drive | 7.7 | 0.011227 | 685.8 | 214 |
| 373 | RSI Constellation Mk IV Taurus | Cascade | D | Quantum Drive | 7.7 | 0.011227 | 685.8 | 237 |
| 374 | RSI Constellation Mk IV Taurus | Quest | D | Quantum Drive | 7.7 | 0.011227 | 685.8 | 214 |
| 375 | Crusader Mercury Star Runner | Torrent | C | Quantum Drive | 8.1 | 0.011881 | 681.8 | 263 |
| 376 | Drake Corsair | Torrent ★ | C | Quantum Drive | 8.1 | 0.011881 | 681.8 | 263 |
| 377 | Origin 400i | Torrent ★ | C | Quantum Drive | 8.1 | 0.011881 | 681.8 | 263 |
| 378 | Drake Cutlass Black | Yaluk | D | Quantum Drive | 4.6 | 0.006758 | 680.7 | 248 |
| 379 | Drake Cutlass Blue | Yaluk | D | Quantum Drive | 4.6 | 0.006758 | 680.7 | 248 |
| 380 | Drake Cutlass Red | Yaluk | D | Quantum Drive | 4.6 | 0.006758 | 680.7 | 248 |
| 381 | Esperia Stinger | Yaluk | D | Quantum Drive | 4.6 | 0.006758 | 680.7 | 248 |
| 382 | Mirai Guardian | Yaluk | D | Quantum Drive | 4.6 | 0.006758 | 680.7 | 248 |
| 383 | Mirai Guardian MX | Yaluk | D | Quantum Drive | 4.6 | 0.006758 | 680.7 | 248 |
| 384 | Origin M80 | Yaluk | D | Quantum Drive | 4.6 | 0.006758 | 680.7 | 248 |
| 385 | MISC Starlancer MAX | Flash | B | Quantum Drive | 8.6 | 0.012644 | 680.2 | 290 |
| 386 | MISC Starlancer TAC | Flash | B | Quantum Drive | 8.6 | 0.012644 | 680.2 | 290 |
| 387 | Aegis Retaliator | Sojourn | B | Quantum Drive | 7 | 0.010355 | 676.0 | 262 |
| 388 | Anvil Paladin | Sojourn | B | Quantum Drive | 7 | 0.010355 | 676.0 | 262 |
| 389 | RSI Constellation Mk IV Phoenix | Sojourn | B | Quantum Drive | 7 | 0.010355 | 676.0 | 262 |
| 390 | Grey's Shiv | Huracan | B | Quantum Drive | 4.1 | 0.006104 | 671.7 | 304 |
| 391 | Esperia Prowler Utility | Cascade | D | Quantum Drive | 7.5 | 0.011227 | 668.0 | 237 |
| 392 | Esperia Prowler Utility | Quest | D | Quantum Drive | 7.5 | 0.011227 | 668.0 | 214 |
| 393 | MISC Hull B | Flash | B | Quantum Drive | 8.4 | 0.012644 | 664.3 | 290 |
| 394 | MISC Freelancer DUR | Khaos | C | Quantum Drive | 6.7 | 0.010137 | 660.9 | 251 |
| 395 | RSI Zeus Mk II ES | Khaos ★ | C | Quantum Drive | 6.7 | 0.010137 | 660.9 | 251 |
| 396 | Argo RAFT | Odyssey | C | Quantum Drive | 7.2 | 0.0109 | 660.6 | 238 |
| 397 | Drake Cutlass Steel | Odyssey | C | Quantum Drive | 7.2 | 0.0109 | 660.6 | 238 |
| 398 | Aegis Vanguard Harbinger | Hemera | A | Quantum Drive | 5.5 | 0.008393 | 655.3 | 326 |
| 399 | Aegis Vanguard Sentinel | Hemera | A | Quantum Drive | 5.5 | 0.008393 | 655.3 | 326 |
| 400 | Aegis Vanguard Warden | Hemera | A | Quantum Drive | 5.5 | 0.008393 | 655.3 | 326 |
| 401 | Anvil Asgard | Torrent | C | Quantum Drive | 7.7 | 0.011881 | 648.1 | 263 |
| 402 | Anvil Valkyrie | Torrent | C | Quantum Drive | 7.7 | 0.011881 | 648.1 | 263 |
| 403 | RSI Constellation Mk IV Taurus | Torrent | C | Quantum Drive | 7.7 | 0.011881 | 648.1 | 263 |
| 404 | MISC Freelancer DUR | Sojourn | B | Quantum Drive | 6.7 | 0.010355 | 647.0 | 262 |
| 405 | RSI Zeus Mk II ES | Sojourn | B | Quantum Drive | 6.7 | 0.010355 | 647.0 | 262 |
| 406 | Crusader A1 Spirit | Aither | B | Quantum Drive | 5.9 | 0.009156 | 644.4 | 276 |
| 407 | Crusader Ares Star Fighter Inferno | Aither | B | Quantum Drive | 5.9 | 0.009156 | 644.4 | 276 |
| 408 | Crusader Ares Star Fighter Ion | Aither | B | Quantum Drive | 5.9 | 0.009156 | 644.4 | 276 |
| 409 | Crusader C1 Spirit | Aither | B | Quantum Drive | 5.9 | 0.009156 | 644.4 | 276 |
| 410 | MISC Freelancer | Aither | B | Quantum Drive | 5.9 | 0.009156 | 644.4 | 276 |
| 411 | MISC Freelancer MIS | Aither | B | Quantum Drive | 5.9 | 0.009156 | 644.4 | 276 |
| 412 | Aegis Retaliator | Odyssey | C | Quantum Drive | 7 | 0.0109 | 642.2 | 238 |
| 413 | Anvil Paladin | Odyssey | C | Quantum Drive | 7 | 0.0109 | 642.2 | 238 |
| 414 | RSI Constellation Mk IV Phoenix | Odyssey | C | Quantum Drive | 7 | 0.0109 | 642.2 | 238 |
| 415 | Argo RAFT | Cascade | D | Quantum Drive | 7.2 | 0.011227 | 641.3 | 237 |
| 416 | Argo RAFT | Quest | D | Quantum Drive | 7.2 | 0.011227 | 641.3 | 214 |
| 417 | Drake Cutlass Steel | Cascade | D | Quantum Drive | 7.2 | 0.011227 | 641.3 | 237 |
| 418 | Drake Cutlass Steel | Quest | D | Quantum Drive | 7.2 | 0.011227 | 641.3 | 214 |
| 419 | Crusader Mercury Star Runner | Flash | B | Quantum Drive | 8.1 | 0.012644 | 640.6 | 290 |
| 420 | Drake Corsair | Flash | B | Quantum Drive | 8.1 | 0.012644 | 640.6 | 290 |
| 421 | Origin 400i | Flash | B | Quantum Drive | 8.1 | 0.012644 | 640.6 | 290 |
| 422 | Argo MOLE | Khaos | C | Quantum Drive | 6.4 | 0.010137 | 631.4 | 251 |
| 423 | Argo MOTH | Khaos | C | Quantum Drive | 6.4 | 0.010137 | 631.4 | 251 |
| 424 | Argo SRV | Khaos | C | Quantum Drive | 6.4 | 0.010137 | 631.4 | 251 |
| 425 | MISC Freelancer MAX | Khaos | C | Quantum Drive | 6.4 | 0.010137 | 631.4 | 251 |
| 426 | RSI Zeus Mk II CL | Khaos ★ | C | Quantum Drive | 6.4 | 0.010137 | 631.4 | 251 |
| 427 | Esperia Prowler Utility | Torrent | C | Quantum Drive | 7.5 | 0.011881 | 631.3 | 263 |
| 428 | Grey's Shiv | SunFire | B | Quantum Drive | 4.1 | 0.00654 | 626.9 | 331 |
| 429 | Grey's Shiv | Bolon | C | Quantum Drive | 4.1 | 0.00654 | 626.9 | 276 |
| 430 | Aegis Retaliator | Cascade | D | Quantum Drive | 7 | 0.011227 | 623.5 | 237 |
| 431 | Aegis Retaliator | Quest | D | Quantum Drive | 7 | 0.011227 | 623.5 | 214 |
| 432 | Anvil Paladin | Cascade | D | Quantum Drive | 7 | 0.011227 | 623.5 | 237 |
| 433 | Anvil Paladin | Quest | D | Quantum Drive | 7 | 0.011227 | 623.5 | 214 |
| 434 | RSI Constellation Mk IV Phoenix | Cascade | D | Quantum Drive | 7 | 0.011227 | 623.5 | 237 |
| 435 | RSI Constellation Mk IV Phoenix | Quest | D | Quantum Drive | 7 | 0.011227 | 623.5 | 214 |
| 436 | Aegis Redeemer | Khaos | C | Quantum Drive | 6.3 | 0.010137 | 621.5 | 251 |
| 437 | Argo MOLE | Sojourn | B | Quantum Drive | 6.4 | 0.010355 | 618.1 | 262 |
| 438 | Argo MOTH | Sojourn | B | Quantum Drive | 6.4 | 0.010355 | 618.1 | 262 |
| 439 | Argo SRV | Sojourn | B | Quantum Drive | 6.4 | 0.010355 | 618.1 | 262 |
| 440 | MISC Freelancer MAX | Sojourn | B | Quantum Drive | 6.4 | 0.010355 | 618.1 | 262 |
| 441 | RSI Zeus Mk II CL | Sojourn | B | Quantum Drive | 6.4 | 0.010355 | 618.1 | 262 |
| 442 | MISC Freelancer DUR | Odyssey ★ | C | Quantum Drive | 6.7 | 0.0109 | 614.7 | 238 |
| 443 | RSI Zeus Mk II ES | Odyssey | C | Quantum Drive | 6.7 | 0.0109 | 614.7 | 238 |
| 444 | Anvil Asgard | Flash | B | Quantum Drive | 7.7 | 0.012644 | 609.0 | 290 |
| 445 | Anvil Valkyrie | Flash | B | Quantum Drive | 7.7 | 0.012644 | 609.0 | 290 |
| 446 | RSI Constellation Mk IV Taurus | Flash | B | Quantum Drive | 7.7 | 0.012644 | 609.0 | 290 |
| 447 | Aegis Redeemer | Sojourn | B | Quantum Drive | 6.3 | 0.010355 | 608.4 | 262 |
| 448 | Aegis Vanguard Hoplite | Hemera | A | Quantum Drive | 5.1 | 0.008393 | 607.6 | 326 |
| 449 | Grey's Shiv | Yaluk | D | Quantum Drive | 4.1 | 0.006758 | 606.7 | 248 |
| 450 | Argo RAFT | Torrent | C | Quantum Drive | 7.2 | 0.011881 | 606.0 | 263 |
| 451 | Drake Cutlass Steel | Torrent | C | Quantum Drive | 7.2 | 0.011881 | 606.0 | 263 |
| 452 | Aegis Vanguard Harbinger | Aither | B | Quantum Drive | 5.5 | 0.009156 | 600.7 | 276 |
| 453 | Aegis Vanguard Sentinel | Aither | B | Quantum Drive | 5.5 | 0.009156 | 600.7 | 276 |
| 454 | Aegis Vanguard Warden | Aither | B | Quantum Drive | 5.5 | 0.009156 | 600.7 | 276 |
| 455 | MISC Freelancer DUR | Cascade | D | Quantum Drive | 6.7 | 0.011227 | 596.8 | 237 |
| 456 | MISC Freelancer DUR | Quest | D | Quantum Drive | 6.7 | 0.011227 | 596.8 | 214 |
| 457 | RSI Zeus Mk II ES | Cascade | D | Quantum Drive | 6.7 | 0.011227 | 596.8 | 237 |
| 458 | RSI Zeus Mk II ES | Quest | D | Quantum Drive | 6.7 | 0.011227 | 596.8 | 214 |
| 459 | Esperia Prowler Utility | Flash | B | Quantum Drive | 7.5 | 0.012644 | 593.2 | 290 |
| 460 | Aegis Retaliator | Torrent | C | Quantum Drive | 7 | 0.011881 | 589.2 | 263 |
| 461 | Anvil Paladin | Torrent | C | Quantum Drive | 7 | 0.011881 | 589.2 | 263 |
| 462 | RSI Constellation Mk IV Phoenix | Torrent | C | Quantum Drive | 7 | 0.011881 | 589.2 | 263 |
| 463 | Argo MOLE | Odyssey | C | Quantum Drive | 6.4 | 0.0109 | 587.2 | 238 |
| 464 | Argo MOTH | Odyssey | C | Quantum Drive | 6.4 | 0.0109 | 587.2 | 238 |
| 465 | Argo SRV | Odyssey | C | Quantum Drive | 6.4 | 0.0109 | 587.2 | 238 |
| 466 | MISC Freelancer MAX | Odyssey ★ | C | Quantum Drive | 6.4 | 0.0109 | 587.2 | 238 |
| 467 | RSI Zeus Mk II CL | Odyssey | C | Quantum Drive | 6.4 | 0.0109 | 587.2 | 238 |
| 468 | Crusader A1 Spirit | Khaos | C | Quantum Drive | 5.9 | 0.010137 | 582.0 | 251 |
| 469 | Crusader Ares Star Fighter Inferno | Khaos | C | Quantum Drive | 5.9 | 0.010137 | 582.0 | 251 |
| 470 | Crusader Ares Star Fighter Ion | Khaos | C | Quantum Drive | 5.9 | 0.010137 | 582.0 | 251 |
| 471 | Crusader C1 Spirit | Khaos | C | Quantum Drive | 5.9 | 0.010137 | 582.0 | 251 |
| 472 | MISC Freelancer | Khaos | C | Quantum Drive | 5.9 | 0.010137 | 582.0 | 251 |
| 473 | MISC Freelancer MIS | Khaos | C | Quantum Drive | 5.9 | 0.010137 | 582.0 | 251 |
| 474 | Aegis Redeemer | Odyssey | C | Quantum Drive | 6.3 | 0.0109 | 578.0 | 238 |
| 475 | Argo MOLE | Cascade | D | Quantum Drive | 6.4 | 0.011227 | 570.1 | 237 |
| 476 | Argo MOLE | Quest | D | Quantum Drive | 6.4 | 0.011227 | 570.1 | 214 |
| 477 | Argo MOTH | Cascade | D | Quantum Drive | 6.4 | 0.011227 | 570.1 | 237 |
| 478 | Argo MOTH | Quest | D | Quantum Drive | 6.4 | 0.011227 | 570.1 | 214 |
| 479 | Argo SRV | Cascade | D | Quantum Drive | 6.4 | 0.011227 | 570.1 | 237 |
| 480 | Argo SRV | Quest | D | Quantum Drive | 6.4 | 0.011227 | 570.1 | 214 |
| 481 | MISC Freelancer MAX | Cascade | D | Quantum Drive | 6.4 | 0.011227 | 570.1 | 237 |
| 482 | MISC Freelancer MAX | Quest | D | Quantum Drive | 6.4 | 0.011227 | 570.1 | 214 |
| 483 | RSI Zeus Mk II CL | Cascade | D | Quantum Drive | 6.4 | 0.011227 | 570.1 | 237 |
| 484 | RSI Zeus Mk II CL | Quest | D | Quantum Drive | 6.4 | 0.011227 | 570.1 | 214 |
| 485 | Crusader A1 Spirit | Sojourn | B | Quantum Drive | 5.9 | 0.010355 | 569.8 | 262 |
| 486 | Crusader Ares Star Fighter Inferno | Sojourn | B | Quantum Drive | 5.9 | 0.010355 | 569.8 | 262 |
| 487 | Crusader Ares Star Fighter Ion | Sojourn | B | Quantum Drive | 5.9 | 0.010355 | 569.8 | 262 |
| 488 | Crusader C1 Spirit | Sojourn | B | Quantum Drive | 5.9 | 0.010355 | 569.8 | 262 |
| 489 | MISC Freelancer | Sojourn | B | Quantum Drive | 5.9 | 0.010355 | 569.8 | 262 |
| 490 | MISC Freelancer MIS | Sojourn | B | Quantum Drive | 5.9 | 0.010355 | 569.8 | 262 |
| 491 | Argo RAFT | Flash | B | Quantum Drive | 7.2 | 0.012644 | 569.4 | 290 |
| 492 | Drake Cutlass Steel | Flash | B | Quantum Drive | 7.2 | 0.012644 | 569.4 | 290 |
| 493 | MISC Freelancer DUR | Torrent | C | Quantum Drive | 6.7 | 0.011881 | 563.9 | 263 |
| 494 | RSI Zeus Mk II ES | Torrent | C | Quantum Drive | 6.7 | 0.011881 | 563.9 | 263 |
| 495 | Aegis Redeemer | Cascade | D | Quantum Drive | 6.3 | 0.011227 | 561.1 | 237 |
| 496 | Aegis Redeemer | Quest | D | Quantum Drive | 6.3 | 0.011227 | 561.1 | 214 |
| 497 | Aegis Vanguard Hoplite | Aither | B | Quantum Drive | 5.1 | 0.009156 | 557.0 | 276 |
| 498 | Aegis Retaliator | Flash | B | Quantum Drive | 7 | 0.012644 | 553.6 | 290 |
| 499 | Anvil Paladin | Flash | B | Quantum Drive | 7 | 0.012644 | 553.6 | 290 |
| 500 | RSI Constellation Mk IV Phoenix | Flash | B | Quantum Drive | 7 | 0.012644 | 553.6 | 290 |
| 501 | Drake Cutlass Black | Hemera | A | Quantum Drive | 4.6 | 0.008393 | 548.1 | 326 |
| 502 | Drake Cutlass Blue | Hemera | A | Quantum Drive | 4.6 | 0.008393 | 548.1 | 326 |
| 503 | Drake Cutlass Red | Hemera | A | Quantum Drive | 4.6 | 0.008393 | 548.1 | 326 |
| 504 | Esperia Stinger | Hemera | A | Quantum Drive | 4.6 | 0.008393 | 548.1 | 326 |
| 505 | Mirai Guardian | Hemera | A | Quantum Drive | 4.6 | 0.008393 | 548.1 | 326 |
| 506 | Mirai Guardian MX | Hemera | A | Quantum Drive | 4.6 | 0.008393 | 548.1 | 326 |
| 507 | Origin M80 | Hemera | A | Quantum Drive | 4.6 | 0.008393 | 548.1 | 326 |
| 508 | Aegis Vanguard Harbinger | Khaos | C | Quantum Drive | 5.5 | 0.010137 | 542.6 | 251 |
| 509 | Aegis Vanguard Sentinel | Khaos | C | Quantum Drive | 5.5 | 0.010137 | 542.6 | 251 |
| 510 | Aegis Vanguard Warden | Khaos | C | Quantum Drive | 5.5 | 0.010137 | 542.6 | 251 |
| 511 | Crusader A1 Spirit | Odyssey | C | Quantum Drive | 5.9 | 0.0109 | 541.3 | 238 |
| 512 | Crusader Ares Star Fighter Inferno | Odyssey | C | Quantum Drive | 5.9 | 0.0109 | 541.3 | 238 |
| 513 | Crusader Ares Star Fighter Ion | Odyssey | C | Quantum Drive | 5.9 | 0.0109 | 541.3 | 238 |
| 514 | Crusader C1 Spirit | Odyssey | C | Quantum Drive | 5.9 | 0.0109 | 541.3 | 238 |
| 515 | MISC Freelancer | Odyssey ★ | C | Quantum Drive | 5.9 | 0.0109 | 541.3 | 238 |
| 516 | MISC Freelancer MIS | Odyssey | C | Quantum Drive | 5.9 | 0.0109 | 541.3 | 238 |
| 517 | Argo MOLE | Torrent | C | Quantum Drive | 6.4 | 0.011881 | 538.7 | 263 |
| 518 | Argo MOTH | Torrent | C | Quantum Drive | 6.4 | 0.011881 | 538.7 | 263 |
| 519 | Argo SRV | Torrent | C | Quantum Drive | 6.4 | 0.011881 | 538.7 | 263 |
| 520 | MISC Freelancer MAX | Torrent | C | Quantum Drive | 6.4 | 0.011881 | 538.7 | 263 |
| 521 | RSI Zeus Mk II CL | Torrent | C | Quantum Drive | 6.4 | 0.011881 | 538.7 | 263 |
| 522 | Origin 600i | Nova | C | Quantum Drive | 9.9 | 0.01853 | 534.3 | 211 |
| 523 | Origin 600i Touring | Nova | C | Quantum Drive | 9.9 | 0.01853 | 534.3 | 211 |
| 524 | Aegis Vanguard Harbinger | Sojourn | B | Quantum Drive | 5.5 | 0.010355 | 531.1 | 262 |
| 525 | Aegis Vanguard Sentinel | Sojourn | B | Quantum Drive | 5.5 | 0.010355 | 531.1 | 262 |
| 526 | Aegis Vanguard Warden | Sojourn | B | Quantum Drive | 5.5 | 0.010355 | 531.1 | 262 |
| 527 | Aegis Redeemer | Torrent | C | Quantum Drive | 6.3 | 0.011881 | 530.3 | 263 |
| 528 | MISC Freelancer DUR | Flash | B | Quantum Drive | 6.7 | 0.012644 | 529.9 | 290 |
| 529 | RSI Zeus Mk II ES | Flash | B | Quantum Drive | 6.7 | 0.012644 | 529.9 | 290 |
| 530 | Crusader A1 Spirit | Cascade | D | Quantum Drive | 5.9 | 0.011227 | 525.5 | 237 |
| 531 | Crusader A1 Spirit | Quest | D | Quantum Drive | 5.9 | 0.011227 | 525.5 | 214 |
| 532 | Crusader Ares Star Fighter Inferno | Cascade | D | Quantum Drive | 5.9 | 0.011227 | 525.5 | 237 |
| 533 | Crusader Ares Star Fighter Inferno | Quest | D | Quantum Drive | 5.9 | 0.011227 | 525.5 | 214 |
| 534 | Crusader Ares Star Fighter Ion | Cascade | D | Quantum Drive | 5.9 | 0.011227 | 525.5 | 237 |
| 535 | Crusader Ares Star Fighter Ion | Quest | D | Quantum Drive | 5.9 | 0.011227 | 525.5 | 214 |
| 536 | Crusader C1 Spirit | Cascade | D | Quantum Drive | 5.9 | 0.011227 | 525.5 | 237 |
| 537 | Crusader C1 Spirit | Quest | D | Quantum Drive | 5.9 | 0.011227 | 525.5 | 214 |
| 538 | MISC Freelancer | Cascade | D | Quantum Drive | 5.9 | 0.011227 | 525.5 | 237 |
| 539 | MISC Freelancer | Quest | D | Quantum Drive | 5.9 | 0.011227 | 525.5 | 214 |
| 540 | MISC Freelancer MIS | Cascade | D | Quantum Drive | 5.9 | 0.011227 | 525.5 | 237 |
| 541 | MISC Freelancer MIS | Quest | D | Quantum Drive | 5.9 | 0.011227 | 525.5 | 214 |
| 542 | RSI Apollo Medivac | Nova | C | Quantum Drive | 9.4 | 0.01853 | 507.3 | 211 |
| 543 | RSI Apollo Triage | Nova | C | Quantum Drive | 9.4 | 0.01853 | 507.3 | 211 |
| 544 | RSI Hermes | Nova | C | Quantum Drive | 9.4 | 0.01853 | 507.3 | 211 |
| 545 | Argo MOLE | Flash | B | Quantum Drive | 6.4 | 0.012644 | 506.2 | 290 |
| 546 | Argo MOTH | Flash | B | Quantum Drive | 6.4 | 0.012644 | 506.2 | 290 |
| 547 | Argo SRV | Flash | B | Quantum Drive | 6.4 | 0.012644 | 506.2 | 290 |
| 548 | MISC Freelancer MAX | Flash | B | Quantum Drive | 6.4 | 0.012644 | 506.2 | 290 |
| 549 | RSI Zeus Mk II CL | Flash | B | Quantum Drive | 6.4 | 0.012644 | 506.2 | 290 |
| 550 | Origin 600i | Bolt | B | Quantum Drive | 9.9 | 0.01962 | 504.6 | 232 |
| 551 | Origin 600i Touring | Bolt | B | Quantum Drive | 9.9 | 0.01962 | 504.6 | 232 |
| 552 | Aegis Vanguard Harbinger | Odyssey | C | Quantum Drive | 5.5 | 0.0109 | 504.6 | 238 |
| 553 | Aegis Vanguard Sentinel | Odyssey | C | Quantum Drive | 5.5 | 0.0109 | 504.6 | 238 |
| 554 | Aegis Vanguard Warden | Odyssey | C | Quantum Drive | 5.5 | 0.0109 | 504.6 | 238 |
| 555 | Aegis Vanguard Hoplite | Khaos | C | Quantum Drive | 5.1 | 0.010137 | 503.1 | 251 |
| 556 | Drake Cutlass Black | Aither | B | Quantum Drive | 4.6 | 0.009156 | 502.4 | 276 |
| 557 | Drake Cutlass Blue | Aither | B | Quantum Drive | 4.6 | 0.009156 | 502.4 | 276 |
| 558 | Drake Cutlass Red | Aither | B | Quantum Drive | 4.6 | 0.009156 | 502.4 | 276 |
| 559 | Esperia Stinger | Aither | B | Quantum Drive | 4.6 | 0.009156 | 502.4 | 276 |
| 560 | Mirai Guardian | Aither | B | Quantum Drive | 4.6 | 0.009156 | 502.4 | 276 |
| 561 | Mirai Guardian MX | Aither | B | Quantum Drive | 4.6 | 0.009156 | 502.4 | 276 |
| 562 | Origin M80 | Aither | B | Quantum Drive | 4.6 | 0.009156 | 502.4 | 276 |
| 563 | Aegis Redeemer | Flash | B | Quantum Drive | 6.3 | 0.012644 | 498.3 | 290 |
| 564 | Crusader A1 Spirit | Torrent | C | Quantum Drive | 5.9 | 0.011881 | 496.6 | 263 |
| 565 | Crusader Ares Star Fighter Inferno | Torrent | C | Quantum Drive | 5.9 | 0.011881 | 496.6 | 263 |
| 566 | Crusader Ares Star Fighter Ion | Torrent | C | Quantum Drive | 5.9 | 0.011881 | 496.6 | 263 |
| 567 | Crusader C1 Spirit | Torrent | C | Quantum Drive | 5.9 | 0.011881 | 496.6 | 263 |
| 568 | MISC Freelancer | Torrent | C | Quantum Drive | 5.9 | 0.011881 | 496.6 | 263 |
| 569 | MISC Freelancer MIS | Torrent | C | Quantum Drive | 5.9 | 0.011881 | 496.6 | 263 |
| 570 | Aegis Vanguard Hoplite | Sojourn | B | Quantum Drive | 5.1 | 0.010355 | 492.5 | 262 |
| 571 | Aegis Vanguard Harbinger | Cascade | D | Quantum Drive | 5.5 | 0.011227 | 489.9 | 237 |
| 572 | Aegis Vanguard Harbinger | Quest | D | Quantum Drive | 5.5 | 0.011227 | 489.9 | 214 |
| 573 | Aegis Vanguard Sentinel | Cascade | D | Quantum Drive | 5.5 | 0.011227 | 489.9 | 237 |
| 574 | Aegis Vanguard Sentinel | Quest | D | Quantum Drive | 5.5 | 0.011227 | 489.9 | 214 |
| 575 | Aegis Vanguard Warden | Cascade | D | Quantum Drive | 5.5 | 0.011227 | 489.9 | 237 |
| 576 | Aegis Vanguard Warden | Quest | D | Quantum Drive | 5.5 | 0.011227 | 489.9 | 214 |
| 577 | Grey's Shiv | Hemera | A | Quantum Drive | 4.1 | 0.008393 | 488.5 | 326 |
| 578 | RSI Apollo Medivac | Bolt | B | Quantum Drive | 9.4 | 0.01962 | 479.1 | 232 |
| 579 | RSI Apollo Triage | Bolt | B | Quantum Drive | 9.4 | 0.01962 | 479.1 | 232 |
| 580 | RSI Hermes | Bolt | B | Quantum Drive | 9.4 | 0.01962 | 479.1 | 232 |
| 581 | Origin 600i | Crossfield | C | Quantum Drive | 9.9 | 0.02071 | 478.0 | 203 |
| 582 | Origin 600i | Spicule | A | Quantum Drive | 9.9 | 0.02071 | 478.0 | 274 |
| 583 | Origin 600i Touring | Crossfield | C | Quantum Drive | 9.9 | 0.02071 | 478.0 | 203 |
| 584 | Origin 600i Touring | Spicule | A | Quantum Drive | 9.9 | 0.02071 | 478.0 | 274 |
| 585 | Aegis Vanguard Hoplite | Odyssey | C | Quantum Drive | 5.1 | 0.0109 | 467.9 | 238 |
| 586 | Crusader A1 Spirit | Flash | B | Quantum Drive | 5.9 | 0.012644 | 466.6 | 290 |
| 587 | Crusader Ares Star Fighter Inferno | Flash | B | Quantum Drive | 5.9 | 0.012644 | 466.6 | 290 |
| 588 | Crusader Ares Star Fighter Ion | Flash | B | Quantum Drive | 5.9 | 0.012644 | 466.6 | 290 |
| 589 | Crusader C1 Spirit | Flash | B | Quantum Drive | 5.9 | 0.012644 | 466.6 | 290 |
| 590 | MISC Freelancer | Flash | B | Quantum Drive | 5.9 | 0.012644 | 466.6 | 290 |
| 591 | MISC Freelancer MIS | Flash | B | Quantum Drive | 5.9 | 0.012644 | 466.6 | 290 |
| 592 | MISC Starlancer MAX | Nova | C | Quantum Drive | 8.6 | 0.01853 | 464.1 | 211 |
| 593 | MISC Starlancer TAC | Nova | C | Quantum Drive | 8.6 | 0.01853 | 464.1 | 211 |
| 594 | Aegis Vanguard Harbinger | Torrent | C | Quantum Drive | 5.5 | 0.011881 | 462.9 | 263 |
| 595 | Aegis Vanguard Sentinel | Torrent | C | Quantum Drive | 5.5 | 0.011881 | 462.9 | 263 |
| 596 | Aegis Vanguard Warden | Torrent | C | Quantum Drive | 5.5 | 0.011881 | 462.9 | 263 |
| 597 | Aegis Vanguard Hoplite | Cascade | D | Quantum Drive | 5.1 | 0.011227 | 454.3 | 237 |
| 598 | Aegis Vanguard Hoplite | Quest | D | Quantum Drive | 5.1 | 0.011227 | 454.3 | 214 |
| 599 | RSI Apollo Medivac | Crossfield | C | Quantum Drive | 9.4 | 0.02071 | 453.9 | 203 |
| 600 | RSI Apollo Medivac | Spicule | A | Quantum Drive | 9.4 | 0.02071 | 453.9 | 274 |
| 601 | RSI Apollo Triage | Crossfield | C | Quantum Drive | 9.4 | 0.02071 | 453.9 | 203 |
| 602 | RSI Apollo Triage | Spicule | A | Quantum Drive | 9.4 | 0.02071 | 453.9 | 274 |
| 603 | RSI Hermes | Crossfield | C | Quantum Drive | 9.4 | 0.02071 | 453.9 | 203 |
| 604 | RSI Hermes | Spicule | A | Quantum Drive | 9.4 | 0.02071 | 453.9 | 274 |
| 605 | Drake Cutlass Black | Khaos | C | Quantum Drive | 4.6 | 0.010137 | 453.8 | 251 |
| 606 | Drake Cutlass Blue | Khaos | C | Quantum Drive | 4.6 | 0.010137 | 453.8 | 251 |
| 607 | Drake Cutlass Red | Khaos | C | Quantum Drive | 4.6 | 0.010137 | 453.8 | 251 |
| 608 | Esperia Stinger | Khaos | C | Quantum Drive | 4.6 | 0.010137 | 453.8 | 251 |
| 609 | Mirai Guardian | Khaos | C | Quantum Drive | 4.6 | 0.010137 | 453.8 | 251 |
| 610 | Mirai Guardian MX | Khaos | C | Quantum Drive | 4.6 | 0.010137 | 453.8 | 251 |
| 611 | Origin M80 | Khaos | C | Quantum Drive | 4.6 | 0.010137 | 453.8 | 251 |
| 612 | MISC Hull B | Nova | C | Quantum Drive | 8.4 | 0.01853 | 453.3 | 211 |
| 613 | Grey's Shiv | Aither | B | Quantum Drive | 4.1 | 0.009156 | 447.8 | 276 |
| 614 | Drake Cutlass Black | Sojourn | B | Quantum Drive | 4.6 | 0.010355 | 444.2 | 262 |
| 615 | Drake Cutlass Blue | Sojourn | B | Quantum Drive | 4.6 | 0.010355 | 444.2 | 262 |
| 616 | Drake Cutlass Red | Sojourn | B | Quantum Drive | 4.6 | 0.010355 | 444.2 | 262 |
| 617 | Esperia Stinger | Sojourn | B | Quantum Drive | 4.6 | 0.010355 | 444.2 | 262 |
| 618 | Mirai Guardian | Sojourn | B | Quantum Drive | 4.6 | 0.010355 | 444.2 | 262 |
| 619 | Mirai Guardian MX | Sojourn | B | Quantum Drive | 4.6 | 0.010355 | 444.2 | 262 |
| 620 | Origin M80 | Sojourn | B | Quantum Drive | 4.6 | 0.010355 | 444.2 | 262 |
| 621 | MISC Starlancer MAX | Bolt | B | Quantum Drive | 8.6 | 0.01962 | 438.3 | 232 |
| 622 | MISC Starlancer TAC | Bolt | B | Quantum Drive | 8.6 | 0.01962 | 438.3 | 232 |
| 623 | Crusader Mercury Star Runner | Nova | C | Quantum Drive | 8.1 | 0.01853 | 437.1 | 211 |
| 624 | Drake Corsair | Nova | C | Quantum Drive | 8.1 | 0.01853 | 437.1 | 211 |
| 625 | Origin 400i | Nova | C | Quantum Drive | 8.1 | 0.01853 | 437.1 | 211 |
| 626 | Aegis Vanguard Harbinger | Flash | B | Quantum Drive | 5.5 | 0.012644 | 435.0 | 290 |
| 627 | Aegis Vanguard Sentinel | Flash | B | Quantum Drive | 5.5 | 0.012644 | 435.0 | 290 |
| 628 | Aegis Vanguard Warden | Flash | B | Quantum Drive | 5.5 | 0.012644 | 435.0 | 290 |
| 629 | Origin 600i | Yeager | B | Quantum Drive | 9.9 | 0.02289 | 432.5 | 224 |
| 630 | Origin 600i Touring | Yeager | B | Quantum Drive | 9.9 | 0.02289 | 432.5 | 224 |
| 631 | Aegis Vanguard Hoplite | Torrent | C | Quantum Drive | 5.1 | 0.011881 | 429.3 | 263 |
| 632 | MISC Hull B | Bolt | B | Quantum Drive | 8.4 | 0.01962 | 428.1 | 232 |
| 633 | Drake Cutlass Black | Odyssey ★ | C | Quantum Drive | 4.6 | 0.0109 | 422.0 | 238 |
| 634 | Drake Cutlass Blue | Odyssey | C | Quantum Drive | 4.6 | 0.0109 | 422.0 | 238 |
| 635 | Drake Cutlass Red | Odyssey | C | Quantum Drive | 4.6 | 0.0109 | 422.0 | 238 |
| 636 | Esperia Stinger | Odyssey | C | Quantum Drive | 4.6 | 0.0109 | 422.0 | 238 |
| 637 | Mirai Guardian | Odyssey | C | Quantum Drive | 4.6 | 0.0109 | 422.0 | 238 |
| 638 | Mirai Guardian MX | Odyssey | C | Quantum Drive | 4.6 | 0.0109 | 422.0 | 238 |
| 639 | Origin M80 | Odyssey | C | Quantum Drive | 4.6 | 0.0109 | 422.0 | 238 |
| 640 | Anvil Asgard | Nova | C | Quantum Drive | 7.7 | 0.01853 | 415.5 | 211 |
| 641 | Anvil Valkyrie | Nova | C | Quantum Drive | 7.7 | 0.01853 | 415.5 | 211 |
| 642 | RSI Constellation Mk IV Taurus | Nova | C | Quantum Drive | 7.7 | 0.01853 | 415.5 | 211 |
| 643 | MISC Starlancer MAX | Crossfield | C | Quantum Drive | 8.6 | 0.02071 | 415.3 | 203 |
| 644 | MISC Starlancer MAX | Spicule | A | Quantum Drive | 8.6 | 0.02071 | 415.3 | 274 |
| 645 | MISC Starlancer TAC | Crossfield | C | Quantum Drive | 8.6 | 0.02071 | 415.3 | 203 |
| 646 | MISC Starlancer TAC | Spicule | A | Quantum Drive | 8.6 | 0.02071 | 415.3 | 274 |
| 647 | Crusader Mercury Star Runner | Bolt | B | Quantum Drive | 8.1 | 0.01962 | 412.8 | 232 |
| 648 | Drake Corsair | Bolt | B | Quantum Drive | 8.1 | 0.01962 | 412.8 | 232 |
| 649 | Origin 400i | Bolt | B | Quantum Drive | 8.1 | 0.01962 | 412.8 | 232 |
| 650 | Origin 600i | XL-1 | A | Quantum Drive | 9.9 | 0.02398 | 412.8 | 264 |
| 651 | Origin 600i Touring | XL-1 | A | Quantum Drive | 9.9 | 0.02398 | 412.8 | 264 |
| 652 | RSI Apollo Medivac | Yeager | B | Quantum Drive | 9.4 | 0.02289 | 410.7 | 224 |
| 653 | RSI Apollo Triage | Yeager | B | Quantum Drive | 9.4 | 0.02289 | 410.7 | 224 |
| 654 | RSI Hermes | Yeager | B | Quantum Drive | 9.4 | 0.02289 | 410.7 | 224 |
| 655 | Drake Cutlass Black | Cascade | D | Quantum Drive | 4.6 | 0.011227 | 409.7 | 237 |
| 656 | Drake Cutlass Black | Quest | D | Quantum Drive | 4.6 | 0.011227 | 409.7 | 214 |
| 657 | Drake Cutlass Blue | Cascade | D | Quantum Drive | 4.6 | 0.011227 | 409.7 | 237 |
| 658 | Drake Cutlass Blue | Quest | D | Quantum Drive | 4.6 | 0.011227 | 409.7 | 214 |
| 659 | Drake Cutlass Red | Cascade | D | Quantum Drive | 4.6 | 0.011227 | 409.7 | 237 |
| 660 | Drake Cutlass Red | Quest | D | Quantum Drive | 4.6 | 0.011227 | 409.7 | 214 |
| 661 | Esperia Stinger | Cascade | D | Quantum Drive | 4.6 | 0.011227 | 409.7 | 237 |
| 662 | Esperia Stinger | Quest | D | Quantum Drive | 4.6 | 0.011227 | 409.7 | 214 |
| 663 | Mirai Guardian | Cascade | D | Quantum Drive | 4.6 | 0.011227 | 409.7 | 237 |
| 664 | Mirai Guardian | Quest | D | Quantum Drive | 4.6 | 0.011227 | 409.7 | 214 |
| 665 | Mirai Guardian MX | Cascade | D | Quantum Drive | 4.6 | 0.011227 | 409.7 | 237 |
| 666 | Mirai Guardian MX | Quest | D | Quantum Drive | 4.6 | 0.011227 | 409.7 | 214 |
| 667 | Origin M80 | Cascade | D | Quantum Drive | 4.6 | 0.011227 | 409.7 | 237 |
| 668 | Origin M80 | Quest | D | Quantum Drive | 4.6 | 0.011227 | 409.7 | 214 |
| 669 | MISC Hull B | Crossfield | C | Quantum Drive | 8.4 | 0.02071 | 405.6 | 203 |
| 670 | MISC Hull B | Spicule | A | Quantum Drive | 8.4 | 0.02071 | 405.6 | 274 |
| 671 | Esperia Prowler Utility | Nova ★ | C | Quantum Drive | 7.5 | 0.01853 | 404.7 | 211 |
| 672 | Grey's Shiv | Khaos | C | Quantum Drive | 4.1 | 0.010137 | 404.5 | 251 |
| 673 | Aegis Vanguard Hoplite | Flash | B | Quantum Drive | 5.1 | 0.012644 | 403.4 | 290 |
| 674 | Grey's Shiv | Sojourn | B | Quantum Drive | 4.1 | 0.010355 | 395.9 | 262 |
| 675 | Anvil Asgard | Bolt | B | Quantum Drive | 7.7 | 0.01962 | 392.5 | 232 |
| 676 | Anvil Valkyrie | Bolt | B | Quantum Drive | 7.7 | 0.01962 | 392.5 | 232 |
| 677 | RSI Constellation Mk IV Taurus | Bolt | B | Quantum Drive | 7.7 | 0.01962 | 392.5 | 232 |
| 678 | RSI Apollo Medivac | XL-1 | A | Quantum Drive | 9.4 | 0.02398 | 392.0 | 264 |
| 679 | RSI Apollo Triage | XL-1 | A | Quantum Drive | 9.4 | 0.02398 | 392.0 | 264 |
| 680 | RSI Hermes | XL-1 | A | Quantum Drive | 9.4 | 0.02398 | 392.0 | 264 |
| 681 | Crusader Mercury Star Runner | Crossfield | C | Quantum Drive | 8.1 | 0.02071 | 391.1 | 203 |
| 682 | Crusader Mercury Star Runner | Spicule | A | Quantum Drive | 8.1 | 0.02071 | 391.1 | 274 |
| 683 | Drake Corsair | Crossfield | C | Quantum Drive | 8.1 | 0.02071 | 391.1 | 203 |
| 684 | Drake Corsair | Spicule | A | Quantum Drive | 8.1 | 0.02071 | 391.1 | 274 |
| 685 | Origin 400i | Crossfield | C | Quantum Drive | 8.1 | 0.02071 | 391.1 | 203 |
| 686 | Origin 400i | Spicule | A | Quantum Drive | 8.1 | 0.02071 | 391.1 | 274 |
| 687 | Argo RAFT | Nova | C | Quantum Drive | 7.2 | 0.01853 | 388.6 | 211 |
| 688 | Drake Cutlass Steel | Nova | C | Quantum Drive | 7.2 | 0.01853 | 388.6 | 211 |
| 689 | Drake Cutlass Black | Torrent | C | Quantum Drive | 4.6 | 0.011881 | 387.2 | 263 |
| 690 | Drake Cutlass Blue | Torrent | C | Quantum Drive | 4.6 | 0.011881 | 387.2 | 263 |
| 691 | Drake Cutlass Red | Torrent | C | Quantum Drive | 4.6 | 0.011881 | 387.2 | 263 |
| 692 | Esperia Stinger | Torrent | C | Quantum Drive | 4.6 | 0.011881 | 387.2 | 263 |
| 693 | Mirai Guardian | Torrent | C | Quantum Drive | 4.6 | 0.011881 | 387.2 | 263 |
| 694 | Mirai Guardian MX | Torrent | C | Quantum Drive | 4.6 | 0.011881 | 387.2 | 263 |
| 695 | Origin M80 | Torrent ★ | C | Quantum Drive | 4.6 | 0.011881 | 387.2 | 263 |
| 696 | Esperia Prowler Utility | Bolt | B | Quantum Drive | 7.5 | 0.01962 | 382.3 | 232 |
| 697 | Aegis Retaliator | Nova | C | Quantum Drive | 7 | 0.01853 | 377.8 | 211 |
| 698 | Anvil Paladin | Nova | C | Quantum Drive | 7 | 0.01853 | 377.8 | 211 |
| 699 | RSI Constellation Mk IV Phoenix | Nova | C | Quantum Drive | 7 | 0.01853 | 377.8 | 211 |
| 700 | Grey's Shiv | Odyssey ★ | C | Quantum Drive | 4.1 | 0.0109 | 376.1 | 238 |
| 701 | MISC Starlancer MAX | Yeager | B | Quantum Drive | 8.6 | 0.02289 | 375.7 | 224 |
| 702 | MISC Starlancer TAC | Yeager | B | Quantum Drive | 8.6 | 0.02289 | 375.7 | 224 |
| 703 | Anvil Asgard | Crossfield | C | Quantum Drive | 7.7 | 0.02071 | 371.8 | 203 |
| 704 | Anvil Asgard | Spicule | A | Quantum Drive | 7.7 | 0.02071 | 371.8 | 274 |
| 705 | Anvil Valkyrie | Crossfield | C | Quantum Drive | 7.7 | 0.02071 | 371.8 | 203 |
| 706 | Anvil Valkyrie | Spicule | A | Quantum Drive | 7.7 | 0.02071 | 371.8 | 274 |
| 707 | RSI Constellation Mk IV Taurus | Crossfield | C | Quantum Drive | 7.7 | 0.02071 | 371.8 | 203 |
| 708 | RSI Constellation Mk IV Taurus | Spicule | A | Quantum Drive | 7.7 | 0.02071 | 371.8 | 274 |
| 709 | Argo RAFT | Bolt | B | Quantum Drive | 7.2 | 0.01962 | 367.0 | 232 |
| 710 | Drake Cutlass Steel | Bolt | B | Quantum Drive | 7.2 | 0.01962 | 367.0 | 232 |
| 711 | MISC Hull B | Yeager | B | Quantum Drive | 8.4 | 0.02289 | 367.0 | 224 |
| 712 | Grey's Shiv | Cascade | D | Quantum Drive | 4.1 | 0.011227 | 365.2 | 237 |
| 713 | Grey's Shiv | Quest | D | Quantum Drive | 4.1 | 0.011227 | 365.2 | 214 |
| 714 | Drake Cutlass Black | Flash | B | Quantum Drive | 4.6 | 0.012644 | 363.8 | 290 |
| 715 | Drake Cutlass Blue | Flash | B | Quantum Drive | 4.6 | 0.012644 | 363.8 | 290 |
| 716 | Drake Cutlass Red | Flash | B | Quantum Drive | 4.6 | 0.012644 | 363.8 | 290 |
| 717 | Esperia Stinger | Flash | B | Quantum Drive | 4.6 | 0.012644 | 363.8 | 290 |
| 718 | Mirai Guardian | Flash | B | Quantum Drive | 4.6 | 0.012644 | 363.8 | 290 |
| 719 | Mirai Guardian MX | Flash | B | Quantum Drive | 4.6 | 0.012644 | 363.8 | 290 |
| 720 | Origin M80 | Flash | B | Quantum Drive | 4.6 | 0.012644 | 363.8 | 290 |
| 721 | Esperia Prowler Utility | Crossfield | C | Quantum Drive | 7.5 | 0.02071 | 362.1 | 203 |
| 722 | Esperia Prowler Utility | Spicule | A | Quantum Drive | 7.5 | 0.02071 | 362.1 | 274 |
| 723 | MISC Freelancer DUR | Nova | C | Quantum Drive | 6.7 | 0.01853 | 361.6 | 211 |
| 724 | RSI Zeus Mk II ES | Nova | C | Quantum Drive | 6.7 | 0.01853 | 361.6 | 211 |
| 725 | MISC Starlancer MAX | XL-1 | A | Quantum Drive | 8.6 | 0.02398 | 358.6 | 264 |
| 726 | MISC Starlancer TAC | XL-1 | A | Quantum Drive | 8.6 | 0.02398 | 358.6 | 264 |
| 727 | Aegis Retaliator | Bolt | B | Quantum Drive | 7 | 0.01962 | 356.8 | 232 |
| 728 | Anvil Paladin | Bolt | B | Quantum Drive | 7 | 0.01962 | 356.8 | 232 |
| 729 | RSI Constellation Mk IV Phoenix | Bolt | B | Quantum Drive | 7 | 0.01962 | 356.8 | 232 |
| 730 | Crusader Mercury Star Runner | Yeager | B | Quantum Drive | 8.1 | 0.02289 | 353.9 | 224 |
| 731 | Drake Corsair | Yeager | B | Quantum Drive | 8.1 | 0.02289 | 353.9 | 224 |
| 732 | Origin 400i | Yeager | B | Quantum Drive | 8.1 | 0.02289 | 353.9 | 224 |
| 733 | MISC Hull B | XL-1 | A | Quantum Drive | 8.4 | 0.02398 | 350.3 | 264 |
| 734 | Argo RAFT | Crossfield | C | Quantum Drive | 7.2 | 0.02071 | 347.7 | 203 |
| 735 | Argo RAFT | Spicule | A | Quantum Drive | 7.2 | 0.02071 | 347.7 | 274 |
| 736 | Drake Cutlass Steel | Crossfield ★ | C | Quantum Drive | 7.2 | 0.02071 | 347.7 | 203 |
| 737 | Drake Cutlass Steel | Spicule | A | Quantum Drive | 7.2 | 0.02071 | 347.7 | 274 |
| 738 | Argo MOLE | Nova | C | Quantum Drive | 6.4 | 0.01853 | 345.4 | 211 |
| 739 | Argo MOTH | Nova | C | Quantum Drive | 6.4 | 0.01853 | 345.4 | 211 |
| 740 | Argo SRV | Nova | C | Quantum Drive | 6.4 | 0.01853 | 345.4 | 211 |
| 741 | MISC Freelancer MAX | Nova | C | Quantum Drive | 6.4 | 0.01853 | 345.4 | 211 |
| 742 | RSI Zeus Mk II CL | Nova | C | Quantum Drive | 6.4 | 0.01853 | 345.4 | 211 |
| 743 | Grey's Shiv | Torrent | C | Quantum Drive | 4.1 | 0.011881 | 345.1 | 263 |
| 744 | MISC Freelancer DUR | Bolt | B | Quantum Drive | 6.7 | 0.01962 | 341.5 | 232 |
| 745 | RSI Zeus Mk II ES | Bolt | B | Quantum Drive | 6.7 | 0.01962 | 341.5 | 232 |
| 746 | Aegis Redeemer | Nova | C | Quantum Drive | 6.3 | 0.01853 | 340.0 | 211 |
| 747 | Aegis Retaliator | Crossfield ★ | C | Quantum Drive | 7 | 0.02071 | 338.0 | 203 |
| 748 | Aegis Retaliator | Spicule | A | Quantum Drive | 7 | 0.02071 | 338.0 | 274 |
| 749 | Anvil Paladin | Crossfield | C | Quantum Drive | 7 | 0.02071 | 338.0 | 203 |
| 750 | Anvil Paladin | Spicule | A | Quantum Drive | 7 | 0.02071 | 338.0 | 274 |
| 751 | RSI Constellation Mk IV Phoenix | Crossfield | C | Quantum Drive | 7 | 0.02071 | 338.0 | 203 |
| 752 | RSI Constellation Mk IV Phoenix | Spicule | A | Quantum Drive | 7 | 0.02071 | 338.0 | 274 |
| 753 | Crusader Mercury Star Runner | XL-1 | A | Quantum Drive | 8.1 | 0.02398 | 337.8 | 264 |
| 754 | Drake Corsair | XL-1 | A | Quantum Drive | 8.1 | 0.02398 | 337.8 | 264 |
| 755 | Origin 400i | XL-1 | A | Quantum Drive | 8.1 | 0.02398 | 337.8 | 264 |
| 756 | Anvil Asgard | Yeager | B | Quantum Drive | 7.7 | 0.02289 | 336.4 | 224 |
| 757 | Anvil Valkyrie | Yeager | B | Quantum Drive | 7.7 | 0.02289 | 336.4 | 224 |
| 758 | RSI Constellation Mk IV Taurus | Yeager | B | Quantum Drive | 7.7 | 0.02289 | 336.4 | 224 |
| 759 | Esperia Prowler Utility | Yeager | B | Quantum Drive | 7.5 | 0.02289 | 327.7 | 224 |
| 760 | Argo MOLE | Bolt | B | Quantum Drive | 6.4 | 0.01962 | 326.2 | 232 |
| 761 | Argo MOTH | Bolt | B | Quantum Drive | 6.4 | 0.01962 | 326.2 | 232 |
| 762 | Argo SRV | Bolt | B | Quantum Drive | 6.4 | 0.01962 | 326.2 | 232 |
| 763 | MISC Freelancer MAX | Bolt | B | Quantum Drive | 6.4 | 0.01962 | 326.2 | 232 |
| 764 | RSI Zeus Mk II CL | Bolt | B | Quantum Drive | 6.4 | 0.01962 | 326.2 | 232 |
| 765 | Grey's Shiv | Flash | B | Quantum Drive | 4.1 | 0.012644 | 324.3 | 290 |
| 766 | MISC Freelancer DUR | Crossfield | C | Quantum Drive | 6.7 | 0.02071 | 323.5 | 203 |
| 767 | MISC Freelancer DUR | Spicule | A | Quantum Drive | 6.7 | 0.02071 | 323.5 | 274 |
| 768 | RSI Zeus Mk II ES | Crossfield | C | Quantum Drive | 6.7 | 0.02071 | 323.5 | 203 |
| 769 | RSI Zeus Mk II ES | Spicule | A | Quantum Drive | 6.7 | 0.02071 | 323.5 | 274 |
| 770 | Aegis Redeemer | Bolt | B | Quantum Drive | 6.3 | 0.01962 | 321.1 | 232 |
| 771 | Anvil Asgard | XL-1 | A | Quantum Drive | 7.7 | 0.02398 | 321.1 | 264 |
| 772 | Anvil Valkyrie | XL-1 | A | Quantum Drive | 7.7 | 0.02398 | 321.1 | 264 |
| 773 | RSI Constellation Mk IV Taurus | XL-1 | A | Quantum Drive | 7.7 | 0.02398 | 321.1 | 264 |
| 774 | Crusader A1 Spirit | Nova | C | Quantum Drive | 5.9 | 0.01853 | 318.4 | 211 |
| 775 | Crusader Ares Star Fighter Inferno | Nova | C | Quantum Drive | 5.9 | 0.01853 | 318.4 | 211 |
| 776 | Crusader Ares Star Fighter Ion | Nova | C | Quantum Drive | 5.9 | 0.01853 | 318.4 | 211 |
| 777 | Crusader C1 Spirit | Nova | C | Quantum Drive | 5.9 | 0.01853 | 318.4 | 211 |
| 778 | MISC Freelancer | Nova | C | Quantum Drive | 5.9 | 0.01853 | 318.4 | 211 |
| 779 | MISC Freelancer MIS | Nova | C | Quantum Drive | 5.9 | 0.01853 | 318.4 | 211 |
| 780 | Argo RAFT | Yeager | B | Quantum Drive | 7.2 | 0.02289 | 314.5 | 224 |
| 781 | Drake Cutlass Steel | Yeager | B | Quantum Drive | 7.2 | 0.02289 | 314.5 | 224 |
| 782 | Esperia Prowler Utility | XL-1 | A | Quantum Drive | 7.5 | 0.02398 | 312.8 | 264 |
| 783 | Argo MOLE | Crossfield | C | Quantum Drive | 6.4 | 0.02071 | 309.0 | 203 |
| 784 | Argo MOLE | Spicule | A | Quantum Drive | 6.4 | 0.02071 | 309.0 | 274 |
| 785 | Argo MOTH | Crossfield | C | Quantum Drive | 6.4 | 0.02071 | 309.0 | 203 |
| 786 | Argo MOTH | Spicule | A | Quantum Drive | 6.4 | 0.02071 | 309.0 | 274 |
| 787 | Argo SRV | Crossfield | C | Quantum Drive | 6.4 | 0.02071 | 309.0 | 203 |
| 788 | Argo SRV | Spicule | A | Quantum Drive | 6.4 | 0.02071 | 309.0 | 274 |
| 789 | MISC Freelancer MAX | Crossfield | C | Quantum Drive | 6.4 | 0.02071 | 309.0 | 203 |
| 790 | MISC Freelancer MAX | Spicule | A | Quantum Drive | 6.4 | 0.02071 | 309.0 | 274 |
| 791 | RSI Zeus Mk II CL | Crossfield | C | Quantum Drive | 6.4 | 0.02071 | 309.0 | 203 |
| 792 | RSI Zeus Mk II CL | Spicule | A | Quantum Drive | 6.4 | 0.02071 | 309.0 | 274 |
| 793 | Aegis Retaliator | Yeager | B | Quantum Drive | 7 | 0.02289 | 305.8 | 224 |
| 794 | Anvil Paladin | Yeager | B | Quantum Drive | 7 | 0.02289 | 305.8 | 224 |
| 795 | RSI Constellation Mk IV Phoenix | Yeager | B | Quantum Drive | 7 | 0.02289 | 305.8 | 224 |
| 796 | Aegis Redeemer | Crossfield ★ | C | Quantum Drive | 6.3 | 0.02071 | 304.2 | 203 |
| 797 | Aegis Redeemer | Spicule | A | Quantum Drive | 6.3 | 0.02071 | 304.2 | 274 |
| 798 | Crusader A1 Spirit | Bolt | B | Quantum Drive | 5.9 | 0.01962 | 300.7 | 232 |
| 799 | Crusader Ares Star Fighter Inferno | Bolt | B | Quantum Drive | 5.9 | 0.01962 | 300.7 | 232 |
| 800 | Crusader Ares Star Fighter Ion | Bolt | B | Quantum Drive | 5.9 | 0.01962 | 300.7 | 232 |
| 801 | Crusader C1 Spirit | Bolt | B | Quantum Drive | 5.9 | 0.01962 | 300.7 | 232 |
| 802 | MISC Freelancer | Bolt | B | Quantum Drive | 5.9 | 0.01962 | 300.7 | 232 |
| 803 | MISC Freelancer MIS | Bolt | B | Quantum Drive | 5.9 | 0.01962 | 300.7 | 232 |
| 804 | Argo RAFT | XL-1 | A | Quantum Drive | 7.2 | 0.02398 | 300.3 | 264 |
| 805 | Drake Cutlass Steel | XL-1 | A | Quantum Drive | 7.2 | 0.02398 | 300.3 | 264 |
| 806 | Aegis Vanguard Harbinger | Nova | C | Quantum Drive | 5.5 | 0.01853 | 296.8 | 211 |
| 807 | Aegis Vanguard Sentinel | Nova ★ | C | Quantum Drive | 5.5 | 0.01853 | 296.8 | 211 |
| 808 | Aegis Vanguard Warden | Nova | C | Quantum Drive | 5.5 | 0.01853 | 296.8 | 211 |
| 809 | MISC Freelancer DUR | Yeager | B | Quantum Drive | 6.7 | 0.02289 | 292.7 | 224 |
| 810 | RSI Zeus Mk II ES | Yeager | B | Quantum Drive | 6.7 | 0.02289 | 292.7 | 224 |
| 811 | Aegis Retaliator | XL-1 | A | Quantum Drive | 7 | 0.02398 | 291.9 | 264 |
| 812 | Anvil Paladin | XL-1 | A | Quantum Drive | 7 | 0.02398 | 291.9 | 264 |
| 813 | RSI Constellation Mk IV Phoenix | XL-1 | A | Quantum Drive | 7 | 0.02398 | 291.9 | 264 |
| 814 | Crusader A1 Spirit | Crossfield | C | Quantum Drive | 5.9 | 0.02071 | 284.9 | 203 |
| 815 | Crusader A1 Spirit | Spicule | A | Quantum Drive | 5.9 | 0.02071 | 284.9 | 274 |
| 816 | Crusader Ares Star Fighter Inferno | Crossfield ★ | C | Quantum Drive | 5.9 | 0.02071 | 284.9 | 203 |
| 817 | Crusader Ares Star Fighter Inferno | Spicule | A | Quantum Drive | 5.9 | 0.02071 | 284.9 | 274 |
| 818 | Crusader Ares Star Fighter Ion | Crossfield ★ | C | Quantum Drive | 5.9 | 0.02071 | 284.9 | 203 |
| 819 | Crusader Ares Star Fighter Ion | Spicule | A | Quantum Drive | 5.9 | 0.02071 | 284.9 | 274 |
| 820 | Crusader C1 Spirit | Crossfield | C | Quantum Drive | 5.9 | 0.02071 | 284.9 | 203 |
| 821 | Crusader C1 Spirit | Spicule | A | Quantum Drive | 5.9 | 0.02071 | 284.9 | 274 |
| 822 | MISC Freelancer | Crossfield | C | Quantum Drive | 5.9 | 0.02071 | 284.9 | 203 |
| 823 | MISC Freelancer | Spicule | A | Quantum Drive | 5.9 | 0.02071 | 284.9 | 274 |
| 824 | MISC Freelancer MIS | Crossfield ★ | C | Quantum Drive | 5.9 | 0.02071 | 284.9 | 203 |
| 825 | MISC Freelancer MIS | Spicule | A | Quantum Drive | 5.9 | 0.02071 | 284.9 | 274 |
| 826 | Aegis Vanguard Harbinger | Bolt | B | Quantum Drive | 5.5 | 0.01962 | 280.3 | 232 |
| 827 | Aegis Vanguard Sentinel | Bolt | B | Quantum Drive | 5.5 | 0.01962 | 280.3 | 232 |
| 828 | Aegis Vanguard Warden | Bolt | B | Quantum Drive | 5.5 | 0.01962 | 280.3 | 232 |
| 829 | Argo MOLE | Yeager | B | Quantum Drive | 6.4 | 0.02289 | 279.6 | 224 |
| 830 | Argo MOTH | Yeager | B | Quantum Drive | 6.4 | 0.02289 | 279.6 | 224 |
| 831 | Argo SRV | Yeager | B | Quantum Drive | 6.4 | 0.02289 | 279.6 | 224 |
| 832 | MISC Freelancer MAX | Yeager | B | Quantum Drive | 6.4 | 0.02289 | 279.6 | 224 |
| 833 | RSI Zeus Mk II CL | Yeager | B | Quantum Drive | 6.4 | 0.02289 | 279.6 | 224 |
| 834 | MISC Freelancer DUR | XL-1 | A | Quantum Drive | 6.7 | 0.02398 | 279.4 | 264 |
| 835 | RSI Zeus Mk II ES | XL-1 | A | Quantum Drive | 6.7 | 0.02398 | 279.4 | 264 |
| 836 | Aegis Redeemer | Yeager | B | Quantum Drive | 6.3 | 0.02289 | 275.2 | 224 |
| 837 | Aegis Vanguard Hoplite | Nova | C | Quantum Drive | 5.1 | 0.01853 | 275.2 | 211 |
| 838 | Argo MOLE | XL-1 | A | Quantum Drive | 6.4 | 0.02398 | 266.9 | 264 |
| 839 | Argo MOTH | XL-1 | A | Quantum Drive | 6.4 | 0.02398 | 266.9 | 264 |
| 840 | Argo SRV | XL-1 | A | Quantum Drive | 6.4 | 0.02398 | 266.9 | 264 |
| 841 | MISC Freelancer MAX | XL-1 | A | Quantum Drive | 6.4 | 0.02398 | 266.9 | 264 |
| 842 | RSI Zeus Mk II CL | XL-1 | A | Quantum Drive | 6.4 | 0.02398 | 266.9 | 264 |
| 843 | Aegis Vanguard Harbinger | Crossfield | C | Quantum Drive | 5.5 | 0.02071 | 265.6 | 203 |
| 844 | Aegis Vanguard Harbinger | Spicule | A | Quantum Drive | 5.5 | 0.02071 | 265.6 | 274 |
| 845 | Aegis Vanguard Sentinel | Crossfield | C | Quantum Drive | 5.5 | 0.02071 | 265.6 | 203 |
| 846 | Aegis Vanguard Sentinel | Spicule | A | Quantum Drive | 5.5 | 0.02071 | 265.6 | 274 |
| 847 | Aegis Vanguard Warden | Crossfield ★ | C | Quantum Drive | 5.5 | 0.02071 | 265.6 | 203 |
| 848 | Aegis Vanguard Warden | Spicule | A | Quantum Drive | 5.5 | 0.02071 | 265.6 | 274 |
| 849 | Aegis Redeemer | XL-1 | A | Quantum Drive | 6.3 | 0.02398 | 262.7 | 264 |
| 850 | Aegis Vanguard Hoplite | Bolt | B | Quantum Drive | 5.1 | 0.01962 | 259.9 | 232 |
| 851 | Crusader A1 Spirit | Yeager ★ | B | Quantum Drive | 5.9 | 0.02289 | 257.8 | 224 |
| 852 | Crusader Ares Star Fighter Inferno | Yeager | B | Quantum Drive | 5.9 | 0.02289 | 257.8 | 224 |
| 853 | Crusader Ares Star Fighter Ion | Yeager | B | Quantum Drive | 5.9 | 0.02289 | 257.8 | 224 |
| 854 | Crusader C1 Spirit | Yeager ★ | B | Quantum Drive | 5.9 | 0.02289 | 257.8 | 224 |
| 855 | MISC Freelancer | Yeager | B | Quantum Drive | 5.9 | 0.02289 | 257.8 | 224 |
| 856 | MISC Freelancer MIS | Yeager | B | Quantum Drive | 5.9 | 0.02289 | 257.8 | 224 |
| 857 | Drake Cutlass Black | Nova | C | Quantum Drive | 4.6 | 0.01853 | 248.2 | 211 |
| 858 | Drake Cutlass Blue | Nova | C | Quantum Drive | 4.6 | 0.01853 | 248.2 | 211 |
| 859 | Drake Cutlass Red | Nova | C | Quantum Drive | 4.6 | 0.01853 | 248.2 | 211 |
| 860 | Esperia Stinger | Nova | C | Quantum Drive | 4.6 | 0.01853 | 248.2 | 211 |
| 861 | Mirai Guardian | Nova | C | Quantum Drive | 4.6 | 0.01853 | 248.2 | 211 |
| 862 | Mirai Guardian MX | Nova | C | Quantum Drive | 4.6 | 0.01853 | 248.2 | 211 |
| 863 | Origin M80 | Nova | C | Quantum Drive | 4.6 | 0.01853 | 248.2 | 211 |
| 864 | Aegis Vanguard Hoplite | Crossfield ★ | C | Quantum Drive | 5.1 | 0.02071 | 246.3 | 203 |
| 865 | Aegis Vanguard Hoplite | Spicule | A | Quantum Drive | 5.1 | 0.02071 | 246.3 | 274 |
| 866 | Crusader A1 Spirit | XL-1 | A | Quantum Drive | 5.9 | 0.02398 | 246.0 | 264 |
| 867 | Crusader Ares Star Fighter Inferno | XL-1 | A | Quantum Drive | 5.9 | 0.02398 | 246.0 | 264 |
| 868 | Crusader Ares Star Fighter Ion | XL-1 | A | Quantum Drive | 5.9 | 0.02398 | 246.0 | 264 |
| 869 | Crusader C1 Spirit | XL-1 | A | Quantum Drive | 5.9 | 0.02398 | 246.0 | 264 |
| 870 | MISC Freelancer | XL-1 | A | Quantum Drive | 5.9 | 0.02398 | 246.0 | 264 |
| 871 | MISC Freelancer MIS | XL-1 | A | Quantum Drive | 5.9 | 0.02398 | 246.0 | 264 |
| 872 | Aegis Vanguard Harbinger | Yeager ★ | B | Quantum Drive | 5.5 | 0.02289 | 240.3 | 224 |
| 873 | Aegis Vanguard Sentinel | Yeager | B | Quantum Drive | 5.5 | 0.02289 | 240.3 | 224 |
| 874 | Aegis Vanguard Warden | Yeager | B | Quantum Drive | 5.5 | 0.02289 | 240.3 | 224 |
| 875 | Drake Cutlass Black | Bolt | B | Quantum Drive | 4.6 | 0.01962 | 234.5 | 232 |
| 876 | Drake Cutlass Blue | Bolt | B | Quantum Drive | 4.6 | 0.01962 | 234.5 | 232 |
| 877 | Drake Cutlass Red | Bolt | B | Quantum Drive | 4.6 | 0.01962 | 234.5 | 232 |
| 878 | Esperia Stinger | Bolt | B | Quantum Drive | 4.6 | 0.01962 | 234.5 | 232 |
| 879 | Mirai Guardian | Bolt | B | Quantum Drive | 4.6 | 0.01962 | 234.5 | 232 |
| 880 | Mirai Guardian MX | Bolt | B | Quantum Drive | 4.6 | 0.01962 | 234.5 | 232 |
| 881 | Origin M80 | Bolt | B | Quantum Drive | 4.6 | 0.01962 | 234.5 | 232 |
| 882 | Aegis Vanguard Harbinger | XL-1 | A | Quantum Drive | 5.5 | 0.02398 | 229.4 | 264 |
| 883 | Aegis Vanguard Sentinel | XL-1 | A | Quantum Drive | 5.5 | 0.02398 | 229.4 | 264 |
| 884 | Aegis Vanguard Warden | XL-1 | A | Quantum Drive | 5.5 | 0.02398 | 229.4 | 264 |
| 885 | Aegis Vanguard Hoplite | Yeager | B | Quantum Drive | 5.1 | 0.02289 | 222.8 | 224 |
| 886 | Drake Cutlass Black | Crossfield | C | Quantum Drive | 4.6 | 0.02071 | 222.1 | 203 |
| 887 | Drake Cutlass Black | Spicule | A | Quantum Drive | 4.6 | 0.02071 | 222.1 | 274 |
| 888 | Drake Cutlass Blue | Crossfield | C | Quantum Drive | 4.6 | 0.02071 | 222.1 | 203 |
| 889 | Drake Cutlass Blue | Spicule | A | Quantum Drive | 4.6 | 0.02071 | 222.1 | 274 |
| 890 | Drake Cutlass Red | Crossfield | C | Quantum Drive | 4.6 | 0.02071 | 222.1 | 203 |
| 891 | Drake Cutlass Red | Spicule | A | Quantum Drive | 4.6 | 0.02071 | 222.1 | 274 |
| 892 | Esperia Stinger | Crossfield | C | Quantum Drive | 4.6 | 0.02071 | 222.1 | 203 |
| 893 | Esperia Stinger | Spicule | A | Quantum Drive | 4.6 | 0.02071 | 222.1 | 274 |
| 894 | Mirai Guardian | Crossfield ★ | C | Quantum Drive | 4.6 | 0.02071 | 222.1 | 203 |
| 895 | Mirai Guardian | Spicule | A | Quantum Drive | 4.6 | 0.02071 | 222.1 | 274 |
| 896 | Mirai Guardian MX | Crossfield ★ | C | Quantum Drive | 4.6 | 0.02071 | 222.1 | 203 |
| 897 | Mirai Guardian MX | Spicule | A | Quantum Drive | 4.6 | 0.02071 | 222.1 | 274 |
| 898 | Origin M80 | Crossfield | C | Quantum Drive | 4.6 | 0.02071 | 222.1 | 203 |
| 899 | Origin M80 | Spicule | A | Quantum Drive | 4.6 | 0.02071 | 222.1 | 274 |
| 900 | Grey's Shiv | Nova | C | Quantum Drive | 4.1 | 0.01853 | 221.3 | 211 |
| 901 | Aegis Vanguard Hoplite | XL-1 | A | Quantum Drive | 5.1 | 0.02398 | 212.7 | 264 |
| 902 | Grey's Shiv | Bolt | B | Quantum Drive | 4.1 | 0.01962 | 209.0 | 232 |
| 903 | Drake Cutlass Black | Yeager | B | Quantum Drive | 4.6 | 0.02289 | 201.0 | 224 |
| 904 | Drake Cutlass Blue | Yeager | B | Quantum Drive | 4.6 | 0.02289 | 201.0 | 224 |
| 905 | Drake Cutlass Red | Yeager | B | Quantum Drive | 4.6 | 0.02289 | 201.0 | 224 |
| 906 | Esperia Stinger | Yeager | B | Quantum Drive | 4.6 | 0.02289 | 201.0 | 224 |
| 907 | Mirai Guardian | Yeager | B | Quantum Drive | 4.6 | 0.02289 | 201.0 | 224 |
| 908 | Mirai Guardian MX | Yeager | B | Quantum Drive | 4.6 | 0.02289 | 201.0 | 224 |
| 909 | Origin M80 | Yeager | B | Quantum Drive | 4.6 | 0.02289 | 201.0 | 224 |
| 910 | Grey's Shiv | Crossfield | C | Quantum Drive | 4.1 | 0.02071 | 198.0 | 203 |
| 911 | Grey's Shiv | Spicule | A | Quantum Drive | 4.1 | 0.02071 | 198.0 | 274 |
| 912 | Drake Cutlass Black | XL-1 | A | Quantum Drive | 4.6 | 0.02398 | 191.8 | 264 |
| 913 | Drake Cutlass Blue | XL-1 | A | Quantum Drive | 4.6 | 0.02398 | 191.8 | 264 |
| 914 | Drake Cutlass Red | XL-1 | A | Quantum Drive | 4.6 | 0.02398 | 191.8 | 264 |
| 915 | Esperia Stinger | XL-1 | A | Quantum Drive | 4.6 | 0.02398 | 191.8 | 264 |
| 916 | Mirai Guardian | XL-1 | A | Quantum Drive | 4.6 | 0.02398 | 191.8 | 264 |
| 917 | Mirai Guardian MX | XL-1 | A | Quantum Drive | 4.6 | 0.02398 | 191.8 | 264 |
| 918 | Origin M80 | XL-1 | A | Quantum Drive | 4.6 | 0.02398 | 191.8 | 264 |
| 919 | Grey's Shiv | Yeager | B | Quantum Drive | 4.1 | 0.02289 | 179.1 | 224 |
| 920 | Grey's Shiv | XL-1 | A | Quantum Drive | 4.1 | 0.02398 | 171.0 | 264 |

## Quantum drive size 3 (12 ships, 180 combinations)

| # | Ship | Quantum drive | Grade | Class | Tank SCU | SCU/Gm | Range Gm | Speed Mm/s |
|--|--|--|--|--|--|--|--|--|
| 1 | Aegis Reclaimer | Agni | B | Quantum Drive | 21.8 | 0.036064 | 604.5 | 586 |
| 2 | Anvil Carrack | Agni | B | Quantum Drive | 20.9 | 0.036064 | 579.5 | 586 |
| 3 | Crusader A2 Hercules Starlifter | Agni | B | Quantum Drive | 20.9 | 0.036064 | 579.5 | 586 |
| 4 | Crusader C2 Hercules Starlifter | Agni | B | Quantum Drive | 20.9 | 0.036064 | 579.5 | 586 |
| 5 | Crusader M2 Hercules Starlifter | Agni | B | Quantum Drive | 20.9 | 0.036064 | 579.5 | 586 |
| 6 | Drake Ironclad | Agni | B | Quantum Drive | 20.9 | 0.036064 | 579.5 | 586 |
| 7 | Drake Ironclad Assault | Agni | B | Quantum Drive | 20.9 | 0.036064 | 579.5 | 586 |
| 8 | Aegis Reclaimer | Kama ★ | C | Quantum Drive | 21.8 | 0.03864 | 564.2 | 532 |
| 9 | RSI Perseus | Agni | B | Quantum Drive | 19.8 | 0.036064 | 549.0 | 586 |
| 10 | Aegis Reclaimer | Vesta | D | Quantum Drive | 21.8 | 0.039928 | 546.0 | 479 |
| 11 | Anvil Carrack | Kama ★ | C | Quantum Drive | 20.9 | 0.03864 | 540.9 | 532 |
| 12 | Crusader A2 Hercules Starlifter | Kama | C | Quantum Drive | 20.9 | 0.03864 | 540.9 | 532 |
| 13 | Crusader C2 Hercules Starlifter | Kama ★ | C | Quantum Drive | 20.9 | 0.03864 | 540.9 | 532 |
| 14 | Crusader M2 Hercules Starlifter | Kama | C | Quantum Drive | 20.9 | 0.03864 | 540.9 | 532 |
| 15 | Drake Ironclad | Kama ★ | C | Quantum Drive | 20.9 | 0.03864 | 540.9 | 532 |
| 16 | Drake Ironclad Assault | Kama ★ | C | Quantum Drive | 20.9 | 0.03864 | 540.9 | 532 |
| 17 | Aegis Tiburon | Agni | B | Quantum Drive | 19 | 0.036064 | 526.8 | 586 |
| 18 | MISC Starfarer | Agni | B | Quantum Drive | 19 | 0.036064 | 526.8 | 586 |
| 19 | MISC Starfarer Gemini | Agni | B | Quantum Drive | 19 | 0.036064 | 526.8 | 586 |
| 20 | Anvil Carrack | Vesta | D | Quantum Drive | 20.9 | 0.039928 | 523.4 | 479 |
| 21 | Crusader A2 Hercules Starlifter | Vesta | D | Quantum Drive | 20.9 | 0.039928 | 523.4 | 479 |
| 22 | Crusader C2 Hercules Starlifter | Vesta | D | Quantum Drive | 20.9 | 0.039928 | 523.4 | 479 |
| 23 | Crusader M2 Hercules Starlifter | Vesta | D | Quantum Drive | 20.9 | 0.039928 | 523.4 | 479 |
| 24 | Drake Ironclad | Vesta | D | Quantum Drive | 20.9 | 0.039928 | 523.4 | 479 |
| 25 | Drake Ironclad Assault | Vesta | D | Quantum Drive | 20.9 | 0.039928 | 523.4 | 479 |
| 26 | Drake Caterpillar | Agni | B | Quantum Drive | 18.8 | 0.036064 | 521.3 | 586 |
| 27 | RSI Perseus | Kama | C | Quantum Drive | 19.8 | 0.03864 | 512.4 | 532 |
| 28 | RSI Perseus | Vesta | D | Quantum Drive | 19.8 | 0.039928 | 495.9 | 479 |
| 29 | Aegis Tiburon | Kama | C | Quantum Drive | 19 | 0.03864 | 491.7 | 532 |
| 30 | MISC Starfarer | Kama ★ | C | Quantum Drive | 19 | 0.03864 | 491.7 | 532 |
| 31 | MISC Starfarer Gemini | Kama | C | Quantum Drive | 19 | 0.03864 | 491.7 | 532 |
| 32 | Drake Caterpillar | Kama | C | Quantum Drive | 18.8 | 0.03864 | 486.5 | 532 |
| 33 | Aegis Tiburon | Vesta | D | Quantum Drive | 19 | 0.039928 | 475.9 | 479 |
| 34 | MISC Starfarer | Vesta | D | Quantum Drive | 19 | 0.039928 | 475.9 | 479 |
| 35 | MISC Starfarer Gemini | Vesta | D | Quantum Drive | 19 | 0.039928 | 475.9 | 479 |
| 36 | Drake Caterpillar | Vesta | D | Quantum Drive | 18.8 | 0.039928 | 470.8 | 479 |
| 37 | Aegis Reclaimer | Erebos | A | Quantum Drive | 21.8 | 0.049588 | 439.6 | 629 |
| 38 | Aegis Reclaimer | Echo | D | Quantum Drive | 21.8 | 0.049588 | 439.6 | 457 |
| 39 | Anvil Carrack | Erebos | A | Quantum Drive | 20.9 | 0.049588 | 421.5 | 629 |
| 40 | Anvil Carrack | Echo | D | Quantum Drive | 20.9 | 0.049588 | 421.5 | 457 |
| 41 | Crusader A2 Hercules Starlifter | Erebos | A | Quantum Drive | 20.9 | 0.049588 | 421.5 | 629 |
| 42 | Crusader A2 Hercules Starlifter | Echo | D | Quantum Drive | 20.9 | 0.049588 | 421.5 | 457 |
| 43 | Crusader C2 Hercules Starlifter | Erebos | A | Quantum Drive | 20.9 | 0.049588 | 421.5 | 629 |
| 44 | Crusader C2 Hercules Starlifter | Echo | D | Quantum Drive | 20.9 | 0.049588 | 421.5 | 457 |
| 45 | Crusader M2 Hercules Starlifter | Erebos | A | Quantum Drive | 20.9 | 0.049588 | 421.5 | 629 |
| 46 | Crusader M2 Hercules Starlifter | Echo | D | Quantum Drive | 20.9 | 0.049588 | 421.5 | 457 |
| 47 | Drake Ironclad | Erebos | A | Quantum Drive | 20.9 | 0.049588 | 421.5 | 629 |
| 48 | Drake Ironclad | Echo | D | Quantum Drive | 20.9 | 0.049588 | 421.5 | 457 |
| 49 | Drake Ironclad Assault | Erebos | A | Quantum Drive | 20.9 | 0.049588 | 421.5 | 629 |
| 50 | Drake Ironclad Assault | Echo | D | Quantum Drive | 20.9 | 0.049588 | 421.5 | 457 |
| 51 | Aegis Reclaimer | Tyche | B | Quantum Drive | 21.8 | 0.054096 | 403.0 | 532 |
| 52 | RSI Perseus | Erebos | A | Quantum Drive | 19.8 | 0.049588 | 399.3 | 629 |
| 53 | RSI Perseus | Echo | D | Quantum Drive | 19.8 | 0.049588 | 399.3 | 457 |
| 54 | Anvil Carrack | Tyche | B | Quantum Drive | 20.9 | 0.054096 | 386.4 | 532 |
| 55 | Crusader A2 Hercules Starlifter | Tyche | B | Quantum Drive | 20.9 | 0.054096 | 386.4 | 532 |
| 56 | Crusader C2 Hercules Starlifter | Tyche | B | Quantum Drive | 20.9 | 0.054096 | 386.4 | 532 |
| 57 | Crusader M2 Hercules Starlifter | Tyche | B | Quantum Drive | 20.9 | 0.054096 | 386.4 | 532 |
| 58 | Drake Ironclad | Tyche | B | Quantum Drive | 20.9 | 0.054096 | 386.4 | 532 |
| 59 | Drake Ironclad Assault | Tyche | B | Quantum Drive | 20.9 | 0.054096 | 386.4 | 532 |
| 60 | Aegis Tiburon | Erebos | A | Quantum Drive | 19 | 0.049588 | 383.2 | 629 |
| 61 | Aegis Tiburon | Echo | D | Quantum Drive | 19 | 0.049588 | 383.2 | 457 |
| 62 | MISC Starfarer | Erebos | A | Quantum Drive | 19 | 0.049588 | 383.2 | 629 |
| 63 | MISC Starfarer | Echo | D | Quantum Drive | 19 | 0.049588 | 383.2 | 457 |
| 64 | MISC Starfarer Gemini | Erebos | A | Quantum Drive | 19 | 0.049588 | 383.2 | 629 |
| 65 | MISC Starfarer Gemini | Echo | D | Quantum Drive | 19 | 0.049588 | 383.2 | 457 |
| 66 | Drake Caterpillar | Erebos | A | Quantum Drive | 18.8 | 0.049588 | 379.1 | 629 |
| 67 | Drake Caterpillar | Echo | D | Quantum Drive | 18.8 | 0.049588 | 379.1 | 457 |
| 68 | RSI Perseus | Tyche | B | Quantum Drive | 19.8 | 0.054096 | 366.0 | 532 |
| 69 | Aegis Reclaimer | Metis | C | Quantum Drive | 21.8 | 0.059892 | 364.0 | 484 |
| 70 | Aegis Reclaimer | Ranger | B | Quantum Drive | 21.8 | 0.06118 | 356.3 | 506 |
| 71 | Aegis Tiburon | Tyche | B | Quantum Drive | 19 | 0.054096 | 351.2 | 532 |
| 72 | MISC Starfarer | Tyche | B | Quantum Drive | 19 | 0.054096 | 351.2 | 532 |
| 73 | MISC Starfarer Gemini | Tyche | B | Quantum Drive | 19 | 0.054096 | 351.2 | 532 |
| 74 | Anvil Carrack | Metis | C | Quantum Drive | 20.9 | 0.059892 | 349.0 | 484 |
| 75 | Crusader A2 Hercules Starlifter | Metis | C | Quantum Drive | 20.9 | 0.059892 | 349.0 | 484 |
| 76 | Crusader C2 Hercules Starlifter | Metis | C | Quantum Drive | 20.9 | 0.059892 | 349.0 | 484 |
| 77 | Crusader M2 Hercules Starlifter | Metis | C | Quantum Drive | 20.9 | 0.059892 | 349.0 | 484 |
| 78 | Drake Ironclad | Metis | C | Quantum Drive | 20.9 | 0.059892 | 349.0 | 484 |
| 79 | Drake Ironclad Assault | Metis | C | Quantum Drive | 20.9 | 0.059892 | 349.0 | 484 |
| 80 | Drake Caterpillar | Tyche | B | Quantum Drive | 18.8 | 0.054096 | 347.5 | 532 |
| 81 | Anvil Carrack | Ranger | B | Quantum Drive | 20.9 | 0.06118 | 341.6 | 506 |
| 82 | Crusader A2 Hercules Starlifter | Ranger | B | Quantum Drive | 20.9 | 0.06118 | 341.6 | 506 |
| 83 | Crusader C2 Hercules Starlifter | Ranger | B | Quantum Drive | 20.9 | 0.06118 | 341.6 | 506 |
| 84 | Crusader M2 Hercules Starlifter | Ranger | B | Quantum Drive | 20.9 | 0.06118 | 341.6 | 506 |
| 85 | Drake Ironclad | Ranger | B | Quantum Drive | 20.9 | 0.06118 | 341.6 | 506 |
| 86 | Drake Ironclad Assault | Ranger | B | Quantum Drive | 20.9 | 0.06118 | 341.6 | 506 |
| 87 | Aegis Reclaimer | Wanderer | C | Quantum Drive | 21.8 | 0.0644 | 338.5 | 460 |
| 88 | RSI Perseus | Metis | C | Quantum Drive | 19.8 | 0.059892 | 330.6 | 484 |
| 89 | Aegis Reclaimer | Drifter | D | Quantum Drive | 21.8 | 0.066332 | 328.6 | 414 |
| 90 | Anvil Carrack | Wanderer | C | Quantum Drive | 20.9 | 0.0644 | 324.5 | 460 |
| 91 | Crusader A2 Hercules Starlifter | Wanderer | C | Quantum Drive | 20.9 | 0.0644 | 324.5 | 460 |
| 92 | Crusader C2 Hercules Starlifter | Wanderer | C | Quantum Drive | 20.9 | 0.0644 | 324.5 | 460 |
| 93 | Crusader M2 Hercules Starlifter | Wanderer | C | Quantum Drive | 20.9 | 0.0644 | 324.5 | 460 |
| 94 | Drake Ironclad | Wanderer | C | Quantum Drive | 20.9 | 0.0644 | 324.5 | 460 |
| 95 | Drake Ironclad Assault | Wanderer | C | Quantum Drive | 20.9 | 0.0644 | 324.5 | 460 |
| 96 | RSI Perseus | Ranger | B | Quantum Drive | 19.8 | 0.06118 | 323.6 | 506 |
| 97 | Aegis Tiburon | Metis | C | Quantum Drive | 19 | 0.059892 | 317.2 | 484 |
| 98 | MISC Starfarer | Metis | C | Quantum Drive | 19 | 0.059892 | 317.2 | 484 |
| 99 | MISC Starfarer Gemini | Metis | C | Quantum Drive | 19 | 0.059892 | 317.2 | 484 |
| 100 | Anvil Carrack | Drifter | D | Quantum Drive | 20.9 | 0.066332 | 315.1 | 414 |
| 101 | Crusader A2 Hercules Starlifter | Drifter | D | Quantum Drive | 20.9 | 0.066332 | 315.1 | 414 |
| 102 | Crusader C2 Hercules Starlifter | Drifter | D | Quantum Drive | 20.9 | 0.066332 | 315.1 | 414 |
| 103 | Crusader M2 Hercules Starlifter | Drifter | D | Quantum Drive | 20.9 | 0.066332 | 315.1 | 414 |
| 104 | Drake Ironclad | Drifter | D | Quantum Drive | 20.9 | 0.066332 | 315.1 | 414 |
| 105 | Drake Ironclad Assault | Drifter | D | Quantum Drive | 20.9 | 0.066332 | 315.1 | 414 |
| 106 | Drake Caterpillar | Metis | C | Quantum Drive | 18.8 | 0.059892 | 313.9 | 484 |
| 107 | Aegis Reclaimer | Fissure | C | Quantum Drive | 21.8 | 0.070196 | 310.6 | 508 |
| 108 | Aegis Tiburon | Ranger | B | Quantum Drive | 19 | 0.06118 | 310.6 | 506 |
| 109 | MISC Starfarer | Ranger | B | Quantum Drive | 19 | 0.06118 | 310.6 | 506 |
| 110 | MISC Starfarer Gemini | Ranger | B | Quantum Drive | 19 | 0.06118 | 310.6 | 506 |
| 111 | RSI Perseus | Wanderer | C | Quantum Drive | 19.8 | 0.0644 | 307.5 | 460 |
| 112 | Drake Caterpillar | Ranger | B | Quantum Drive | 18.8 | 0.06118 | 307.3 | 506 |
| 113 | RSI Perseus | Drifter | D | Quantum Drive | 19.8 | 0.066332 | 298.5 | 414 |
| 114 | Anvil Carrack | Fissure | C | Quantum Drive | 20.9 | 0.070196 | 297.7 | 508 |
| 115 | Crusader A2 Hercules Starlifter | Fissure | C | Quantum Drive | 20.9 | 0.070196 | 297.7 | 508 |
| 116 | Crusader C2 Hercules Starlifter | Fissure | C | Quantum Drive | 20.9 | 0.070196 | 297.7 | 508 |
| 117 | Crusader M2 Hercules Starlifter | Fissure | C | Quantum Drive | 20.9 | 0.070196 | 297.7 | 508 |
| 118 | Drake Ironclad | Fissure | C | Quantum Drive | 20.9 | 0.070196 | 297.7 | 508 |
| 119 | Drake Ironclad Assault | Fissure | C | Quantum Drive | 20.9 | 0.070196 | 297.7 | 508 |
| 120 | Aegis Tiburon | Wanderer | C | Quantum Drive | 19 | 0.0644 | 295.0 | 460 |
| 121 | MISC Starfarer | Wanderer | C | Quantum Drive | 19 | 0.0644 | 295.0 | 460 |
| 122 | MISC Starfarer Gemini | Wanderer | C | Quantum Drive | 19 | 0.0644 | 295.0 | 460 |
| 123 | Drake Caterpillar | Wanderer | C | Quantum Drive | 18.8 | 0.0644 | 291.9 | 460 |
| 124 | Aegis Reclaimer | Impulse | B | Quantum Drive | 21.8 | 0.074704 | 291.8 | 559 |
| 125 | Aegis Tiburon | Drifter | D | Quantum Drive | 19 | 0.066332 | 286.4 | 414 |
| 126 | MISC Starfarer | Drifter | D | Quantum Drive | 19 | 0.066332 | 286.4 | 414 |
| 127 | MISC Starfarer Gemini | Drifter | D | Quantum Drive | 19 | 0.066332 | 286.4 | 414 |
| 128 | Drake Caterpillar | Drifter | D | Quantum Drive | 18.8 | 0.066332 | 283.4 | 414 |
| 129 | RSI Perseus | Fissure | C | Quantum Drive | 19.8 | 0.070196 | 282.1 | 508 |
| 130 | Anvil Carrack | Impulse | B | Quantum Drive | 20.9 | 0.074704 | 279.8 | 559 |
| 131 | Crusader A2 Hercules Starlifter | Impulse | B | Quantum Drive | 20.9 | 0.074704 | 279.8 | 559 |
| 132 | Crusader C2 Hercules Starlifter | Impulse | B | Quantum Drive | 20.9 | 0.074704 | 279.8 | 559 |
| 133 | Crusader M2 Hercules Starlifter | Impulse | B | Quantum Drive | 20.9 | 0.074704 | 279.8 | 559 |
| 134 | Drake Ironclad | Impulse | B | Quantum Drive | 20.9 | 0.074704 | 279.8 | 559 |
| 135 | Drake Ironclad Assault | Impulse | B | Quantum Drive | 20.9 | 0.074704 | 279.8 | 559 |
| 136 | Aegis Tiburon | Fissure | C | Quantum Drive | 19 | 0.070196 | 270.7 | 508 |
| 137 | MISC Starfarer | Fissure | C | Quantum Drive | 19 | 0.070196 | 270.7 | 508 |
| 138 | MISC Starfarer Gemini | Fissure | C | Quantum Drive | 19 | 0.070196 | 270.7 | 508 |
| 139 | Drake Caterpillar | Fissure | C | Quantum Drive | 18.8 | 0.070196 | 267.8 | 508 |
| 140 | RSI Perseus | Impulse | B | Quantum Drive | 19.8 | 0.074704 | 265.0 | 559 |
| 141 | Aegis Tiburon | Impulse | B | Quantum Drive | 19 | 0.074704 | 254.3 | 559 |
| 142 | MISC Starfarer | Impulse | B | Quantum Drive | 19 | 0.074704 | 254.3 | 559 |
| 143 | MISC Starfarer Gemini | Impulse | B | Quantum Drive | 19 | 0.074704 | 254.3 | 559 |
| 144 | Drake Caterpillar | Impulse | B | Quantum Drive | 18.8 | 0.074704 | 251.7 | 559 |
| 145 | Aegis Reclaimer | Pontes | C | Quantum Drive | 21.8 | 0.12236 | 178.2 | 392 |
| 146 | Anvil Carrack | Pontes | C | Quantum Drive | 20.9 | 0.12236 | 170.8 | 392 |
| 147 | Crusader A2 Hercules Starlifter | Pontes ★ | C | Quantum Drive | 20.9 | 0.12236 | 170.8 | 392 |
| 148 | Crusader C2 Hercules Starlifter | Pontes | C | Quantum Drive | 20.9 | 0.12236 | 170.8 | 392 |
| 149 | Crusader M2 Hercules Starlifter | Pontes ★ | C | Quantum Drive | 20.9 | 0.12236 | 170.8 | 392 |
| 150 | Drake Ironclad | Pontes | C | Quantum Drive | 20.9 | 0.12236 | 170.8 | 392 |
| 151 | Drake Ironclad Assault | Pontes | C | Quantum Drive | 20.9 | 0.12236 | 170.8 | 392 |
| 152 | RSI Perseus | Pontes ★ | C | Quantum Drive | 19.8 | 0.12236 | 161.8 | 392 |
| 153 | Aegis Reclaimer | Balandin | B | Quantum Drive | 21.8 | 0.13524 | 161.2 | 431 |
| 154 | Aegis Tiburon | Pontes ★ | C | Quantum Drive | 19 | 0.12236 | 155.3 | 392 |
| 155 | MISC Starfarer | Pontes | C | Quantum Drive | 19 | 0.12236 | 155.3 | 392 |
| 156 | MISC Starfarer Gemini | Pontes ★ | C | Quantum Drive | 19 | 0.12236 | 155.3 | 392 |
| 157 | Anvil Carrack | Balandin | B | Quantum Drive | 20.9 | 0.13524 | 154.5 | 431 |
| 158 | Crusader A2 Hercules Starlifter | Balandin | B | Quantum Drive | 20.9 | 0.13524 | 154.5 | 431 |
| 159 | Crusader C2 Hercules Starlifter | Balandin | B | Quantum Drive | 20.9 | 0.13524 | 154.5 | 431 |
| 160 | Crusader M2 Hercules Starlifter | Balandin | B | Quantum Drive | 20.9 | 0.13524 | 154.5 | 431 |
| 161 | Drake Ironclad | Balandin | B | Quantum Drive | 20.9 | 0.13524 | 154.5 | 431 |
| 162 | Drake Ironclad Assault | Balandin | B | Quantum Drive | 20.9 | 0.13524 | 154.5 | 431 |
| 163 | Aegis Reclaimer | TS-2 | A | Quantum Drive | 21.8 | 0.14168 | 153.9 | 510 |
| 164 | Drake Caterpillar | Pontes ★ | C | Quantum Drive | 18.8 | 0.12236 | 153.6 | 392 |
| 165 | Anvil Carrack | TS-2 | A | Quantum Drive | 20.9 | 0.14168 | 147.5 | 510 |
| 166 | Crusader A2 Hercules Starlifter | TS-2 | A | Quantum Drive | 20.9 | 0.14168 | 147.5 | 510 |
| 167 | Crusader C2 Hercules Starlifter | TS-2 | A | Quantum Drive | 20.9 | 0.14168 | 147.5 | 510 |
| 168 | Crusader M2 Hercules Starlifter | TS-2 | A | Quantum Drive | 20.9 | 0.14168 | 147.5 | 510 |
| 169 | Drake Ironclad | TS-2 | A | Quantum Drive | 20.9 | 0.14168 | 147.5 | 510 |
| 170 | Drake Ironclad Assault | TS-2 | A | Quantum Drive | 20.9 | 0.14168 | 147.5 | 510 |
| 171 | RSI Perseus | Balandin | B | Quantum Drive | 19.8 | 0.13524 | 146.4 | 431 |
| 172 | Aegis Tiburon | Balandin | B | Quantum Drive | 19 | 0.13524 | 140.5 | 431 |
| 173 | MISC Starfarer | Balandin | B | Quantum Drive | 19 | 0.13524 | 140.5 | 431 |
| 174 | MISC Starfarer Gemini | Balandin | B | Quantum Drive | 19 | 0.13524 | 140.5 | 431 |
| 175 | RSI Perseus | TS-2 | A | Quantum Drive | 19.8 | 0.14168 | 139.8 | 510 |
| 176 | Drake Caterpillar | Balandin | B | Quantum Drive | 18.8 | 0.13524 | 139.0 | 431 |
| 177 | Aegis Tiburon | TS-2 | A | Quantum Drive | 19 | 0.14168 | 134.1 | 510 |
| 178 | MISC Starfarer | TS-2 | A | Quantum Drive | 19 | 0.14168 | 134.1 | 510 |
| 179 | MISC Starfarer Gemini | TS-2 | A | Quantum Drive | 19 | 0.14168 | 134.1 | 510 |
| 180 | Drake Caterpillar | TS-2 | A | Quantum Drive | 18.8 | 0.14168 | 132.7 | 510 |

## Quantum drive size 4 (1 ships, 2 combinations)

| # | Ship | Quantum drive | Grade | Class | Tank SCU | SCU/Gm | Range Gm | Speed Mm/s |
|--|--|--|--|--|--|--|--|--|
| 1 | Origin 890 Jump | Allegro ★ | A | Quantum Drive | 33.1 | 0.0613 | 540.0 | 1263 |
| 2 | Origin 890 Jump | Frontline | A | Quantum Drive | 33.1 | 0.0613 | 540.0 | 974 |
