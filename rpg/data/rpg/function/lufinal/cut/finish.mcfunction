# 过场结束：玩家回原位、原模式；清掉过场临时演员；通知逻辑（#rpg:lufinal/cut_end）
function rpg:lufinal/sub/clear
execute as @a[tag=rpg.luf.cut] run function rpg:lufinal/cut/exit_one
kill @e[type=minecraft:item_display,tag=rpg.luf.cam]
execute as @e[tag=rpg.luf.cuttmp] run function rpg:lufinal/cut/kill_actor
kill @e[tag=rpg.luf.dragon]
kill @e[tag=rpg.luf.capple]
kill @e[tag=rpg.luf.cb]
kill @e[type=minecraft:marker,tag=rpg.luf.back]
scoreboard players reset * rpg_luf_skip
scoreboard players set #cut rpg_lufinal 0
data modify storage rpg:lufinal last_cut set from storage rpg:lufinal cutid
execute if data storage rpg:lufinal {cutid:"D"} run function rpg:lufinal/cut/after_d
function #rpg:lufinal/cut_end
kill @e[type=minecraft:marker,tag=rpg.luf.anchor]
