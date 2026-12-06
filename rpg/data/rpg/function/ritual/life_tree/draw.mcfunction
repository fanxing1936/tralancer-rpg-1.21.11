# 生命之树的微光（每十刻，as/at 阵心）
particle dust{color:[1.00,0.98,0.88],scale:0.60} ^0.000 ^0.12 ^-3.600 0.20 0.02 0.20 0 1
particle dust{color:[0.62,0.64,0.68],scale:0.60} ^1.450 ^0.12 ^-2.550 0.20 0.02 0.20 0 1
particle dust{color:[0.08,0.08,0.10],scale:0.60} ^-1.450 ^0.12 ^-2.550 0.20 0.02 0.20 0 1
particle dust{color:[0.12,0.52,0.82],scale:0.60} ^1.450 ^0.12 ^-0.860 0.20 0.02 0.20 0 1
particle dust{color:[0.78,0.15,0.18],scale:0.60} ^-1.450 ^0.12 ^-0.860 0.20 0.02 0.20 0 1
particle dust{color:[0.96,0.78,0.23],scale:0.60} ^0.000 ^0.12 ^0.000 0.20 0.02 0.20 0 1
particle dust{color:[0.25,0.68,0.28],scale:0.60} ^1.450 ^0.12 ^1.280 0.20 0.02 0.20 0 1
particle dust{color:[0.92,0.38,0.16],scale:0.60} ^-1.450 ^0.12 ^1.280 0.20 0.02 0.20 0 1
particle dust{color:[0.52,0.22,0.68],scale:0.60} ^0.000 ^0.12 ^2.430 0.20 0.02 0.20 0 1
particle dust{color:[0.48,0.27,0.19],scale:0.60} ^0.000 ^0.12 ^3.860 0.20 0.02 0.20 0 1

# 已归位源质获得额外辉光，染料本体由 item_display 平放在圆心。
# FILLED kether
execute if entity @s[tag=rpg.lt.kether] run particle end_rod ^0.000 ^0.105 ^-3.600 0.18 0.02 0.18 0.01 3
execute if entity @s[tag=rpg.lt.kether] run particle enchant ^0.000 ^0.085 ^-3.600 0.30 0.02 0.30 0.02 4
# FILLED chokmah
execute if entity @s[tag=rpg.lt.chokmah] run particle end_rod ^1.450 ^0.105 ^-2.550 0.18 0.02 0.18 0.01 3
execute if entity @s[tag=rpg.lt.chokmah] run particle enchant ^1.450 ^0.085 ^-2.550 0.30 0.02 0.30 0.02 4
# FILLED binah
execute if entity @s[tag=rpg.lt.binah] run particle end_rod ^-1.450 ^0.105 ^-2.550 0.18 0.02 0.18 0.01 3
execute if entity @s[tag=rpg.lt.binah] run particle enchant ^-1.450 ^0.085 ^-2.550 0.30 0.02 0.30 0.02 4
# FILLED chesed
execute if entity @s[tag=rpg.lt.chesed] run particle end_rod ^1.450 ^0.105 ^-0.860 0.18 0.02 0.18 0.01 3
execute if entity @s[tag=rpg.lt.chesed] run particle enchant ^1.450 ^0.085 ^-0.860 0.30 0.02 0.30 0.02 4
# FILLED geburah
execute if entity @s[tag=rpg.lt.geburah] run particle end_rod ^-1.450 ^0.105 ^-0.860 0.18 0.02 0.18 0.01 3
execute if entity @s[tag=rpg.lt.geburah] run particle enchant ^-1.450 ^0.085 ^-0.860 0.30 0.02 0.30 0.02 4
# FILLED tiphareth
execute if entity @s[tag=rpg.lt.tiphareth] run particle end_rod ^0.000 ^0.105 ^0.000 0.18 0.02 0.18 0.01 3
execute if entity @s[tag=rpg.lt.tiphareth] run particle enchant ^0.000 ^0.085 ^0.000 0.30 0.02 0.30 0.02 4
# FILLED netzach
execute if entity @s[tag=rpg.lt.netzach] run particle end_rod ^1.450 ^0.105 ^1.280 0.18 0.02 0.18 0.01 3
execute if entity @s[tag=rpg.lt.netzach] run particle enchant ^1.450 ^0.085 ^1.280 0.30 0.02 0.30 0.02 4
# FILLED hod
execute if entity @s[tag=rpg.lt.hod] run particle end_rod ^-1.450 ^0.105 ^1.280 0.18 0.02 0.18 0.01 3
execute if entity @s[tag=rpg.lt.hod] run particle enchant ^-1.450 ^0.085 ^1.280 0.30 0.02 0.30 0.02 4
# FILLED yesod
execute if entity @s[tag=rpg.lt.yesod] run particle end_rod ^0.000 ^0.105 ^2.430 0.18 0.02 0.18 0.01 3
execute if entity @s[tag=rpg.lt.yesod] run particle enchant ^0.000 ^0.085 ^2.430 0.30 0.02 0.30 0.02 4
# FILLED malkuth
execute if entity @s[tag=rpg.lt.malkuth] run particle end_rod ^0.000 ^0.105 ^3.860 0.18 0.02 0.18 0.01 3
execute if entity @s[tag=rpg.lt.malkuth] run particle enchant ^0.000 ^0.085 ^3.860 0.30 0.02 0.30 0.02 4
