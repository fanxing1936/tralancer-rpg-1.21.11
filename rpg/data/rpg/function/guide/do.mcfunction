scoreboard players operation #v rpg_gd = @s rpg_gd_do
scoreboard players set @s rpg_gd_do 0
execute if score #v rpg_gd matches 100 run return run function rpg:guide/keys
execute if score #v rpg_gd matches 200 run return run function rpg:guide/how
execute if score #v rpg_gd matches 101 if entity @s[tag=rpg.gd.tips_off] run return run function rpg:guide/tips_on
execute if score #v rpg_gd matches 101 run return run function rpg:guide/tips_off
execute if score #v rpg_gd matches 102 run return run function rpg:guide/goal_toggle
