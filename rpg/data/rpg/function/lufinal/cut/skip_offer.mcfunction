scoreboard players enable @a[tag=rpg.luf.cut] rpg_luf_skip
tellraw @a[tag=rpg.luf.cut] ["", {"text": "[跳过过场]", "color": "#E6DFCF", "bold": true, "click_event": {"action": "run_command", "command": "/trigger rpg_luf_skip"}}, {"text": "（全员都点才跳过）", "color": "#797979"}]
