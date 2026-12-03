"""
Acervo Oficial de Roteiros Virais do GTA 6 para TikTok
Regras obrigatórias:
1. 100% focado em GTA 6 (Leonida, Vice City, Lucia & Jason, segredos, teorias e mecânicas — nunca GTA 5)
2. Hook magnético de 3 segundos
3. Sempre finalizar a narração com CTA completo: Seguir, Curtir, Compartilhar e Comentar
4. Ritmo dinâmico para retenção máxima no TikTok (EUA / Europa / Global)
"""

from typing import Dict, List

STANDARD_CTA = "Make sure to follow the page, leave a like, share this video with a friend, and drop a comment below!"


def ensure_cta(text: str) -> str:
    """Garante que toda narração termine pedindo para seguir, curtir, compartilhar e comentar."""
    cleaned = text.strip()
    lower = cleaned.lower()
    if "follow" in lower and "share" in lower and "like" in lower and "comment" in lower:
        return cleaned
    return f"{cleaned}\n{STANDARD_CTA}"

VIRAL_STORIES: List[Dict[str, str]] = [
    # DIA 1
    {
        "id": "gta6_map_scale",
        "title": "The Insane Size of GTA 6 Map",
        "hook": "The map size of GTA 6 just got calculated, and it is completely ridiculous.",
        "text": """The map size of GTA 6 just got calculated, and it is completely ridiculous. Mapping communities who analyzed the official trailer and leaked coordinates discovered that the state of Leonida is more than twice the size of GTA 5 and Red Dead Redemption 2 combined. 
Instead of just one major city, you will be able to explore the entire metropolis of Vice City, the surrounding suburban counties, massive wetlands based on the Florida Everglades, and a complete string of tropical islands down south.
Every region features completely unique biomes, varying weather patterns, and localized wildlife.
How many hours do you think you will spend just exploring this map? Drop a comment below!"""
    },
    {
        "id": "gta6_lucia_jason",
        "title": "Lucia and Jason Relationship Mechanic",
        "hook": "Rockstar is introducing a revolutionary dynamic between Lucia and Jason that changes everything.",
        "text": """Rockstar is introducing a revolutionary dynamic between Lucia and Jason that changes everything. Inspired by the infamous criminal duo Bonnie and Clyde, GTA 6 allows you to seamlessly switch between both characters in real time during free roam and intense shootouts.
However, insider reports reveal a psychological trust meter between the two. The dialogue choices and decisions you make during robberies directly impact their romantic and criminal bond.
If trust drops too low, your partner may hesitate during firefights or demand a bigger split of the heist money.
Do you prefer playing as Lucia or Jason? Let me know in the comments!"""
    },
    {
        "id": "gta6_police_ai",
        "title": "Terrifying Police AI in GTA 6",
        "hook": "The police AI in GTA 6 will be the most advanced system ever seen in gaming.",
        "text": """The police AI in GTA 6 will be the most advanced system ever seen in gaming. In previous GTA games, police officers would simply spawn around the corner and open fire immediately. 
In GTA 6, law enforcement responds with real-world tactical intelligence. Officers take cover behind doors, communicate via realistic radio callouts, deploy spike strips ahead of your route, and establish actual road perimeters.
More terrifyingly, police cruisers are equipped with automated license plate scanners and surveillance cameras that log your vehicle's description.
Switching cars and laying low in underground alleys is now mandatory. Will you survive a 5-star wanted level?"""
    },

    # DIA 2
    {
        "id": "gta6_enterable_buildings",
        "title": "Entering 70 Percent of Buildings",
        "hook": "You can actually enter over seventy percent of the buildings in GTA 6.",
        "text": """You can actually enter over seventy percent of the buildings in GTA 6. Rockstar spent over five years remodeling the interior architecture of Vice City to eliminate fake painted doors.
From multi-level shopping malls and neon nightclubs to pawn shops, gas stations, diner restaurants, and hotel rooms, almost every urban structure is fully interactive.
You can walk in, interact with cashiers, rob registers, or use fire escapes to escape rooftop police chases.
This makes urban exploration and city getaways feel completely alive. What is the very first building you plan to rob?"""
    },
    {
        "id": "gta6_water_physics",
        "title": "Rockstar Next-Gen Water Physics",
        "hook": "Rockstar spent tens of millions of dollars just developing the water physics for GTA 6.",
        "text": """Rockstar spent tens of millions of dollars just developing the water physics for GTA 6. The state of Leonida is surrounded by turquoise coastal oceans, deep swamps, and winding rivers, requiring a completely new fluid simulation engine.
Waves now break dynamically against white sand beaches, reacting directly to wind speed, boat wakes, and passing tropical storms.
Players can drive high-speed luxury speedboats through oceanic swells, go scuba diving through coral reefs, or hunt for sunken treasure in deep underwater caves.
Are you ready to explore the deep ocean of Vice City?"""
    },
    {
        "id": "gta6_social_media",
        "title": "The In-Game TikTok Feature",
        "hook": "GTA 6 has an in-game social media platform that reacts to your crimes in real time.",
        "text": """GTA 6 has an in-game social media platform that reacts to your crimes in real time. As seen in the record-breaking reveal trailer, Vice City citizens are obsessed with filming viral clips and live streaming.
If you drive down Ocean Drive in a flaming supercar or cause chaos outside a nightclub, bystanders will pull out their smartphones and post videos of you online.
These clips can go viral inside the game's parody social network, attracting news helicopters and alerting police to your last known location.
Would you try to become a famous criminal influencer in GTA 6?"""
    },

    # DIA 3
    {
        "id": "gta6_car_customization",
        "title": "Next-Gen Vehicle Details",
        "hook": "The car interior details in GTA 6 will blow your mind.",
        "text": """The car interior details in GTA 6 will blow your mind. Car enthusiasts analyzing trailer frames discovered that every single vehicle features a fully modeled dashboard with functional digital speedometers, working GPS screens, and adjustable mirrors.
When driving in first-person mode, you can see individual air conditioning vents, leather stitching, and even dirty floor mats in older sedans.
Damage physics have also been overhauled: flat tires realistically peel away from rims, and engine blocks smoke when pushed to the absolute limit.
What is your dream car to cruise around Vice City at night?"""
    },
    {
        "id": "gta6_wildlife_ecosystem",
        "title": "The Everglades and Alligators",
        "hook": "Watch out where you step in GTA 6, because the wildlife is deadly.",
        "text": """Watch out where you step in GTA 6, because the wildlife is deadly. The marshes of Leonida are home to an entire living ecosystem modeled after the real Florida Everglades.
Massive alligators swim beneath murky bayous, ambush deer along riverbanks, and can even wander into residential swimming pools and gas station parking lots.
You can navigate the swamps on high-powered airboats, but flip your vehicle, and you will find yourself surrounded by apex predators in seconds.
Will you venture into the dark swamplands at night?"""
    },
    {
        "id": "gta6_florida_joker",
        "title": "Crazy Florida Viral Legends",
        "hook": "Rockstar put real viral Florida internet legends straight into GTA 6.",
        "text": """Rockstar put real viral Florida internet legends straight into GTA 6. If you watched the official trailer closely, you probably recognized dozens of iconic internet moments re-created inside the game engine.
From the infamous Florida Joker with facial tattoo mugshots, to women twerking on moving car roofs, naked men running from police officers, and citizens wrestling alligators out of swimming pools.
Rockstar has turned the wild absurdity of real-world headlines into the funniest parody sandbox in history.
What viral meme do you hope to see in the game?"""
    },

    # DIA 4
    {
        "id": "gta6_hair_wind_physics",
        "title": "Revolutionary Physics and Graphics",
        "hook": "GTA 6 features the most realistic physics engine in the history of Rockstar Games.",
        "text": """GTA 6 features the most realistic physics engine in the history of Rockstar Games. Running on the latest iteration of the RAGE 9 engine, every strand of hair on characters and pedestrians reacts realistically to oceanic winds, moisture, and vehicle speed.
Clothes wrinkle and get soaked with water or sweat depending on the tropical climate.
Volumetric lighting casts authentic sunset glows across neon billboards, while puddle reflections use advanced hardware ray tracing without tanking frame rates.
Are current generation consoles ready to handle this level of visual fidelity?"""
    },
    {
        "id": "gta6_heist_mechanics",
        "title": "Next-Gen Robbery System",
        "hook": "Heists and robberies in GTA 6 are no longer scripted missions.",
        "text": """Heists and robberies in GTA 6 are no longer scripted missions. In free roam, players can scout gas stations, jewelry stores, and check-cashing businesses before pulling off custom stick-ups.
One player can hold the cashier at gunpoint while the other fills duffel bags with cash and watches the front entrance for arriving squad cars.
You can choose non-lethal intimidation tactics or go in loud, but dynamic hostage reactions mean bystanders might try to tackle you if you turn your back.
Do you prefer stealth robberies or chaotic shootouts?"""
    },
    {
        "id": "gta6_nightlife_clubs",
        "title": "Vice City Neon Nightlife",
        "hook": "Vice City at night in GTA 6 looks completely mesmerizing.",
        "text": """Vice City at night in GTA 6 looks completely mesmerizing. When the Florida sun sets, the city transforms into an explosion of purple, pink, and turquoise neon lights.
Underground car meets gather in industrial warehouses, while high-end VIP clubs on the coastline play pulsing electronic beats you can hear from blocks away.
Street racing returns with heavy cash wagers, custom drifting physics, and aggressive rivals trying to spin you out into oncoming traffic.
Who else cannot wait to drive down Ocean Beach listening to classic 80s synth music?"""
    },

    # DIA 5
    {
        "id": "gta6_weather_hurricanes",
        "title": "Dynamic Hurricanes and Storms",
        "hook": "Hurricanes in GTA 6 will actually flood the city streets and knock down power lines.",
        "text": """Hurricanes in GTA 6 will actually flood the city streets and knock down power lines. Rockstar has integrated a dynamic tropical storm system that develops organically over the Atlantic Ocean before hitting Leonida.
When a Category 4 hurricane approaches, sky conditions turn violently dark, ocean waves surge over seawalls, and hurricane-force winds rip palm trees from the ground.
Roads flood, making low-riding sports cars hydroplane and stall out, requiring heavy trucks to navigate flooded avenues.
Imagine fighting a 5-star police chase in the middle of a torrential hurricane!"""
    },
    {
        "id": "gta6_budget_record",
        "title": "The Two Billion Dollar Video Game",
        "hook": "GTA 6 is officially the most expensive entertainment project in human history.",
        "text": """GTA 6 is officially the most expensive entertainment project in human history. With an estimated development and marketing budget surpassing two billion dollars, Rockstar has spent more money on GTA 6 than Hollywood spends on five blockbuster Marvel movies combined.
Over two thousand developers across multiple international studios have been crafting every square inch of Leonida for over a decade.
Financial analysts predict the game will gross over one billion dollars in its first twenty-four hours alone.
Do you think GTA 6 will live up to ten years of legendary hype?"""
    },
    {
        "id": "gta6_underwater_exploration",
        "title": "Mysteries at the Ocean Floor",
        "hook": "There are massive secrets hidden at the bottom of the ocean in GTA 6.",
        "text": """There are massive secrets hidden at the bottom of the ocean in GTA 6. Deep sea exploration has been elevated from a minor novelty in GTA 5 into a core adventure mechanic.
Equipped with scuba gear and mini-submarines, players can explore submerged aircraft wreckage, 17th-century pirate galleons, and secret military research bunkers buried under coral trenches.
Be warned: hammerhead sharks and territorial predators patrol deeper waters, making every treasure hunt a high-risk dive.
What is the craziest easter egg you expect to find underwater?"""
    },

    # DIA 6
    {
        "id": "gta6_npc_memory",
        "title": "NPCs That Remember Your Face",
        "hook": "NPCs in GTA 6 will actually remember who you are if you cause trouble.",
        "text": """NPCs in GTA 6 will actually remember who you are if you cause trouble. Rockstar has implemented an advanced pedestrian memory matrix.
If you get into a street fight outside a diner and return thirty minutes later, the bartender and patrons will whisper, point, and some may even draw concealed carry firearms to defend themselves.
Shopkeepers will refuse service to notorious criminals or immediately press silent alarms under the counter.
The days of brainless video game NPCs are officially over. How do you plan to treat the citizens of Vice City?"""
    },
    {
        "id": "gta6_weapon_inventory",
        "title": "Red Dead 2 Style Weapon Wheel",
        "hook": "You can no longer pull a rocket launcher out of your pocket in GTA 6.",
        "text": """You can no longer pull a rocket launcher out of your pocket in GTA 6. Taking inspiration from the acclaimed realism of Red Dead Redemption 2, players are limited to carrying only what realistically fits on their body.
You can holster two sidearms and carry one long rifle slung across your shoulder.
The rest of your heavy arsenal, assault rifles, and body armor must be stored in the trunk of your personal vehicle.
This forces players to carefully plan their equipment before walking into banks or gang territory. Do you prefer this realistic weapon system?"""
    },
    {
        "id": "gta6_sound_design",
        "title": "Revolutionary 3D Spatial Audio",
        "hook": "The sound design in GTA 6 will make you feel like you are actually in Miami.",
        "text": """The sound design in GTA 6 will make you feel like you are actually in Miami. Rockstar recorded over five hundred thousand authentic sound effects for the world of Leonida.
From the deep rumble of tuned V8 engines echoing through concrete parking garages, to muffled club bass leaking through heavy security doors and tropical cicadas buzzing in the wetlands.
Every vehicle features distinct exhaust notes and mechanical gear shifts that change based on aftermarket engine upgrades.
Make sure to play this game with high-quality headphones on day one!"""
    },

    # DIA 7
    {
        "id": "gta6_prison_break_story",
        "title": "How the GTA 6 Story Begins",
        "hook": "Here is how the story of GTA 6 reportedly kicks off for Lucia.",
        "text": """Here is how the story of GTA 6 reportedly kicks off for Lucia. In the opening moments of the trailer, we see Lucia wearing a prison jumpsuit talking to a parole officer.
Leaked narrative outlines suggest the opening prologue begins inside a Florida penitentiary, culminating in a daring prison breakout orchestrated with Jason.
Following their escape, Lucia starts the game wearing an electronic ankle monitor that restricts her movement to specific zones of Vice City until they can find a hacker to disable it.
This clever mechanic keeps early gameplay grounded while unlocking the full map over time. What do you think of this opening theory?"""
    },
    {
        "id": "gta6_graphics_comparison",
        "title": "Why GTA 6 Graphics Shocked the World",
        "hook": "The graphical leap between GTA 5 and GTA 6 is greater than any game in history.",
        "text": """The graphical leap between GTA 5 and GTA 6 is greater than any game in history. When GTA 5 launched back on PlayStation 3 in 2013, it pushed existing hardware to the absolute limit.
Thirteen years later, GTA 6 runs on custom next-generation lighting engines that simulate global illumination across every building and palm tree in real time.
Skin textures show micro-pores, sunburn lines, and realistic sweat beads during intense shootouts.
Seeing hundreds of uniquely rendered NPCs on Vice Beach simultaneously proves Rockstar is in a league of their own. Are you playing on PS5, Xbox Series X, or waiting for PC?"""
    },
    {
        "id": "gta6_release_date_window",
        "title": "The Countdown to GTA 6 Launch",
        "hook": "We are officially inching closer to the launch of Grand Theft Auto VI.",
        "text": """We are officially inching closer to the launch of Grand Theft Auto VI. Rockstar Games and Take-Two Interactive have reaffirmed their Fall 2025 release window for PlayStation 5 and Xbox Series X.
Gaming stores across the world are already preparing for record-shattering midnight launch crowds unseen since the original launch of GTA 5.
With pre-orders expected to go live following Trailer 2, fans are counting down every single day until we can return to the neon streets of Vice City.
Will you be taking a week off work or school when GTA 6 releases? Comment your answer below!"""
    },

    # DIA 8 (LOTE 2)
    {
        "id": "gta6_secret_underground_bunkers",
        "title": "Secret Underground Bunkers in Leonida",
        "hook": "Hidden beneath the swamps of GTA 6 is a secret Cold War bunker network.",
        "text": """Hidden beneath the swamps of GTA 6 is a secret Cold War bunker network. Data miners analyzing the leaked coordinates found references to abandoned missile silos and flooded subterranean tunnels scattered across rural Leonida.
Just like the legendary Mount Chiliad mystery in GTA 5, Rockstar has reportedly buried clues inside cryptic radio broadcasts and graffiti murals.
Players who dive into the murky swamp waters or explore remote airfields at night might stumble upon locked steel hatches that only open under specific weather conditions.
Do you think these bunkers hide government experiments or UFO tech? Drop your theory below!"""
    },
    {
        "id": "gta6_bermuda_triangle_mystery",
        "title": "The Vice City Bermuda Triangle",
        "hook": "Whatever you do, do not fly a plane too far east of Vice City.",
        "text": """Whatever you do, do not fly a plane too far east of Vice City. Because GTA 6 is set in a fictionalized Florida, the eastern ocean borders a terrifying parody of the Bermuda Triangle.
According to insider leaks, flying or sailing past a certain maritime boundary triggers strange compass malfunctions, sudden violent squalls, and eerie radio static.
Deep-sea explorers have even spotted coordinates pointing to sunken cargo planes and ghost ships resting on the ocean floor.
Would you dare take a submarine out there at midnight? Let me know in the comments!"""
    },
    {
        "id": "gta6_dynamic_body_weight",
        "title": "GTA San Andreas Body System Returns",
        "hook": "Your character's body actually changes based on what you eat in GTA 6.",
        "text": """Your character's body actually changes based on what you eat in GTA 6. Rockstar is bringing back the beloved fitness and weight system from San Andreas, upgraded with next-gen muscle simulation.
If Lucia or Jason spend all day eating fast food at Cluckin Bell, they will visibly gain weight and lose stamina during foot chases.
Hit the outdoor gyms on Vice Beach, however, and you will build lean muscle, punch harder in street fights, and sprint longer from the police.
Will you make your character a bodybuilder or a fast-food legend? Comment below!"""
    },

    # DIA 9 (LOTE 2)
    {
        "id": "gta6_smart_traffic_accidents",
        "title": "Real-Life Traffic & Road Rage AI",
        "hook": "NPC drivers in GTA 6 actually react like real Miami road-ragers.",
        "text": """NPC drivers in GTA 6 actually react like real Miami road-ragers. Gone are the days when pedestrians simply screamed and ran away after a minor fender bender.
In Leonida, if you cut off a luxury sports car or scratch someone's pickup truck, the driver might step out with a baseball bat, record your license plate on their phone, or chase you down the highway.
Even wilder, multi-car pileups now require real tow trucks and ambulances to clear the highway lanes dynamically.
How long before you cause a massive highway jam in Vice City?"""
    },
    {
        "id": "gta6_cryptocurrency_blackmarket",
        "title": "Secret Crypto & Dark Web Market",
        "hook": "GTA 6 has an entire hidden dark web economy on your in-game phone.",
        "text": """GTA 6 has an entire hidden dark web economy on your in-game phone. Forget simply buying stocks on the BAWSAQ exchange like in GTA 5.
Leaks reveal that hackers and underground fixers will pay you in untraceable digital currency for high-risk robberies and stolen luxury cars.
You can launder dirty cash through front businesses like nightclubs, car washes, and pawn shops across Vice City to avoid attracting federal attention.
Are you going to build a clean empire or rule the underground market?"""
    },
    {
        "id": "gta6_destructible_environments",
        "title": "Next-Gen Destructible Walls & Cover",
        "hook": "Wooden walls and concrete pillars actually shatter during gunfights in GTA 6.",
        "text": """Wooden walls and concrete pillars actually shatter during gunfights in GTA 6. Rockstar overhauled its RAGE physics engine so bullets tear through drywall, shatter neon signs, and chip away brick cover in real time.
Hiding behind a thin wooden fence or a parked sedan will no longer protect you from high-caliber rifles.
Explosions leave permanent scorch marks and blast debris across nearby streets, forcing you to constantly move during intense shootouts.
This changes combat forever. Are you ready for tactical GTA gunfights?"""
    },

    # DIA 10 (LOTE 2)
    {
        "id": "gta6_swamp_cult_mystery",
        "title": "The Creepy Everglades Swamp Cult",
        "hook": "There is a terrifying secret cult hiding deep inside the GTA 6 swamps.",
        "text": """There is a terrifying secret cult hiding deep inside the GTA 6 swamps. Just like the creepy Night Folk from Red Dead Redemption 2, players exploring the Grassrivers wetlands after dark are not alone.
Leaked world-event files mention strange ritual fires, abandoned airboats, and masked figures stalking campers through the fog.
If you hear whispering near the cypress trees at three in the morning, it might already be too late to run.
Would you explore the swamp alone at night? Drop a comment!"""
    },
    {
        "id": "gta6_airport_security_heists",
        "title": "Stealing Jets From Vice International",
        "hook": "Stealing a commercial jet in GTA 6 is ten times harder than in GTA 5.",
        "text": """Stealing a commercial jet in GTA 6 is ten times harder than in GTA 5. In older games, you could simply ramp a sports car over the airport fence and hijack a jumbo jet in five seconds.
In GTA 6, Vice City International Airport features realistic security checkpoints, automated radar sweeps, and armored tactical response teams.
If you breach the runway without a forged security pass, anti-aircraft defenses and SWAT helicopters will lock onto you before your wheels even leave the tarmac.
Think you still have the skills to pull off a clean runway escape?"""
    },
    {
        "id": "gta6_realistic_injury_healing",
        "title": "Brutal Realism: Gunshot Wounds & Medkits",
        "hook": "Eating a snack no longer magically heals bullet wounds in GTA 6.",
        "text": """Eating a snack no longer magically heals bullet wounds in GTA 6. Rockstar is introducing a gritty survival system where heavy damage slows your movement and blurs your vision.
Instead of instantly regenerating health, you have to duck behind cover to wrap bandages, pop painkillers, or carry your wounded partner to safety.
If you wait too long during a shootout, blood loss will force you to retreat before the police close in.
Do you love this hardcore realism or miss classic arcade healing?"""
    },

    # DIA 11 (LOTE 2)
    {
        "id": "gta6_tommy_vercetti_easter_egg",
        "title": "Hidden Tommy Vercetti Tribute Found",
        "hook": "Rockstar hid an emotional tribute to Tommy Vercetti inside Vice City.",
        "text": """Rockstar hid an emotional tribute to Tommy Vercetti inside Vice City. Even though GTA 6 takes place in the modern HD universe, eagle-eyed fans spotted classic Vice City landmarks redesigned in the trailer.
Rumors suggest Starfish Island still holds a legendary mansion filled with subtle nods to the late Ray Liotta and the iconic nineteen-eighties kingpin.
From vintage Hawaiian shirts in thrift stores to classic synthwave tracks on the radio, nostalgia is everywhere in Leonida.
Who else grew up playing Vice City on PlayStation 2? Let me know!"""
    },
    {
        "id": "gta6_pet_alligator_chaos",
        "title": "Florida Man & Alligator Random Events",
        "hook": "The random events in GTA 6 are straight out of real Florida headlines.",
        "text": """The random events in GTA 6 are straight out of real Florida headlines. In the official trailer, Rockstar already showed alligators walking straight into convenience stores and backyard swimming pools.
Insider reports confirm hundreds of absurd dynamic encounters across Leonida, from naked joggers running from deputies to angry locals wrestling gators in drive-thrus.
No two trips across Vice City will ever feel the same, because chaos happens even when you are just standing on the sidewalk.
What is the craziest Florida Man moment you hope to see in GTA 6?"""
    },
    {
        "id": "gta6_mount_chiliad_ufo_return",
        "title": "The Alien & UFO Conspiracy Returns",
        "hook": "The biggest unsolved alien mystery from GTA 5 is coming back in GTA 6.",
        "text": """The biggest unsolved alien mystery from GTA 5 is coming back in GTA 6. For over a decade, players obsessed over the Mount Chiliad mural and secret UFO sightings in Los Santos.
Now, leaked sky-event triggers hint at glowing triangular crafts hovering silently above the Leonida Keys during thunderstorm nights.
Some theorists even believe an underwater alien base lies hidden off the coast, waiting for players to reach one hundred percent completion.
Do you think Rockstar will finally reveal the full UFO truth in GTA 6?"""
    },

    # LOTE 3 - EASTER EGGS, ITENS SECRETOS, LUGARES OCULTOS E MISSÕES CURIOSAS
    {
        "id": "gta_secret_frozen_alien",
        "title": "How to Find the Frozen Alien Easter Egg",
        "hook": "Almost nobody knows you can actually see a frozen alien right at the start of GTA 5.",
        "text": """Almost nobody knows you can actually see a frozen alien right at the start of GTA 5. During the opening prologue mission in North Yankton, instead of following the road after the train crossing, turn right and drive onto the frozen river underneath the bridge.
If you look closely through the thick blue ice, you will see a terrifying extraterrestrial creature frozen solid beneath the surface.
Rockstar hid this Easter egg in the very first five minutes of the game, and millions of players drove right past it without ever noticing.
Did you find this alien on your first playthrough? Let me know!"""
    },
    {
        "id": "gta_secret_navy_revolver",
        "title": "How to Unlock the Secret Navy Revolver",
        "hook": "You can unlock a hidden Red Dead Redemption 2 weapon inside GTA Online right now.",
        "text": """You can unlock a hidden Red Dead Redemption 2 weapon inside GTA Online right now. To get the rare Navy Revolver, you have to hunt down five creepy serial killer clues scattered across Blaine County.
Look for bloody handprints in Grapeseed, a machete stuck in a barn wall, and a black van parked near Sandy Shores.
Once you find all five clues, wait between seven PM and five AM until the Los Santos Slasher ambushes you in the desert.
Take him down and the Navy Revolver plus two hundred thousand dollars are yours. Have you unlocked it yet?"""
    },
    {
        "id": "gta_secret_mount_gordo_ghost",
        "title": "The Creepy Ghost of Mount Gordo",
        "hook": "Do not climb Mount Gordo at eleven PM unless you want a serious jumpscare.",
        "text": """Do not climb Mount Gordo at eleven PM unless you want a serious jumpscare. High up on the rocky cliffs northeast of Sandy Shores, a ghostly woman appears floating silently above the rock every single night between eleven PM and midnight.
Look at the ground beneath her feet and you will see the word Jock written in blood, referring to the unsolved murder mystery of Jolene Cranley-Evans.
If you walk too close, she vanishes instantly, leaving behind eerie screams if you use a sniper scope to zoom in.
Have you ever visited Mount Gordo at midnight?"""
    },
    {
        "id": "gta_secret_underwater_hatch",
        "title": "The Mysterious Underwater Hatch Secret",
        "hook": "Deep at the bottom of the ocean in GTA 5 is a locked hatch sending a secret code.",
        "text": """Deep at the bottom of the ocean in GTA 5 is a locked hatch sending a secret code. Grab a scuba suit or submarine and dive off the eastern coast near Palomino Highlands.
There, resting on the dark ocean floor, is a massive metal hatch with a glowing yellow window that looks straight out of the TV show Lost.
Listen carefully and you can hear loud metallic tapping coming from inside. When players translated the Morse code, it spelled out: Hey, you never call, how do you fancy going bowling?
A hidden Roman Bellic tribute from GTA 4! Would you dive down there alone?"""
    },
    {
        "id": "gta_secret_golden_peyote_bigfoot",
        "title": "Secret Mission: Play as Bigfoot vs The Beast",
        "hook": "There is a secret boss fight in GTA 5 where you literally transform into Bigfoot.",
        "text": """There is a secret boss fight in GTA 5 where you literally transform into Bigfoot. After collecting all twenty-seven Peyote plants, seven hidden Golden Peyote plants only spawn during thick foggy mornings between five thirty and eight AM.
Eating them in the exact weekly order triggers a secret howling sound that leads you through the woods to a scrapyard.
There, you transform into Sasquatch and face off against the terrifying Beast from Teen Wolf in a hidden boss battle.
Once you win, you unlock the Beast in Director Mode. How many players even knew this existed?"""
    },
    {
        "id": "gta_secret_abandoned_mineshaft",
        "title": "Inside the Hidden Abandoned Mineshaft",
        "hook": "Most GTA players have never stepped foot inside this secret underground mine.",
        "text": """Most GTA players have never stepped foot inside this secret underground mine. Head over to Great Chaparral in the hills of Blaine County and look for old wooden boards sealing a dark tunnel entrance.
Throw a sticky bomb or fire a rocket at the planks and they will shatter open, revealing a huge hidden cave system.
Walk deep inside with a flashlight and you will discover a dead body dressed in a vintage nineteen-forties suit holding a film reel, solving one of Vinewood's oldest murder mysteries.
Go check this secret location out if you have never been inside!"""
    },
    {
        "id": "gta_secret_space_docker",
        "title": "How to Get the Rare Alien Space Docker",
        "hook": "This alien dune buggy is one of the rarest secret vehicles you can get in GTA.",
        "text": """This alien dune buggy is one of the rarest secret vehicles you can get in GTA. Called the Space Docker, it features glowing green neon pipes, futuristic hover-style wheels, and bizarre sci-fi horn sounds.
To unlock it in Story Mode, you have to track down all fifty hidden Spaceship Parts scattered across the entire map and deliver them to Omega in Sandy Shores.
In GTA Online, it is even harder, requiring Arena War rank five hundred to permanently unlock as a Pegasus vehicle.
Do you think it is worth the grind?"""
    },
    {
        "id": "gta_secret_stone_hatchet",
        "title": "How to Get the Overpowered Stone Hatchet",
        "hook": "There is a secret melee weapon in GTA Online that makes you practically invincible.",
        "text": """There is a secret melee weapon in GTA Online that makes you practically invincible. Wait for a text message from Maude Eccles and complete five quick bounty hunting missions across the map.
Once you deliver the fifth target, Maude sends you the coordinates to a hidden treasure chest containing the Stone Hatchet.
Every time you eliminate an enemy with it, your screen flashes orange and you gain Trevor's Rampage ability, giving you massive damage resistance and instant health regeneration.
Go grab this secret item before your next heist!"""
    },
    {
        "id": "gta_secret_human_labs_tunnel",
        "title": "The Secret Underwater Escape Tunnel",
        "hook": "You can swim through a hidden underwater pipe straight into Humane Labs.",
        "text": """You can swim through a hidden underwater pipe straight into Humane Labs. Most players only ever see the heavily guarded front gates of the secret government research facility.
However, if you put on scuba gear and dive into the ocean just east of the compound, you will find a massive submerged drainage tunnel guarded by a metal grate.
Swim inside and follow the flooded concrete passage all the way up to emerge right inside the restricted cooling towers.
It is one of the coolest secret entrances in the entire game!"""
    },
    {
        "id": "gta_secret_infinity_8_killer",
        "title": "The Terrifying Infinity 8 Serial Killer Clue",
        "hook": "One of the darkest mysteries in GTA takes you to a secret underwater graveyard.",
        "text": """One of the darkest mysteries in GTA takes you to a secret underwater graveyard. While exploring Sandy Shores, players started noticing creepy poems painted on abandoned walls mentioning the number eight.
Follow the clues from the burned-out house to Bolingbroke Penitentiary, where an inmate named Merle Abrahams left a final riddle pointing north.
Take a boat or helicopter to the tiny islands off the coast of Paleto Bay and dive deep underwater.
Surrounding a small rock shelf, you will find eight wrapped bodies resting silently on the ocean floor."""
    },
    {
        "id": "gta_secret_epsilon_robes",
        "title": "The Bizarre Kifflom Cult Secret Mission",
        "hook": "Did you know you can join a secret cult and steal two million dollars in GTA 5?",
        "text": """Did you know you can join a secret cult and steal two million dollars in GTA 5? Switch to Michael, open the in-game browser, and visit the Epsilon Program website to take their bizarre personality quiz.
After donating thousands of dollars, walking five miles through the desert in blue robes, and stealing rare cars, they finally trust you to guard a convoy full of cash.
Instead of delivering the money to the helicopter, you can betray the cult, wipe out the security team, and drive away with over two million dollars.
Would you betray Kifflom for the cash?"""
    },
    {
        "id": "gta_secret_ufo_abduction_shirt",
        "title": "How to Get Abducted by Aliens in GTA Online",
        "hook": "If you get drunk at the exact right time in GTA, aliens will literally abduct you.",
        "text": """If you get drunk at the exact right time in GTA, aliens will literally abduct you. After completing six hundred Bunker resupply missions in GTA Online, head into your nightclub and order Macbeth whiskey between one AM and four AM during rainy or snowy weather.
Instead of waking up in the bathroom, your character wakes up on top of Mount Chiliad wearing a super rare UFO tattoo and alien boxers.
Wait—if you also trigger the secret UFO event at Fort Zancudo, you can even get beamed up into a hidden underground bunker!
Have you ever survived an alien abduction in GTA?"""
    },

    # LOTE 4 - MAIS EASTER EGGS, ITENS RAROS, LUGARES SECRETOS E CURIOSIDADES PARA JOGADORES
    {
        "id": "gta_secret_phantom_christine_car",
        "title": "The Haunted Driverless Car That Hunts You",
        "hook": "There is a cursed driverless car in GTA Online that literally sets itself on fire to hunt you down.",
        "text": """There is a cursed driverless car in GTA Online that literally sets itself on fire to hunt you down. Inspired by the classic horror movie Christine, this red Tornado spawns behind players late at night with bright red headlights and zero driver inside.
The moment you step out of your vehicle, its engine roars, the car bursts into flames, and it relentlessly chases you through the streets of Los Santos.
Even if you climb onto a roof, it waits silently below until you come back down.
Have you ever been hunted by the Phantom Car?"""
    },
    {
        "id": "gta_secret_double_action_revolver",
        "title": "How to Get the Golden Double-Action Revolver",
        "hook": "You can unlock a free solid gold revolver in GTA Online in less than ten minutes.",
        "text": """You can unlock a free solid gold revolver in GTA Online in less than ten minutes. Wait for an email on your phone from vanderlinde@eyefind.com containing a mysterious black-and-white photograph.
Follow the yellow question mark on your map, listen for the faint wind chime sound, and inspect three hidden clues across Blaine County.
Once you uncover the buried treasure chest, you unlock the Golden Double-Action Revolver—and scoring fifty headshots with it earns you an instant two hundred fifty thousand dollar bonus!
Did you claim this free gold weapon yet?"""
    },
    {
        "id": "gta_secret_chiliad_fib_ufo",
        "title": "How to Summon the Mount Chiliad UFO",
        "hook": "Most players have never actually seen the real Mount Chiliad UFO appear in person.",
        "text": """Most players have never actually seen the real Mount Chiliad UFO appear in person. Once you reach one hundred percent completion in GTA 5, climb to the wooden viewing platform at the very peak of Mount Chiliad.
Wait until exactly three AM during a thunderstorm—or dial the weather cheat to trigger rain—and look straight up into the sky.
A massive glowing saucer with FIB written on the hull materializes right above the mountain, buzzing with eerie static electricity.
Go see this legendary Easter egg with your own eyes!"""
    },
    {
        "id": "gta_secret_thelma_louise_cliff",
        "title": "The Secret 7 PM Cliff Jump Easter Egg",
        "hook": "If you stand on this cliff in GTA 5 at seven PM, you will witness something wild.",
        "text": """If you stand on this cliff in GTA 5 at seven PM, you will witness something wild. Head to the steep canyon cliffs in Chiliad Mountain State Wilderness just before seven in the evening.
Right on cue, two women in an old convertible Tornado speed past a line of police cruisers and launch straight off the edge of the cliff into the canyon below.
If you use a sniper rifle to stop the police or block the car, you can actually steal the unique Tornado with guitars and sombreros in the back seat!
Did you know you could keep that secret car?"""
    },
    {
        "id": "gta_secret_vinewood_zombie",
        "title": "The Secret Zombie Walking Around Vinewood",
        "hook": "Did you know there is an actual zombie walking around Vinewood Boulevard?",
        "text": """Did you know there is an actual zombie walking around Vinewood Boulevard? Outside the Oriental Theater, look for a pale guy in tattered clothes named Graham groaning and limping like the undead.
Even though he is actually a struggling street actor, Rockstar gave him full zombie animations and hilarious hidden dialogue if you walk up and press right on the D-pad to talk to him.
He complains about tourists taking selfies while begging for brains and coffee.
Go visit him next time you cruise down Vinewood!"""
    },
    {
        "id": "gta_secret_gold_dubsta2",
        "title": "How to Spawn the Ultra-Rare Gold Dubsta 2",
        "hook": "There is a secret luxury SUV in GTA Online that you cannot buy on any website.",
        "text": """There is a secret luxury SUV in GTA Online that you cannot buy on any website. The Chrome and Gold Dubsta 2 features blacked-out badges, an offset spare tire, and custom metallic paint you cannot replicate at Los Santos Customs.
To force it to spawn, call Ms. Baker from the Casino or start an MC Road Captain job to request a standard Dubsta 2.
Then slowly drive past the Los Santos Customs near Burton between seven AM and three PM until a shiny gold or chrome version parks right outside.
Store it in your garage immediately!"""
    },
    {
        "id": "gta_secret_cayo_perico_nessie",
        "title": "The Secret Loch Ness Monster in Cayo Perico",
        "hook": "Rockstar hid a giant sea monster swimming off the coast of Cayo Perico.",
        "text": """Rockstar hid a giant sea monster swimming off the coast of Cayo Perico. While sneaking around El Rubio's private island during the heist, take out your sniper scope or binoculars and scan the ocean near the south docks.
If you are lucky, Pavel will suddenly warn you on the radio about an old friend lurking in the deep water.
Look closely and you will spot a massive Loch Ness Monster silhouette breaching the waves before diving back into the abyss.
Even El Rubio's guards are terrified of it! Have you spotted Nessie yet?"""
    },
    {
        "id": "gta_secret_leonora_johnson_mystery",
        "title": "Solving the 1975 Vinewood Murder Mystery",
        "hook": "You can solve a fifty-year-old Vinewood murder mystery hidden across GTA 5.",
        "text": """You can solve a fifty-year-old Vinewood murder mystery hidden across GTA 5. Scattered across all fifty corners of San Andreas are tiny glowing Letter Scraps torn from a confession note.
Collecting all fifty pieces reveals the full story of a ruthless movie producer named Peter Dreyfuss who murdered actress Leonora Johnson decades ago.
Once you finish the collection, a secret Strangers and Freaks mission unlocks in Vinewood Hills, letting you confront Dreyfuss face-to-face and decide his fate.
Did you ever collect all fifty scraps?"""
    },
    {
        "id": "gta_secret_sunken_warship_tank",
        "title": "The Secret Underwater Tank & Cargo Ship",
        "hook": "The ocean floor in GTA 5 hides an entire underwater graveyard of military gear.",
        "text": """The ocean floor in GTA 5 hides an entire underwater graveyard of military gear. Grab a Kraken submarine or scuba suit and explore the deep trenches off the eastern and northern coastlines.
You will discover a massive sunken cargo ship, a rusted World War Two submarine, crashed passenger jets, and even an intact Rhino Tank resting silently on the seabed.
Many of these underwater wrecks also hold hidden briefcases stuffed with twenty-five thousand dollars in cash in Story Mode.
How deep have you explored the GTA ocean?"""
    },
    {
        "id": "gta_secret_up_n_atomizer",
        "title": "The Secret Alien Gun That Saves Stuck Vehicles",
        "hook": "Every smart GTA Online player carries this weird alien gun for one genius reason.",
        "text": """Every smart GTA Online player carries this weird alien gun for one genius reason. Called the Up-n-Atomizer, this retro sci-fi pistol fires a concentrated kinetic shockwave with unlimited ammo.
Instead of blowing up cars like a rocket launcher, it blasts vehicles sideways across the road without destroying them.
Whenever your multi-million-dollar sell mission truck gets wedged between two trees or flipped upside down, one shot from the Up-n-Atomizer pops it right back onto the highway.
It is easily the most useful secret tool in the game!"""
    },
    {
        "id": "gta_secret_noose_outfit_unlock",
        "title": "How to Keep the Rare SWAT & NOOSE Outfit",
        "hook": "Here is how players unlock and save the restricted SWAT armor outfit in GTA Online.",
        "text": """Here is how players unlock and save the restricted SWAT armor outfit in GTA Online. Normally, Rockstar blocks players from buying full NOOSE tactical gear at clothing stores.
However, if you launch the Diamond Casino Heist using the Big Con approach and choose the NOOSE exit disguise, you get to wear the heavy tactical uniform during the escape.
By saving it through specific outfit slots or unlocking the career progress reward, you can roll up to any heist looking like an elite tactical unit.
Would you rock the SWAT outfit in free roam?"""
    },
    {
        "id": "gta_secret_secret_island_shack",
        "title": "The Creepy Cabin Hidden in the Northern Woods",
        "hook": "Deep in the woods of Paleto Forest is an eerie cabin players rarely visit.",
        "text": """Deep in the woods of Paleto Forest is an eerie cabin players rarely visit. Far away from the highways, hidden among the tall redwood trees, sits a weathered wooden shack covered in strange markings.
Nearby, you can spot abandoned camping gear, eerie ambient animal noises, and even Bigfoot tracks if you follow the dirt trails during foggy mornings.
Rockstar packed the northern forests with creepy details that ninety percent of players fly straight over in helicopters without ever landing.
Will you go explore Paleto Forest on foot tonight?"""
    },

    # LOTE 5 (21/12 a 23/12) - SEGREDOS, EASTER EGGS E ITENS RAROS
    {
        "id": "gta_secret_ratman_subway_tunnel",
        "title": "The Creepy Ratman Mystery in the Sewers",
        "hook": "Players have been searching for a terrifying creature in the GTA subway tunnels for years.",
        "text": """Players have been searching for a terrifying creature in the GTA subway tunnels for years. Dating all the way back to GTA 4, rumors of the Ratman haunted the dark underground tracks of Liberty City and Los Santos.
If you walk deep into the storm drains beneath Vinewood at night, you will hear bizarre echoing footsteps, dripping water, and strange glowing graffiti symbols.
While Rockstar never confirmed if Ratman is real, creepy homeless camps and bloody footprints deep underground still freak players out today.
Would you walk through the dark subway tunnels alone?"""
    },
    {
        "id": "gta_secret_rare_mariachi_tornado",
        "title": "How to Get the Secret Mariachi Tornado Car",
        "hook": "You can steal a secret guitar-filled vintage car from a hidden cliffside event.",
        "text": """You can steal a secret guitar-filled vintage car from a hidden cliffside event. Head to the dirt ridge near Altruist Camp in Blaine County right before seven PM in GTA Online.
Wait with a sniper rifle aimed at the opposite cliff, and two NPCs will speed toward the edge in a rusty Tornado convertible.
Take out the driver before the car flies off the cliff, grab the vehicle, and drive it straight into your garage.
It is one of the rarest story-Easter-egg vehicles you can actually keep!"""
    },
    {
        "id": "gta_secret_underwater_ufo_paleto",
        "title": "The Sunken Alien UFO Off Paleto Bay",
        "hook": "There is a massive crashed alien spaceship hidden at the bottom of the ocean in GTA 5.",
        "text": """There is a massive crashed alien spaceship hidden at the bottom of the ocean in GTA 5. Take a Kraken submarine or scuba gear to the far northern coast just past Paleto Bay.
Dive deep into the dark blue trench and turn on your spotlight—resting in the sand is a giant, barnacle-covered flying saucer.
Even after more than a decade, nobody knows how long it has been down there or if it connects to the Mount Chiliad mystery.
Have you ever swum right up to the sunken UFO?"""
    },
    {
        "id": "gta_secret_bigfoot_eyewitness",
        "title": "How to Spot Bigfoot During Predator Mission",
        "hook": "You can actually spot Bigfoot through a thermal sniper scope in GTA 5.",
        "text": """You can actually spot Bigfoot through a thermal sniper scope in GTA 5. During the Story Mode mission called Predator, Michael and Trevor hunt the O'Neil brothers in a helicopter over the dark woods.
As you scan the forest floor with the thermal vision scope, look toward the lower right corner near the river.
Standing completely still among the trees is a massive, glowing humanoid heat signature—and if you zoom in, it vanishes into thin air!
Did you catch Bigfoot on your thermal scope?"""
    },
    {
        "id": "gta_secret_arcade_fortune_teller",
        "title": "The Creepy Fortune Teller Machine Secret",
        "hook": "This arcade machine in GTA Online predicts bizarre secrets when you use it.",
        "text": """This arcade machine in GTA Online predicts bizarre secrets when you use it. Buy the Madam Nazar fortune-teller cabinet for your Arcade and interact with it repeatedly.
She does not just repeat generic lines—she occasionally whispers cryptic Red Dead Redemption 2 references, cursed numbers, and hidden Easter eggs about your character's future.
Every time you press the button, there is even a rare chance she unlocks a secret collectible clue or a special award.
Have you ever tried Madam Nazar's machine?"""
    },
    {
        "id": "gta_secret_altruist_camp_shootout",
        "title": "The Secret Cult Cave Below Altruist Camp",
        "hook": "There is a hidden cave right underneath the Altruist Cult camp in GTA 5.",
        "text": """There is a hidden cave right underneath the Altruist Cult camp in GTA 5. When playing as Trevor, if you deliver four random hitchhikers to the creepy mountain compound, a secret final shootout triggers.
After clearing out the cult members, walk along the rocky cliff edge below the main wooden gate to find a hidden cave entrance.
Inside, you will discover glowing ritual paintings, an eerie skull altar, and a hidden baseball bat weapon.
Most players finish the shootout and leave without ever finding the cave!"""
    },
    {
        "id": "gta_secret_free_armored_paragon",
        "title": "How to Get a Free Armored Paragon R",
        "hook": "You can unlock a bulletproof luxury sports car with machine guns completely free.",
        "text": """You can unlock a bulletproof luxury sports car with machine guns completely free. In GTA Online, purchase a Casino Penthouse and host all six Casino Story Missions from Ms. Baker as the leader.
Once you complete the final mission, Ms. Baker sends you a text message directing you to a secret shipping container at the docks.
Inside is the Enus Paragon R Armored—a sleek, fast luxury coupe equipped with dual front machine guns that you cannot buy on any website.
Go claim yours if you haven't yet!"""
    },
    {
        "id": "gta_secret_secret_fib_interior",
        "title": "How to Break Into the Burned FIB Building",
        "hook": "You can still explore the destroyed top floors of the FIB skyscraper in free roam.",
        "text": """You can still explore the destroyed top floors of the FIB skyscraper in free roam. After completing the Bureau Raid heist in Story Mode, most players assume the building is locked forever.
However, fly a helicopter onto the damaged roof terrace and walk down through the shattered skylight windows.
You can explore the charred offices, collapsed ceilings, and secret server hallways where the heist took place.
It is one of the coolest hidden interiors in Los Santos!"""
    },
    {
        "id": "gta_secret_peyote_animal_mode",
        "title": "How to Turn Into a Bird or Shark in GTA",
        "hook": "Did you know you can literally play as a Great White Shark or a Seagull in GTA 5?",
        "text": """Did you know you can literally play as a Great White Shark or a Seagull in GTA 5? Hidden across twenty-seven secret spots on land and underwater are tiny green Peyote plants.
Walk up to one and eat it, and your character hallucinates—transforming into a dog, a mountain lion, a hawk, or even a massive shark swimming through the ocean.
You can fly over Los Santos dropping bombs on pedestrians as a seagull or terrorize beaches as a shark!
Which animal would you transform into first?"""
    },

    # ESPECIAIS DE NATAL (24/12 e 25/12)
    {
        "id": "gta_xmas_weazel_plaza_diehard",
        "title": "Christmas Special: The Secret Die Hard Rooftop Event",
        "hook": "On Christmas Eve in GTA Online, a secret Die Hard shootout triggers at Weazel Plaza.",
        "text": """On Christmas Eve in GTA Online, a secret Die Hard shootout triggers at Weazel Plaza. Every year during the festive snow event, wait near the towering Weazel Plaza skyscraper at night until a red flare lights up the sky.
A group of heavily armed criminals rappels onto the roof just like the classic Christmas movie Die Hard.
Take them out in a festive rooftop gunfight and you unlock the rare WM 29 Pistol—a secret holiday weapon you keep forever!
Have you completed the Weazel Plaza Christmas event yet?"""
    },
    {
        "id": "gta_xmas_the_gooch_grinch",
        "title": "Christmas Special: How to Catch The Gooch (GTA Grinch)",
        "hook": "Watch your pockets this Christmas in GTA Online, because The Gooch is hunting players.",
        "text": """Watch your pockets this Christmas in GTA Online, because The Gooch is hunting players. Inspired by the Grinch, this creepy green monster randomly ambushes players who are carrying cash and snacks during the holiday event.
He knocks you down in the snow, steals ten thousand dollars from your wallet, and sprints away laughing into the night.
Chase him down and take him out before he disappears to recover your cash, earn a twenty-five thousand dollar bonus, and unlock the exclusive Gooch Mask!
Merry Christmas—and watch your back!"""
    },
    {
        "id": "gta_xmas_yeti_hunt_snow",
        "title": "Christmas Special: How to Hunt the Secret Yeti",
        "hook": "Deep in the snowy woods of Raton Canyon, a terrifying Yeti is stalking GTA players.",
        "text": """Deep in the snowy woods of Raton Canyon, a terrifying Yeti is stalking GTA players. During the Christmas snow event, drive up north until you get a mysterious message about a missing hiker and strange footprints.
Search the white area on your radar for five snowy clues—including a torn tent, an overturned jeep, and a bloody deer carcass.
Once you inspect all five clues between nine PM and six AM, the giant Yeti charges out of the blizzard!
Defeat him to unlock the exclusive Yeti Outfit for your wardrobe!"""
    },
    {
        "id": "gta_xmas_holiday_hauler_gifts",
        "title": "Christmas Special: Chase the Coca-Cola Holiday Truck",
        "hook": "A glowing red holiday truck drives around Los Santos dropping free Christmas gifts.",
        "text": """A glowing red holiday truck drives around Los Santos dropping free Christmas gifts. During Christmas Day in GTA Online, look for the festive eCola Happy Holidays Hauler cruising down the snowy highways playing jingle bells.
Follow closely behind the truck and it periodically drops glowing gift boxes right onto the snow-covered road.
Drive over them to collect free cash, snacks, festive sweaters, and rare holiday ammo!
Just be careful—other players in the lobby will be racing you for those presents!"""
    },
    {
        "id": "gta_xmas_snowball_launcher",
        "title": "Christmas Special: The Secret Snowball Launcher Weapon",
        "hook": "Did you know you can unlock a rapid-fire Snowball Launcher for Christmas in GTA?",
        "text": """Did you know you can unlock a rapid-fire Snowball Launcher for Christmas in GTA? While regular snowballs let you have fun fistfights in the snow, logging in during the holiday week rewards you with a full grenade-launcher style Snowball Launcher.
You can also pick up fresh snowballs anywhere on the ground by pressing left on the D-pad while unarmed.
Nothing beats launching snowballs at armored supercars or starting a massive lobby snowball war on Christmas Day!
Happy Holidays to every GTA player out there!"""
    },
    {
        "id": "gta_xmas_vice_city_snow_theory",
        "title": "Christmas Special: Will It Ever Snow in Vice City?",
        "hook": "Everyone is wondering if Rockstar will add Christmas snow to GTA 6 Vice City.",
        "text": """Everyone is wondering if Rockstar will add Christmas snow to GTA 6 Vice City. Even though Miami almost never sees real snow, Rockstar has turned Los Santos into a winter wonderland every December for over ten years.
Fans are already imagining cruising down Ocean Beach in a white blizzard, throwing snowballs on Vice Beach, and hunting festive Easter eggs in the Leonida swamps.
Even a rare tropical winter storm would make Christmas in GTA 6 unforgettable.
Would you want Christmas snow in Vice City? Drop a comment below!"""
    },

    # LOTE 6 (26/12 a 29/12) - MAIS CURIOSIDADES, LUGARES SECRETOS E MISSÕES
    {
        "id": "gta_secret_pacific_standard_vault",
        "title": "You Can Walk Inside the Pacific Standard Bank",
        "hook": "Most players never realize the Pacific Standard Bank is open in free roam.",
        "text": """Most players never realize the Pacific Standard Bank is open in free roam. Located right in downtown Vinewood, the massive marble lobby from the classic four-player heist is completely accessible even outside of missions.
You can walk straight through the front doors, explore the teller counters, and head downstairs toward the heavy steel vault gates.
It is one of the best hidden hangout spots for roleplay or escaping police chases in the city!"""
    },
    {
        "id": "gta_secret_secret_alien_egg_mission",
        "title": "The Secret Alien Egg Resupply Mission",
        "hook": "There is a legendary secret UFO mission in GTA Online that takes 600 tries to unlock.",
        "text": """There is a legendary secret UFO mission in GTA Online that takes 600 tries to unlock. After completing six hundred Gunrunning Bunker resupply missions, launch one more between nine PM and eleven PM.
Instead of a normal supply run, Agent 14 calls you in a panic and sends you to a crashed flying saucer in the Chiliad swamp.
Surrounding the glowing wreckage are dead scientists and a mysterious pulsing Alien Egg—and hostile aliens spawn to stop you from taking it!"""
    },
    {
        "id": "gta_secret_hidden_casino_penthouse",
        "title": "Secret Details Inside the Diamond Casino Vault",
        "hook": "Rockstar hid insane secret details inside the Diamond Casino you only see once.",
        "text": """Rockstar hid insane secret details inside the Diamond Casino you only see once. When scoping out the vault or sneaking through the basement corridors during the heist, look closely at the security monitors and paintings.
You can spot subtle references to Vice City, Red Dead Redemption, and even hidden blueprints for future robberies.
Plus, if you win the Lucky Wheel mystery prize, there is a tiny chance of winning a super rare Lost Slamvan you cannot buy anywhere!"""
    },
    {
        "id": "gta_secret_mount_chiliad_cable_car",
        "title": "The Hidden Mural Secret at the Cable Car Station",
        "hook": "The most famous mystery in gaming history is painted right on this mountain wall.",
        "text": """The most famous mystery in gaming history is painted right on this mountain wall. Take the Paleto Bay cable car all the way to the summit of Mount Chiliad and step inside the station.
Right there on the concrete wall is the cryptic Mount Chiliad Mural—showing an eye at the top, a UFO, a cracked egg, and a stick-figure jetpack.
Over ten years later, players still debate every single line on that wall!"""
    },
    {
        "id": "gta_secret_franklin_aunt_house",
        "title": "Weird Details Inside Lester's Creepy House",
        "hook": "If you look closely inside Lester Crest's house, you will find some weird secrets.",
        "text": """If you look closely inside Lester Crest's house, you will find some weird secrets. During Story Mode cutscenes, fans zoomed in on the messy shelves and whiteboards around his living room.
Lester has action figures, conspiracy maps of UFO sightings, old arcade posters, and sticky notes tracking every major criminal in Los Santos.
Even his computer screens show active hacking terminals monitoring government agencies in real time!"""
    },
    {
        "id": "gta_secret_secret_car_impound",
        "title": "How to Never Lose Your Rare Cars in Story Mode",
        "hook": "Did you know the police impound saves your rare cars even if you abandon them?",
        "text": """Did you know the police impound saves your rare cars even if you abandon them? In GTA 5 Story Mode, if you spend hundreds of thousands upgrading a rare street car and leave it behind during a mission, do not panic.
Instead of vanishing forever, the car is towed to the Mission Row Police Impound downtown.
Just walk up to the side gate, pay two hundred fifty dollars, and drive your customized ride right back out!"""
    },
    {
        "id": "gta_secret_underwater_hatch_morse2",
        "title": "The Secret Underwater Cave Near Pacific Bluffs",
        "hook": "There is a hidden underwater sea cave in GTA 5 that leads to a secret cove.",
        "text": """There is a hidden underwater sea cave in GTA 5 that leads to a secret cove. Head to the eastern rocky coastline near Mount Gordo and dive beneath the crashing waves.
Hidden behind jagged underwater rocks is a natural sea tunnel large enough to swim straight through.
Pop out on the other side and you will find a secluded, glowing cavern completely hidden from helicopters and radar above!"""
    },
    {
        "id": "gta_secret_rare_hearse_spawn",
        "title": "How to Spawn the Secret Romero Hearse",
        "hook": "You can force a super rare spooky Hearse to spawn at the Los Santos church.",
        "text": """You can force a super rare spooky Hearse to spawn at the Los Santos church. Head over to the Hill Valley Church in Pacific Bluffs and check the parking lot near the cemetery.
If you have a friend who already owns the Romero Hearse drive past, or you launch a specific MC resupply mission there, a black Hearse with a coffin in the back spawns right outside.
Drive it straight into your garage to keep one of the spookiest rides in the game!"""
    },
    {
        "id": "gta_secret_trevor_mother_easter",
        "title": "The Bizarre Secret Ending for Trevor's Mom",
        "hook": "There is a secret post-credits mission with Trevor that most players completely missed.",
        "text": """There is a secret post-credits mission with Trevor that most players completely missed. After finishing the main story of GTA 5, switch to Trevor and walk inside his dusty trailer in Sandy Shores.
Waiting at the kitchen table is his real mother, demanding he steal a Deludamol van full of pills from a pharmacy.
Once you deliver the van back to his trailer and step inside, she has vanished into thin air—leaving players wondering if she was ever even there!"""
    },
    {
        "id": "gta_secret_secret_yacht_captain",
        "title": "Secret Things You Can Do on Your Galaxy Super Yacht",
        "hook": "Most GTA players own a Super Yacht and never use its coolest secret feature.",
        "text": """Most GTA players own a Super Yacht and never use its coolest secret feature. Walk up to the bridge and talk to Captain Darcy, or turn on your Yacht Air Defenses from the interaction menu.
Even fighter jets and Oppressor Mk Twos trying to grief you will get blasted straight out of the sky automatically!
Plus, you can even unlock a free Captain's Outfit by completing all six Super Yacht Life missions!"""
    },
    {
        "id": "gta_secret_secret_phone_cheats",
        "title": "Weird Secret Phone Numbers You Can Call in GTA 5",
        "hook": "Dialing secret numbers on your GTA 5 phone triggers crazy hidden effects.",
        "text": """Dialing secret numbers on your GTA 5 phone triggers crazy hidden effects. Open your contacts, press square or X to pull up the dial pad, and type in 1-999-367-3767—which spells EMPEROR.
Instantly, a massive fiery explosion erupts high in the sky above your head, and your phone turns completely black!
Another secret number, 1-999-759-3255, launches you straight into the sky with zero parachute! Try them in Story Mode!"""
    },
    {
        "id": "gta_secret_secret_bunker_shooting",
        "title": "The Secret Bunker Shooting Range Reward",
        "hook": "Beating this hidden shooting range challenge gives you free permanent explosive upgrades.",
        "text": """Beating this hidden shooting range challenge gives you free permanent explosive upgrades. Inside your Gunrunning Bunker, buy the Shooting Range upgrade and complete all three tiers of target challenges.
Not only do you unlock exclusive metallic weapon tints, you also permanently increase your character's carrying capacity for sticky bombs, grenades, and RPG rockets!
It is one of the best hidden permanent buffs in GTA Online!"""
    },

    # ESPECIAIS DE ANO NOVO (30/12, 31/12 e 01/01/2027)
    {
        "id": "gta_nye_fireworks_launcher",
        "title": "New Year's Special: Free Fireworks Launcher & Celebrations",
        "hook": "Every New Year's Eve, GTA Online lights up the sky with secret fireworks.",
        "text": """Every New Year's Eve, GTA Online lights up the sky with secret fireworks. Logging in between December thirtieth and January first rewards players with a free Firework Launcher and twenty colorful rockets.
Head up to Vinewood Sign or the top of Maze Bank Tower with your friends at midnight and fire them over the skyline of Los Santos.
It is one of the best yearly traditions in gaming! Are you celebrating New Year's in GTA?"""
    },
    {
        "id": "gta_nye_maze_bank_midnight",
        "title": "New Year's Special: Best Secret Spots to Watch Fireworks",
        "hook": "Here are the three best secret spots in GTA to celebrate New Year's at midnight.",
        "text": """Here are the three best secret spots in GTA to celebrate New Year's at midnight. Number one: the roof of the Diamond Casino, where you can pop champagne and overlook the whole city.
Number two: the top of Mount Chiliad, giving you a three-hundred-sixty-degree view of the entire map.
And number three: the deck of your Super Yacht anchored off Vespucci Beach with the hot tub running!
Which spot are you choosing for New Year's?"""
    },
    {
        "id": "gta_nye_best_secrets_2026",
        "title": "New Year's Special: Top 3 GTA Secrets to Try Before 2027",
        "hook": "Before 2027 begins, make sure you have tried these three insane GTA secrets.",
        "text": """Before 2027 begins, make sure you have tried these three insane GTA secrets. First, dive to the sunken UFO off Paleto Bay if you have never seen it in person.
Second, break into the secret Great Chaparral mineshaft with a sticky bomb to uncover the vintage murder mystery.
And third, unlock the Navy Revolver or Stone Hatchet before your next heist!
Which secret on this list have you already done?"""
    },
    {
        "id": "gta_nye_happy_new_year_2027",
        "title": "New Year's Eve: Countdown to 2027 in Vice City",
        "hook": "As we count down the final hours to 2027, the hype for Vice City is unreal.",
        "text": """As we count down the final hours to 2027, the hype for Vice City is unreal. Millions of players around the world are closing out 2026 by grinding final heists, popping fireworks in Los Santos, and hunting every last Easter egg.
Whether you are playing solo, running with your crew, or exploring hidden mysteries, thank you for being part of this community all year long.
Drop your 2027 gaming goals in the comments below!"""
    },
    {
        "id": "gta_nye_champagne_yacht_party",
        "title": "New Year's Eve: How to Pop Free Champagne Anywhere",
        "hook": "Did you know you can carry Blêuter'd Champagne in your inventory for New Year's?",
        "text": """Did you know you can carry Blêuter'd Champagne in your inventory for New Year's? Head into the Diamond Casino bar or your Nightclub VIP area and grab a bottle of celebratory champagne.
Even better, step onto your Super Yacht or Penthouse balcony, open your Interaction Menu, and set your celebratory action to Pop Champagne.
Spray it over your supercars at midnight to ring in 2027 in true Los Santos billionaire style!"""
    },
    {
        "id": "gta_nye_midnight_ghost_event",
        "title": "New Year's Eve: Spooky Midnight Mysteries to Hunt Tonight",
        "hook": "If you are staying up until midnight on New Year's Eve, go hunt these timed secrets.",
        "text": """If you are staying up until midnight on New Year's Eve, go hunt these timed secrets. At eleven PM, climb Mount Gordo to witness the ghost of Jolene Cranley-Evans floating above the bloody cliffside.
Then fly over to Fort Zancudo or Mount Chiliad between one AM and three AM to spot hovering UFOs in the night sky.
Starting the New Year with GTA's creepiest timed Easter eggs is a classic tradition!"""
    },
    {
        "id": "gta_nye_welcome_2027_vice",
        "title": "Happy New Year 2027: What's Coming Next for GTA",
        "hook": "Happy New Year 2027! Here is to the biggest year ever for GTA mysteries.",
        "text": """Happy New Year 2027! Here is to the biggest year ever for GTA mysteries. From hidden underground bunkers and swamp cults in Leonida to the wildest Easter eggs ever packed into an open world, this year is going to be unforgettable.
Make sure you are following the page because we are uncovering new secrets, rare items, and hidden locations every single day of 2027.
Happy New Year from GTA 6 Mysteries!"""
    },
    {
        "id": "gta_nye_2027_first_heist",
        "title": "New Year 2027: Best Way to Make Millions on Day One",
        "hook": "Start 2027 rich in GTA Online with this secret solo money method.",
        "text": """Start 2027 rich in GTA Online with this secret solo money method. Instead of grinding low-paying contact missions, combine the Cayo Perico Heist with the Cluckin Bell Farm Raid and daily Stash House raids.
You can pull in over two million dollars completely solo in just a couple of hours.
Plus, always check the daily Shipwreck chest on the beach for easy extra cash and a free pirate outfit!"""
    },
    {
        "id": "gta_nye_2027_hidden_trophies",
        "title": "New Year 2027: Rare Secret Trophies Most Players Miss",
        "hook": "Start 2027 by unlocking the rarest hidden trophies in your GTA Arcade.",
        "text": """Start 2027 by unlocking the rarest hidden trophies in your GTA Arcade. Inside the Shiny Wasabi Kitty Claw machine, there is a secret plushie collection that almost nobody ever completes.
Even rarer, winning the Kitty Claw plushies unlocks exclusive hidden T-shirts and glass display trophies inside your Arcade office.
Are you brave enough to grind the claw machine in 2027? Comment below!"""
    }
]


def get_gta6_stories() -> List[Dict[str, str]]:
    """Retorna apenas os roteiros 100% focados em GTA 6 com CTA completo."""
    result = []
    for s in VIRAL_STORIES:
        if s.get("id", "").startswith("gta6_"):
            copy_s = dict(s)
            copy_s["text"] = ensure_cta(copy_s["text"])
            result.append(copy_s)
    return result


def get_random_story() -> Dict[str, str]:
    """Retorna um roteiro aleatório 100% focado em GTA 6 com CTA completo."""
    import random
    return random.choice(get_gta6_stories())
