scoreboard players operation #f rpg_bg_life = @s rpg_bg_life
scoreboard players set #fk rpg_bg_life 3
scoreboard players operation #g rpg_bg_life = #f rpg_bg_life
scoreboard players operation #g rpg_bg_life %= #fk rpg_bg_life
execute unless score #g rpg_bg_life matches 0 run return 0
scoreboard players operation #f rpg_bg_life /= #fk rpg_bg_life
scoreboard players set #fk rpg_bg_life 16
scoreboard players operation #f rpg_bg_life %= #fk rpg_bg_life
execute if score #f rpg_bg_life matches 0 run return run data modify entity @s text.text set value ""
execute if score #f rpg_bg_life matches 1 run return run data modify entity @s text.text set value ""
execute if score #f rpg_bg_life matches 2 run return run data modify entity @s text.text set value ""
execute if score #f rpg_bg_life matches 3 run return run data modify entity @s text.text set value ""
execute if score #f rpg_bg_life matches 4 run return run data modify entity @s text.text set value ""
execute if score #f rpg_bg_life matches 5 run return run data modify entity @s text.text set value ""
execute if score #f rpg_bg_life matches 6 run return run data modify entity @s text.text set value ""
execute if score #f rpg_bg_life matches 7 run return run data modify entity @s text.text set value ""
execute if score #f rpg_bg_life matches 8 run return run data modify entity @s text.text set value ""
execute if score #f rpg_bg_life matches 9 run return run data modify entity @s text.text set value ""
execute if score #f rpg_bg_life matches 10 run return run data modify entity @s text.text set value ""
execute if score #f rpg_bg_life matches 11 run return run data modify entity @s text.text set value ""
execute if score #f rpg_bg_life matches 12 run return run data modify entity @s text.text set value ""
execute if score #f rpg_bg_life matches 13 run return run data modify entity @s text.text set value ""
execute if score #f rpg_bg_life matches 14 run return run data modify entity @s text.text set value ""
execute if score #f rpg_bg_life matches 15 run return run data modify entity @s text.text set value ""
