scoreboard objectives add rpg_tw dummy
scoreboard objectives add rpg_tw_id dummy
scoreboard objectives add rpg_tw_home dummy
scoreboard objectives add rpg_tw_at dummy
scoreboard objectives add rpg_tw_wait dummy
scoreboard objectives add rpg_tw_hw dummy
scoreboard objectives add rpg_tw_gm dummy
scoreboard objectives add rpg_tw_ev dummy
scoreboard players set #2 rpg_tw 2
execute unless score #wgv rpg_tw matches 1 run function rpg:town/migrate
function rpg:town/w/load
schedule function rpg:town/sec 20t
