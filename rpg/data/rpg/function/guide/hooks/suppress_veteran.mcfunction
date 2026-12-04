# 老存档：已满足或已越过的情境提示直接算看过，避免上线刷屏
tag @s add rpg.gd.keys_seen
execute if score @s rpg_gear matches 1.. run tag @s add rpg.gd.t.blank
execute if score @s rpg_gear matches 1.. run tag @s add rpg.gd.t.weapon
execute if score @s rpg_el_kill matches 1.. run tag @s add rpg.gd.t.elite
execute if score @s rpg_taint matches 30.. run tag @s add rpg.gd.t.taint30
execute if score @s rpg_ex_rites matches 1.. run tag @s add rpg.gd.t.taint30
execute if score @s rpg_taint matches 60.. run tag @s add rpg.gd.t.taint60
execute if score @s rpg_ex_rites matches 1.. run tag @s add rpg.gd.t.taint60
execute if score @s rpg_sef matches 3.. run tag @s add rpg.gd.t.tier2
execute if score @s rpg_pillar matches 1.. run tag @s add rpg.gd.t.tier2
execute if score @s rpg_sef matches 6.. run tag @s add rpg.gd.t.tier5
execute if score @s rpg_force matches 1.. run tag @s add rpg.gd.t.tier5
execute if score @s rpg_sef matches 8.. run tag @s add rpg.gd.t.tier7
execute if score @s rpg_daath matches 1.. run tag @s add rpg.gd.t.tier7
execute if score @s rpg_tl_gift matches 1.. run tag @s add rpg.gd.t.town
execute if score @s rpg_tw_at matches 1.. run tag @s add rpg.gd.t.town
execute if score @s rpg_ex_rites matches 1.. run tag @s add rpg.gd.t.rite
execute if score @s rpg_pact matches 1.. run tag @s add rpg.gd.t.pactbook
execute if score @s rpg_pa_fg matches 1.. run tag @s add rpg.gd.t.blueprint
execute if entity @s[tag=rpg.name.1] run tag @s add rpg.gd.t.rite
execute if entity @s[tag=rpg.name.2] run tag @s add rpg.gd.t.rite
execute if entity @s[tag=rpg.name.3] run tag @s add rpg.gd.t.rite
execute if entity @s[tag=rpg.name.4] run tag @s add rpg.gd.t.rite
execute if entity @s[tag=rpg.name.5] run tag @s add rpg.gd.t.rite
execute if entity @s[tag=rpg.name.6] run tag @s add rpg.gd.t.rite
execute if entity @s[tag=rpg.name.7] run tag @s add rpg.gd.t.rite
