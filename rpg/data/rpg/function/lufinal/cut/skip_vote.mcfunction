scoreboard players set @s rpg_luf_skip 0
tag @s add rpg.luf.voted
execute store result score #n rpg_lufinal if entity @a[tag=rpg.luf.cut,tag=rpg.luf.voted]
execute store result score #all rpg_lufinal if entity @a[tag=rpg.luf.cut]
tellraw @a[tag=rpg.luf.cut] ["",{"text":"跳过 ","color":"#797979"},{"score":{"name":"#n","objective":"rpg_lufinal"}},{"text":" / "},{"score":{"name":"#all","objective":"rpg_lufinal"}}]
execute if score #n rpg_lufinal >= #all rpg_lufinal run function rpg:lufinal/cut/skip_now
