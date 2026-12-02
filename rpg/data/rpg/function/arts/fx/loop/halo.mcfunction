scoreboard players operation #f rpg_art_fl = @s rpg_art_fl
scoreboard players set #fk rpg_art_fl 2
scoreboard players operation #g rpg_art_fl = #f rpg_art_fl
scoreboard players operation #g rpg_art_fl %= #fk rpg_art_fl
execute unless score #g rpg_art_fl matches 0 run return 0
scoreboard players operation #f rpg_art_fl /= #fk rpg_art_fl
scoreboard players set #fk rpg_art_fl 6
scoreboard players operation #f rpg_art_fl %= #fk rpg_art_fl
execute if score #f rpg_art_fl matches 0 run return run data modify entity @s text.text set value ""
execute if score #f rpg_art_fl matches 1 run return run data modify entity @s text.text set value ""
execute if score #f rpg_art_fl matches 2 run return run data modify entity @s text.text set value ""
execute if score #f rpg_art_fl matches 3 run return run data modify entity @s text.text set value ""
execute if score #f rpg_art_fl matches 4 run return run data modify entity @s text.text set value ""
execute if score #f rpg_art_fl matches 5 run return run data modify entity @s text.text set value ""
