# minecraft-tested

**Minecraft mechanics that somebody really tested, with numbers.** Not "I heard that", not "it should work".

> 6 cats in boats brought 16 gifts in three nights. 6 loose cats brought 1.

Free to use in videos, mods, wikis and bots. Everything is in small text files, one per mechanic.

## Add yours
You need Minecraft and about five minutes. No coding.

1. Test something in the game, a few times.
2. **[Click here to add it](https://github.com/sylwekkudaj-cmyk/minecraft-tested/new/main/mechanics?filename=my-mechanic.yml&value=title%3A%20%22What%20happens%2C%20in%20one%20sentence%22%0Acategory%3A%20redstone%20%20%20%23%20farms%2C%20survival%2C%20defence%2C%20redstone%2C%20mobs%2C%20combat%2C%20building%0Aversion%3A%20%2226.3%22%0Aedition%3A%20java%20%20%20%20%20%20%20%20%23%20java%20or%20bedrock%0Asetup%3A%20%22What%20you%20built%20and%20did%2C%20so%20that%20somebody%20else%20can%20repeat%20it.%22%0Aresult%3A%20%22What%20happened%2C%20with%20numbers.%22%0Atries%3A%205%20%20%20%20%20%20%20%20%20%20%20%20%20%23%20how%20many%20times%20you%20tested%20it%0Anote%3A%20%22When%20it%20does%20not%20work.%20Delete%20this%20line%20if%20there%20is%20nothing%20to%20add.%22%0Atested_by%3A%20your-github-name%0A)**, fill in the form and give the file a short name.
3. Press **Commit changes**, then **Propose changes** and **Create pull request**.

Your name stays on it. Something that does **not** work is just as useful. Rules: [CONTRIBUTING](CONTRIBUTING.md).

## Tested so far: 29

### Farms
- [A furnace stores XP when a hopper takes the items](mechanics/furnace-stores-xp.yml): 1,395 smelted cactus gave a player 30 levels at once.
- [Cats in boats all bring gifts](mechanics/cats-in-boats-gifts.yml): 5, 5 and 6 gifts on three nights. 6 loose cats gave 1, 0 and 0.
- [An allay forgets a note after 30 seconds](mechanics/allay-forgets-note.yml): One note: 19 carrots delivered, then it left. A note every 10 s: 64 of 64 in 2 minutes.
- [A bouncing ender pearl keeps its chunk running](mechanics/pearl-keeps-chunk-loaded.yml): Sugar cane in the pearl's chunk grew fully. In three other chunks nothing grew.
- [Oozing turns chickens into slimes](mechanics/oozing-chickens.yml): 20 slimes.

### Survival
- [Weaving lets you run through cobwebs](mechanics/weaving-cobweb-speed.yml): 236 ticks with it, 453 without.
- [A splash water bottle puts you out in the Nether](mechanics/water-bottle-fire-nether.yml): The fire stops at once.
- [Killing a mob with an axolotl removes Mining Fatigue](mechanics/axolotl-mining-fatigue.yml): The effect is gone.

### Defence
- [A full conduit hurts mobs in the water](mechanics/conduit-hits-wet-mobs.yml): 42 blocks: 4 damage to a wet zombie every 2 seconds. A dry zombie: nothing. 41 blocks: nothing.
- [Zombies cannot trample a turtle egg on a wall](mechanics/turtle-egg-on-wall.yml): On a wall the egg survived every time. On a full block a zombie jumped up and broke it.
- [Without the egg nobody falls into the pit](mechanics/turtle-egg-control.yml): 0 zombies in the pit.
- [Zombies do not cross rails on a low wall](mechanics/rails-stop-zombies.yml): Zombies, creepers and vindicators stay outside. Spiders and slimes walk across.
- [Hoglins stay away from a Nether portal](mechanics/hoglins-avoid-portal.yml): They do not come close. A respawn anchor works too.
- [An iron golem beats the Wither inside solid rock](mechanics/golem-beats-wither.yml): The golem won in 26.5 seconds with 10-11 ingots. In the open it lost.

### Redstone
- [Dispensers can build four iron golems at once](mechanics/four-golems-one-signal.yml): All four appear 2 ticks after the signal.
- [A geyser throws sand back up](mechanics/sand-trapdoor-returns.yml): 10 of 10 blocks came back, every cycle.
- [Taking items off a shelf can put your armour on](mechanics/shelf-armour.yml): The full set is on 6 ticks after the click.
- [One step on a plate is exactly one item](mechanics/dropper-counts-visits.yml): 50 steps gave 50 cobblestone. Standing on it for 10 seconds gave 1.
- [A cushion keeps a wooden pressure plate down](mechanics/cushion-holds-wood-plate.yml): Wood: the lamp was still on after 63 seconds. Stone: it went out.
- [A closed trapdoor teleports you in 0.2 seconds](mechanics/pearl-stasis-time.yml): The player arrived after 0.2 seconds.
- [A geyser does not lift a sitting player](mechanics/geyser-skips-sitting-player.yml): Sitting: nothing. Standing up: 6.8, 12.8, 18.5 and 23.2 blocks high for 1 to 4 water. 5 water: nothing.
- [Redstone keeps a big dripleaf up](mechanics/dripleaf-redstone.yml): With a signal it stays up. Without one it drops you.

### Mobs
- [A vindicator named Johnny ignores pillagers](mechanics/johnny-vindicator.yml): It attacks almost everything, but not a pillager.
- [A fenced armadillo does not keep spiders away](mechanics/armadillo-fenced.yml): 8 of 8 spiders reached the player.
- [A creaking does not scare a pillager patrol](mechanics/creaking-pillagers.yml): They kept coming.

### Combat
- [TNT minecarts throw arrows faster than a bow](mechanics/bow-arrow-speed-tnt.yml): 40 carts: 31 blocks per tick. 160 carts: 132. A full bow shoots at 3.
- [320 TNT minecarts and 40 arrows kill two wardens](mechanics/warden-railgun.yml): 320 carts: both dead. 280 carts: 34 and 448 health left.
- [The arrow railgun is unreliable against a player in armour](mechanics/railgun-hand-placed.yml): 2 of 6 targets died.
- [The arrow railgun breaks without water on the rail](mechanics/railgun-water.yml): From 15 minecarts the machine blew itself up.

## Use the data
All mechanics as one file: `python scripts/build.py` writes `mechanics.json`.

## Good to know
- The number of tries is written down when we know it. "unknown" means that we did not count.
- Mechanics change. Look at the version, and add a new test if something is different now.
- Not affiliated with Mojang or Microsoft.
