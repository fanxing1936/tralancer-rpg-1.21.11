scoreboard objectives add rpg_loc dummy
scoreboard players set #mode rpg_loc 0
tellraw @s ["",{"text":"〖查找〗","color":"#C9A646","bold":true,"italic":false},{"text":"  ","color":"#9C9A94","bold":false,"italic":false},{"text":"城镇","color":"#E6DFCF","bold":true,"italic":false},{"text":"（主世界；坐标是镇中心，点一下填传送指令）","color":"#9C9A94","bold":false,"italic":false}]
function rpg:locate/t/state1
function rpg:locate/t/state2
function rpg:locate/t/state3
function rpg:locate/t/state4
function rpg:locate/t/state5
function rpg:locate/t/state6
function rpg:locate/t/state7
function rpg:locate/t/state8
function rpg:locate/t/state9
function rpg:locate/t/state10
function rpg:locate/t/state11
function rpg:locate/t/state12
function rpg:locate/t/state13
function rpg:locate/t/state14
function rpg:locate/t/state15
function rpg:locate/t/state16
function rpg:locate/t/state17
function rpg:locate/t/state18
function rpg:locate/t/state19
function rpg:locate/t/state20
tellraw @s ["",{"text":"〖查找〗","color":"#C9A646","bold":true,"italic":false},{"text":"  ","color":"#9C9A94","bold":false,"italic":false},{"text":"营地与地标","color":"#E6DFCF","bold":true,"italic":false},{"text":"（世界生成，各有很多处；点一下填 /locate）","color":"#9C9A94","bold":false,"italic":false}]
tellraw @s ["",{"text":"〖查找〗","color":"#C9A646","bold":true,"italic":false},{"text":"  ","color":"#9C9A94","bold":false,"italic":false},{"text":"林中营地","color":"#E6DFCF","bold":true,"italic":false},{"text":" 𝔉𝔬𝔯𝔢𝔰𝔱 ℭ𝔞𝔪𝔭","color":"#8F7430","bold":false,"italic":false},{"text":"  女巫、兜帽人与林中祭坛  ","color":"#9C9A94","bold":false,"italic":false},{"text":"[找最近的一处]","color":"#8F7430","bold":false,"italic":false,"underlined":true,"click_event":{"action":"suggest_command","command":"/execute in minecraft:overworld run locate structure rpg:site/orc_camp"},"hover_event":{"action":"show_text","value":"点一下把 /locate 填进聊天框"}}]
tellraw @s ["",{"text":"〖查找〗","color":"#C9A646","bold":true,"italic":false},{"text":"  ","color":"#9C9A94","bold":false,"italic":false},{"text":"孤堡","color":"#E6DFCF","bold":true,"italic":false},{"text":" 𝔏𝔬𝔫𝔢 𝔉𝔬𝔯𝔱","color":"#8F7430","bold":false,"italic":false},{"text":"  教廷前哨 · 审判官驻地  ","color":"#9C9A94","bold":false,"italic":false},{"text":"[找最近的一处]","color":"#8F7430","bold":false,"italic":false,"underlined":true,"click_event":{"action":"suggest_command","command":"/execute in minecraft:overworld run locate structure rpg:site/lone_fort"},"hover_event":{"action":"show_text","value":"点一下把 /locate 填进聊天框"}}]
tellraw @s ["",{"text":"〖查找〗","color":"#C9A646","bold":true,"italic":false},{"text":"  ","color":"#9C9A94","bold":false,"italic":false},{"text":"尼古拉城堡","color":"#E6DFCF","bold":true,"italic":false},{"text":" ℭ𝔞𝔰𝔱𝔩𝔢 𝔑𝔦𝔠𝔬𝔩𝔞𝔢","color":"#8F7430","bold":false,"italic":false},{"text":"  无人的古堡  ","color":"#9C9A94","bold":false,"italic":false},{"text":"[找最近的一处]","color":"#8F7430","bold":false,"italic":false,"underlined":true,"click_event":{"action":"suggest_command","command":"/execute in minecraft:overworld run locate structure rpg:site/castle_nicolae"},"hover_event":{"action":"show_text","value":"点一下把 /locate 填进聊天框"}}]
tellraw @s ["",{"text":"〖查找〗","color":"#C9A646","bold":true,"italic":false},{"text":"  ","color":"#9C9A94","bold":false,"italic":false},{"text":"湖畔庄园","color":"#E6DFCF","bold":true,"italic":false},{"text":" 𝔏𝔞𝔨𝔢 𝔐𝔞𝔫𝔰𝔦𝔬𝔫","color":"#8F7430","bold":false,"italic":false},{"text":"  边缘者的网络藏在这里  ","color":"#9C9A94","bold":false,"italic":false},{"text":"[找最近的一处]","color":"#8F7430","bold":false,"italic":false,"underlined":true,"click_event":{"action":"suggest_command","command":"/execute in minecraft:overworld run locate structure rpg:site/lake_mansion"},"hover_event":{"action":"show_text","value":"点一下把 /locate 填进聊天框"}}]
