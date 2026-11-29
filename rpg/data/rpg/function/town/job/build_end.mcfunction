# 削平、房子、土径都做完了（town/q/tick 调用）
scoreboard players operation #built rpg_tw = #cur rpg_tw
function #rpg:town_built
data modify storage rpg:town m.tx set from storage rpg:town m.x
data modify storage rpg:town m.tz set from storage rpg:town m.z
function rpg:town/job/items with storage rpg:town m
function rpg:town/job/big_rem with storage rpg:town m
execute if score #cur rpg_tw matches 1 run function rpg:town/job/camp_at {dx:-147,dz:135}
execute if score #cur rpg_tw matches 2 run function rpg:town/job/camp_at {dx:17,dz:-199}
execute if score #cur rpg_tw matches 3 run function rpg:town/job/camp_at {dx:122,dz:159}
execute if score #cur rpg_tw matches 4 run function rpg:town/job/camp_at {dx:-197,dz:-35}
execute if score #cur rpg_tw matches 5 run function rpg:town/job/camp_at {dx:169,dz:-107}
execute if score #cur rpg_tw matches 6 run function rpg:town/job/camp_at {dx:-52,dz:193}
execute if score #cur rpg_tw matches 7 run function rpg:town/job/camp_at {dx:-92,dz:-177}
execute if score #cur rpg_tw matches 8 run function rpg:town/job/camp_at {dx:188,dz:68}
execute if score #cur rpg_tw matches 9 run function rpg:town/job/camp_at {dx:-185,dz:77}
execute if score #cur rpg_tw matches 10 run function rpg:town/job/camp_at {dx:85,dz:-181}
execute if score #cur rpg_tw matches 11 run function rpg:town/job/camp_at {dx:60,dz:191}
execute if score #cur rpg_tw matches 12 run function rpg:town/job/camp_at {dx:-173,dz:-100}
execute if score #cur rpg_tw matches 13 run function rpg:town/job/camp_at {dx:195,dz:-43}
execute if score #cur rpg_tw matches 14 run function rpg:town/job/camp_at {dx:-115,dz:164}
execute if score #cur rpg_tw matches 15 run function rpg:town/job/camp_at {dx:-26,dz:-198}
execute if score #cur rpg_tw matches 16 run function rpg:town/job/camp_at {dx:153,dz:129}
execute if score #cur rpg_tw matches 17 run function rpg:town/job/camp_at {dx:-200,dz:9}
execute if score #cur rpg_tw matches 18 run function rpg:town/job/camp_at {dx:141,dz:-141}
execute if score #cur rpg_tw matches 19 run function rpg:town/job/camp_at {dx:-9,dz:200}
execute if score #cur rpg_tw matches 20 run function rpg:town/job/camp_at {dx:-129,dz:-153}
execute if score #cur rpg_tw matches 21 run return run function rpg:town/job/done
execute if score #cur rpg_tw matches 21 run function rpg:town/job/camp_at {dx:198,dz:26}
execute if score #cur rpg_tw matches 22 run return run function rpg:town/job/done
execute if score #cur rpg_tw matches 22 run function rpg:town/job/camp_at {dx:-164,dz:115}
execute if score #cur rpg_tw matches 23 run return run function rpg:town/job/done
execute if score #cur rpg_tw matches 23 run function rpg:town/job/camp_at {dx:43,dz:-195}
execute if score #cur rpg_tw matches 24 run return run function rpg:town/job/done
execute if score #cur rpg_tw matches 24 run function rpg:town/job/camp_at {dx:100,dz:173}
function rpg:town/job/coords
function rpg:town/job/fl_add with storage rpg:town m
scoreboard players set #wt rpg_tw 0
scoreboard players set #ph rpg_tw 3
