scoreboard players operation #ndx rpg_tw = #x12 rpg_tw
scoreboard players operation #ndx rpg_tw -= #npx rpg_tw
scoreboard players operation #ndz rpg_tw = #z12 rpg_tw
scoreboard players operation #ndz rpg_tw -= #npz rpg_tw
execute if score #ndx rpg_tw matches -160..160 if score #ndz rpg_tw matches -160..160 run scoreboard players set #near rpg_tw 1
