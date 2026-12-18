# The script of the game goes in this file.

init python:
    from abc import ABC, abstractmethod
    class world_data:
        def __init__(self, name, image):
            self.name = name
            self.image = image
            self.contents = []
        
        def add_content(self, new):
            self.contents.append(new)
        
        def remove_content(self, target):
            self.contents.remove(target)
        
        def set_all_active(self):
            for c in self.contents:
                c.set_active(True)

    class world_content(ABC):
        @abstractmethod
        def on_interact():
            pass

        def set_active(self, state):
            self.active = state
        
    class door(world_content):
        def __init__(self, image, nextLocation):
            self.image = image
            self.nextLocation = nextLocation
            self.active = True

        def on_interact(self):
            config.allow_skipping = True
            player.move_to(self.nextLocation)
    
    class interactable(world_content):
        def __init__(self, image, label, disableSelf):
            self.image = image
            self.label = label
            self.active = True
            self.disableSelf = disableSelf

        def on_interact(self):
            config.allow_skipping = True
            if self.disableSelf:
                self.set_active(False)
            renpy.call(self.label)

    
    class player_data:
        inventory = []
        memories = []
        sunlight = 0
        def __init__(self, location):
            self.currLocation = location
        
        def add_item(self, item):
            self.inventory.append(item)
        
        def remove_item(self, item):
            self.inventory.remove(item)
        
        def has_item(self, item) -> bool:
            return self.inventory.contains(item)
        
        def add_memory(self, item):
            self.memories.append(item)
        
        def remove_memory(self, item):
            self.memories.remove(item)
        
        def has_memory(self, item) -> bool:
            return item in self.memories
        
        def modify_sunlight(self, amount):
            self.sunlight += amount
        
        def move_to(self, newLocation):
            self.currLocation = newLocation
            renpy.jump("show_current_world_location")
        
        def curr_location(self) -> world_data:
            return self.currLocation
    
    class item_data:
        def __init__(self, name, description):
            self.name = name
            self.description = description
    
    class memory_data(item_data):
        def __init__(self, name, description, value):
            self.name = name
            self.description = description
            self.value = value
    
    def buy_item(shop, memory, price, fail_label):
        if player.sunlight >= price:
            player.sunlight -= price
            player.add_memory(memory)
            shop.remove(memory)
        else:
            renpy.hide_screen("shop")
            renpy.jump(fail_label)
    
    def sell_item(shop, memory, price, fail_label):
        if len(player.memories) <= 1:
            renpy.hide_screen("shop")
            renpy.jump(fail_label)
        else:
            player.remove_memory(memory)
            shop.append(memory)
            player.sunlight += price
    
    def discard_item(memory):
        player.remove_memory(memory)
    
    def set_world_active(data):
        data.set_all_active()

    def do_nothing():
        pass
    ##################### WORLD LOCATIONS #####################

    ##### TESTING #####
    testWorld = world_data("test world", "bg.png")
    testObject = interactable("test/%s.png", "test_label", True)
    testWorld.add_content(testObject)

    ##### WORLD DATA INITIALIZATION #####
    landsEndWorld = world_data("Land's End", "backgrounds/landsend.png")
    emporiumWorld = world_data("The Emporium", "backgrounds/emporium.png")
    campWorld = world_data("Camp", "backgrounds/camp.png")
    mainstWorld = world_data("Mainst", "backgrounds/mainst.png")
    coastWorld = world_data("Coast", "backgrounds/coast.png")
    houseWorld = world_data("House", "backgrounds/house.png")
    townhallWorld = world_data("Townhall", "backgrounds/townhall.png")
    wharfWorld = world_data("Wharf", "backgrounds/wharf.png")
    libraryWorld = world_data("Library", "backgrounds/library.png")

    ##### LANDS END #####
    landsEndCamp = door("sprites/bgsprites/landsend/landsend camp %s.png", campWorld)
    landsEndEmporium = door("sprites/bgsprites/landsend/landsend emporium %s.png", emporiumWorld)
    landsEndMainst = door("sprites/bgsprites/landsend/landsend mainst %s.png", wharfWorld)
    landsEndTownhall = door("sprites/bgsprites/landsend/landsend townhall %s.png", townhallWorld)
    landsEndWorld.add_content(landsEndCamp)
    landsEndWorld.add_content(landsEndEmporium)
    landsEndWorld.add_content(landsEndMainst)
    landsEndWorld.add_content(landsEndTownhall)

    ##### EMPORIUM #####
    emporiumCollector = interactable("sprites/bgsprites/emporium/collector %s.png", "emporium_collector_talk", True)
    emporiumMemories = interactable("sprites/bgsprites/emporium/emporium memories %s.png", "emporium_memories_text", False)
    emporiumSunlight = interactable("sprites/bgsprites/emporium/emporium sunlight %s.png", "emporium_sunlight_text", False)
    emporiumExit = door("sprites/bgsprites/arrow l %s.png", landsEndWorld)
    emporiumWorld.add_content(emporiumCollector)
    emporiumWorld.add_content(emporiumMemories)
    emporiumWorld.add_content(emporiumSunlight)
    emporiumWorld.add_content(emporiumExit)

    ##### CAMP #####
    campBjorn = interactable("sprites/bgsprites/camp/bjorn %s.png", "scavenger_convo", True)
    campCanopy = interactable("sprites/bgsprites/camp/camp canopy %s.png", "camp_canopy_text", False)
    campFirepit = interactable("sprites/bgsprites/camp/camp firepit %s.png", "camp_firepit_text", False)
    campWater = interactable("sprites/bgsprites/camp/camp water %s.png", "camp_water_text", False)
    campLandsEnd = door("sprites/bgsprites/camp/camp landsend %s.png", landsEndWorld)
    campWorld.add_content(campBjorn)
    campWorld.add_content(campCanopy)
    campWorld.add_content(campFirepit)
    campWorld.add_content(campWater)
    campWorld.add_content(campLandsEnd)

    ##### MAIN STREET ######
    mainstEmptyHouse = interactable("sprites/bgsprites/mainst/mainst emptyhouse %s.png", "mainst_emptyhouse_text", False)
    mainstSign = interactable("sprites/bgsprites/mainst/mainst sign %s.png", "mainst_sign_text", False)
    mainstKaraHouse = door("sprites/bgsprites/mainst/mainst karahouse %s.png", houseWorld)
    mainstWharf = door("sprites/bgsprites/mainst/mainst wharf %s.png", wharfWorld)
    mainstCoast = door("sprites/bgsprites/mainst/mainst coast %s.png", coastWorld)
    mainstWorld.add_content(mainstEmptyHouse)
    mainstWorld.add_content(mainstSign)
    mainstWorld.add_content(mainstKaraHouse)
    mainstWorld.add_content(mainstWharf)
    mainstWorld.add_content(mainstCoast)

    ##### COAST #####
    coastCrabtrap = interactable("sprites/bgsprites/coast/coast crabtrap %s.png", "coast_crabtrap_text", False)
    coastMoonlight = interactable("sprites/bgsprites/coast/coast moonlight %s.png", "coast_moonlight_text", False)
    coastMushroom = interactable("sprites/bgsprites/coast/coast mushrooms %s.png", "coast_mushrooms_text", False)
    coastMainst = door("sprites/bgsprites/coast/coast mainst %s.png", mainstWorld)
    coastWorld.add_content(coastCrabtrap)
    coastWorld.add_content(coastMoonlight)
    coastWorld.add_content(coastMushroom)
    coastWorld.add_content(coastMainst)

    ##### HOUSE #####
    houseBed = interactable("sprites/bgsprites/house/house bed %s.png", "house_bed_text", False)
    houseMemory = interactable("sprites/bgsprites/house/house memory %s.png", "house_memory_text", False)
    houseWindow = interactable("sprites/bgsprites/house/house window %s.png", "house_window_text", False)
    houseKara = interactable("sprites/bgsprites/house/kara %s.png", "kara_convo", True)
    houseMainst = door("sprites/bgsprites/house/house mainst %s.png", mainstWorld)
    houseWorld.add_content(houseBed)
    houseWorld.add_content(houseMemory)
    houseWorld.add_content(houseWindow)
    houseWorld.add_content(houseKara)
    houseWorld.add_content(houseMainst)

    ##### TOWN HALL #####
    townhallCorkboard = interactable("sprites/bgsprites/townhall/townhall corkboard %s.png", "townhall_corkboard_text", False)
    townhallAndres = interactable("sprites/bgsprites/townhall/Andres %s.png", "andres_convo", True)
    townhallMainst = door("sprites/bgsprites/townhall/townhall mainst %s.png", landsEndWorld)
    townhallLibrary = door("sprites/bgsprites/townhall/townhall library %s.png", libraryWorld)
    townhallWorld.add_content(townhallCorkboard)
    townhallWorld.add_content(townhallAndres)
    townhallWorld.add_content(townhallMainst)
    townhallWorld.add_content(townhallLibrary)

    ##### LIBRARY #####
    libraryBookshelf = interactable("sprites/bgsprites/library/library bookshelf %s.png", "library_bookshelf_text", False)
    libraryWindow = interactable("sprites/bgsprites/library/library window %s.png", "library_window_text", False)
    libraryRaina = interactable("sprites/bgsprites/library/raina %s.png", "raina_convo", True)
    libraryTownhall = door("sprites/bgsprites/library/library townhall %s.png", townhallWorld)
    libraryWorld.add_content(libraryBookshelf)
    libraryWorld.add_content(libraryWindow)
    libraryWorld.add_content(libraryRaina)
    libraryWorld.add_content(libraryTownhall)

    ##### WHARF #####
    wharfFisherman = interactable("sprites/bgsprites/wharf/fisherman %s.png", "fisherman_convo_1", True)
    wharfBarrel = interactable("sprites/bgsprites/wharf/wharf barrel %s.png", "wharf_barrel_text", False)
    wharfShack = interactable("sprites/bgsprites/wharf/wharf shack %s.png", "wharf_shack_text", False)
    wharfMainst = door("sprites/bgsprites/wharf/wharf mainst %s.png", mainstWorld)
    wharfLandsend = door("sprites/bgsprites/wharf/wharf landsend %s.png", landsEndWorld)
    wharfWorld.add_content(wharfFisherman)
    wharfWorld.add_content(wharfBarrel)
    wharfWorld.add_content(wharfShack)
    wharfWorld.add_content(wharfMainst)
    wharfWorld.add_content(wharfLandsend)

    ##################### INITIALIZATION #####################
    player = player_data(emporiumWorld)

    ##################### ITEMS #####################

    ##### TESTING #####
    testItem1 = item_data("test item 1", "it's a test item. it tests")
    testItem2 = item_data("test item 2", "it's a test item. it tests. but #2")
    testItem3 = item_data("test item 3", "it's a test item. it tests. #3 this time")
    testItem4 = item_data("test item 4", "it's a test item. it tests. and it's a big #4 moment")
    player.add_item(testItem1)
    player.add_item(testItem2)
    player.add_item(testItem3)
    player.add_item(testItem4)

    ##################### MEMORIES #####################

    # mundane
    Memory1 = memory_data("Bread", "The smell of fresh bread. Baked not with love, but attention to detail, to quality. The warm scent cuts through the biting cold of winter.", 10)
    Memory2 = memory_data("A lone bloom", "A flower growing from within the cracks of concrete. Delicate and weak, reaching out into the meagre sunlight of the day.", 15)
    Memory3 = memory_data("Reading", "Reading a book, the contents no longer remembered, but the texture of the pages, the cool wind, the metal of a park bench remain.", 10)
    Memory4 = memory_data("A close one", "Tripping and barely managing to stop from hitting the cobblestones.", 10)
    Memory5 = memory_data("A cold morning", "Waking up to a cold morning and immediately rolling over to sleep. The harshness of the world can wait.", 5)
    Memory6 = memory_data("Illness", "A garbage bag. The smell of sickness. Taking a bite of food and throwing up. There’s illness going around.", 10)

    # scary
    Memory7 = memory_data("Abandoned", "The feeling of being alone. Abandoned. The cold months are coming. A torn blanket is the only protection.", 20)
    Memory8 = memory_data("Hiding", "A shouting voice. Clanging metal and falling ceramics. Hiding in the closet, hoping to be left alone just for today.", 20)
    Memory9 = memory_data("The Glass Boat Race", "I got invited to join one of the fishermen in the annual Pescasola Glass Boat Race. It was cool but seeing all of the animals below and seeing how far it goes down was terrifying!", 25)

    # happy
    Memory10 = memory_data("Raina", "Mayor Andres brought his daughter Raina to come visit us today and she’s super smart and pretty and cool. I hope we can be friends!", 15)
    Memory11 = memory_data("A Big Feast", "One of the nice fishermen by the docks had an extra big haul today so we had a big feast down by the beach! I love Pescasol so much!", 15)
    Memory12 = memory_data("Chocolate", "We got to try some fancy chocolate today from an out-of-towner visiting! I think humanity has peaked…", 10)

    # sad
    Memory13 = memory_data("A Fight", "Raina and I got into a huge fight about something stupid…I can’t remember what the fight was about but seeing her so angry with me felt horrible. I never want to fight with her again.", 20)
    Memory14 = memory_data("Another Family Leaves", "Another family moved out of Pescasola… There's so few of us left nowadays.", 20)
    Memory15 = memory_data("A Better World", "I dreamt of a better world again last night… The world was bright and sunlight was plentiful. Just to wake up to the darkness all over again.", 25)

    #### HISTORY
    # history A
    Memory16 = memory_data("Her Parents Leave", "“We’ll be gone for a few weeks this time, Niamh. Be good and listen to Andres. Don’t make trouble… sweet girl.” -Niamh's Parents\n\nThey left so early in the morning that day. I remember the fog blanketed over Pescasola’s docks that day. The gentle sound of the waves washing over the beach feels so different when the village isn’t awake yet. I hope they’re okay out there, wherever they are.", 40)
    Memory17 = memory_data("The Strange Boat", "“There was a weird boat out there, I’m telling you something is going on. We’re not alo-” -Random Man\n\nEveryone ended up just telling us kids that he had eaten some bad fish and drank seawater after being lost at sea for a while. Even now, I’m not sure what really happened that day.", 40)

    #history B
    Memory18 = memory_data("The Forgetful Fisherman", "“The fisherman by the docks? He doesn't hold onto memories anymore. You'd think its crazy but to be honest I've never seen anyone be so relaxed.”\n\nI wondered how a life like that could be relaxing. Wouldn't he be scared of forgetting what matters? I couldn't imagine living like that myself…", 45)

    #history C
    Memory19 = memory_data("A Buried Shame", "“Nobody can ever know. I won't even risk taking this one out to destroy it. I'll just... I'll…I'll flood it away. If I'm full of memories maybe it'll sink all the way to the back of my mind!”\n\nMy greatest shame. I'd have to consume an insane amount of sunlight to hide it away but I've been saving for years. It's gotta be worth it. Nobody can ever know…", 50)
    Memory20 = memory_data("The Pit of Sunlight", "“This could help so many people in Pescasola. I just have to be strong enough to hold it together for a few miles. Too dangerous to carry it all back and I don’t want anyone else to take it…”\n\nI found a pit full of sunlight miles outside of Pescasola in the forest while I was traveling to a nearby village to find some medicine for the mayor. It was greedy and probably stupid, but how could I resist trying to bring it all back for my village?", 50)

    player.add_memory(Memory1)
    player.add_memory(Memory2)
    player.add_memory(Memory3)
    player.add_memory(Memory4)
    player.add_memory(Memory5)
    player.add_memory(Memory6)
    player.add_memory(Memory7)
    player.add_memory(Memory8)
    player.add_memory(Memory9)
    player.add_memory(Memory10)
    player.add_memory(Memory11)
    player.add_memory(Memory12)
    player.add_memory(Memory13)
    player.add_memory(Memory14)
    player.add_memory(Memory15)
    player.add_memory(Memory16)
    player.add_memory(Memory17)
    player.add_memory(Memory18)
    player.add_memory(Memory19)
    player.add_memory(Memory20)
    
    collector_stock = []
    collector_stock.append(Memory3) #MAYBE CHANGE THIS TO BE ANOTHER MEMORY!
    currShopScreen = "buy"
    currMenuScreen = "memories"
    selectedItem: item_data = None
    selectedMemory: memory_data = None
    didBuyItem = False
    didTossItem = False
    
    config.keymap['player_menu'] = 'K_i'

transform large_size: 
    zoom 1.15 #adjust as required

transform half_size:
    zoom 0.5

transform move_col:
    xoffset 400
    yoffset -100

#move scavenger into correct space
transform move_scav:
    xoffset 400
    yoffset -100

transform move_fish:
    zoom 5


#Game Characters
define ni = Character('Niamh', color="#000000")

define girl = Character('The Girl', color="#000000")

define col = Character('The Collector', color="#000000")

define scav = Character('The Scavenger', color="#000000")

define fish = Character('The Fisherman', color="#000000")

define mayor = Character('Mayor Andres', color="#000000")

define raina = Character('Raina', color="#000000")

define kara = Character('Kara', color="#000000")

# The game starts here.

label start:
    $ config.allow_skipping = True

    # variables---------------------
    $ opening = True

    # fisherman_convo variables
    $ volyaTalked = False
    $ threwMemory = False

    # andres_convo variables
    $ andresTalked = False
    $ questAccepted = False

    # raina_convo variables
    $ rainaTalked = False
    $ rainaKnown = True
    $ helpAsked = False
    $ rainaQuest = False
    $ totalDonation = 0
    $ rainaRejected = False

    # scavenger_convo variables
    $ bjornTalked = False

    # obsessive_convo variables
    $ karaTalked = False
    $ candleOut = False

    show screen menu_button
    #jump show_current_world_location
    #show screen expression "world" pass(player.currLocation)

    scene coast
    with fade

    ni "Huh...?"

    ni "Ugh... my head."

    # Screen Fade
    scene coast
    with fade

    ni "What's... where am I?"

    "My head is pounding. I can't think straight. My vision fades in and out."

    "As I try to reach for the memory of how I got here, I'm assaulted by a deluge of conflicting memories."

    ni "These... so many memories. What— whose are these?"

    "I'm barely able to pluck out a single piece of useful information in the torrent."

    ni "The Collector..."

    ni "I need to find her."

    jump coast_opening

label show_current_world_location:
    $ set_world_active(player.curr_location())
    window hide
    $ config.allow_skipping = False
    $ renpy.stop_skipping()
    show screen expression "world" pass(player.curr_location(), True)
    $ renpy.pause(100000000, hard=True)

label coast_opening:
    hide screen say
    window hide

    jump mainst_opening

label mainst_opening:
    scene mainst
    with fade

    scene landsend
    with fade

    ni "The emporium... The Collector will be there."

    jump emporium_opening

label emporium_opening:
    scene emporium
    with fade

    ni "Collector..."

    show collector neutral at move_col
    with fade

    col "Niamh, what an unexpected face. I never thought I'd see you back in Pescasola."

    col "When did you get back?"

    ni "I... don't know."

    scene emporium
    show collector neutral at move_col
    with fade

    ni "Augh!"

    col "Ah, my apologies. I see there are more pressing matters at hand."

    show collector hand

    col "You've got an abundance of memories, and I'd be happy to take them off your hands."

    show screen expression "shop" pass(collector_stock, "collector_default_exit")
    jump show_current_world_location

#######EMPORIUM########

label emporium_collector_talk:
    "Welcome to my emporium. I hope you find the stock to your liking."
    show screen expression "shop" pass(collector_stock, "collector_default_exit")
    jump show_current_world_location

label emporium_sunlight_text:
    "Bottled sunlight, both decoration and a display of wealth, adorn the shelves of the Collector's emporium."
    jump show_current_world_location

label emporium_memories_text:
    "The emporium's stock of memories, stored as candles. I wonder what lies within?"
    jump show_current_world_location

label collector_broke_label:
    if opening:
        col "I thought you were in the business of selling your memories, not buying more..."
        col "Surely even in your pitiful state you can understand the difference between buying and selling, right?"
    else:
        col "Come now, you've not lost so many of your marbles you forget how money works, Niamh."
        col "Come back when you actually have sunlight to spend."
    jump show_current_world_location

label collector_last_memory_label:
    if opening:
        col "I know you're overwhelmed, but I think you'd rather keep a few memories of your own."
        col "It won't do to have you stumbling around town an amnesiac, yes?"
    else:
        col "Please don't sell me your last memory, Niamh. It may not look it, but I have principles, you know."
        col "If you're really that desperate to do that to yourself, I certainly won't be helping you."
    jump show_current_world_location

label collector_default_exit:
    if opening:
        show collector neutral at move_col
        if didBuyItem:
            col "Feeling better? Not that I don't appreciate the business, but I certainly hope it will be under better circumstances going forward."
            col "Don't do something so rash as overdosing on sunlight again, yes?"
            $ opening = False
            jump show_current_world_location
        else:
            col "I'm not sure you want to be wandering town in your condition... You may want to sell me at least one of your memories, that'll help take the load off."
            show screen expression "shop" pass(collector_stock, "collector_default_exit")
            jump show_current_world_location
    elif didBuyItem:
        col "A pleasure doing business with you. Please do come again."
    else:
        col "Return anytime if you do wish to make an exchange."
    jump show_current_world_location

#########CAMP###########

label scavenger_convo:

    "There's an older man lurking around the building."

    "He's got a sharp smile and attentive eyes, the second I make eye contact he immediately makes his way over to me."

    show screen talksprite("bjorn talk")
    with fade

    scav "Why hello there, little miss. I have an absolutely amazing deal for you."

    show screen talksprite("bjorn neutral")

    ni "Not interested."

    show screen talksprite("bjorn talk")

    scav "Woah, woah! No need to be so hasty!"

    scav "I saw you leaving the Collector's Emporium back there..."

    show screen talksprite("bjorn neutral")

    ni "And?"

    show screen talksprite("bjorn talk")

    scav "And that tells me you've likely got a head full of memories and, presumably, a few questions."

    scav "Lucky for you, I'm something of an expert around these parts."

    show screen talksprite("bjorn neutral")

    ni "An expert?"

    show screen talksprite("bjorn talk eyes closed")

    "A sly smirk creeps across the man's wrinkled face."

    scav "You'd be surprised what ol' Bjorn knows. Who's leaving, what people are searching for... I hear all kinds of things."

    show screen talksprite("bjorn neutral")

    ni "And what do you want in exchange?"

    show screen talksprite("bjorn talk eyes closed")

    scav "Ah! A clever one."

    scav "A little memory, perhaps? Nothing too precious, of course."

    scav "Just one little piece of your past in exchange for a little piece of information."

    show screen talksprite("bjorn neutral")

    ni "Sounds like a scam."

    hide screen talksprite
    show screen talksprite("bjorn talk")

    scav "A scam?"

    hide screen talksprite
    show screen talksprite("bjorn talk eyes closed")

    scav "My dear, if I were scamming you, I'd charge twice as much!"

    "He laughs at his own joke."

    scav "Now, what would you like to know?"

    jump scavenger_first_choices

label scavenger_first_choices:

    menu:

        "What kind of information do you have?":
            jump scavenger_information_pitch

        "Do you know where I can find the mayor?":
            jump scavenger_mayor

        "Why don't you sell your own memories?":
            jump scavenger_own_memories

        "I'm not interested.":
            jump scavenger_exit

label scavenger_information_pitch:

    hide screen talksprite
    show screen talksprite("bjorn neutral")

    ni "What kind of information do you have?"

    hide screen talksprite
    show screen talksprite("bjorn talk")

    scav "Oh, all sorts! For instance, did you know there's a reason nobody lives in the old houses near the edge of town?"

    hide screen talksprite
    show screen talksprite("bjorn neutral")

    ni "I thought they were just abandoned."

    "At this moment, I also remember seeing some light coming from one of them..."

    hide screen talksprite
    show screen talksprite("bjorn talk")

    scav "That's what they want you to think! Whole families used to live in those houses. Then one day, gone. Not a word, not a goodbye."

    hide screen talksprite
    show screen talksprite("bjorn neutral")

    ni "I'm pretty sure people just move away sometimes, Bjorn."

    hide screen talksprite
    show screen talksprite("bjorn talk")

    scav "Not all at once, they don't. And certainly not without taking their belongings."

    hide screen talksprite
    show screen talksprite("bjorn neutral")

    ni "So what happened to them?"

    hide screen talksprite
    show screen talksprite("bjorn talk")

    scav "Well, that's the interesting part. I heard they found something across the water, way off at one of the islands on the horizon."

    scav "Something they weren't supposed to find."

    hide screen talksprite
    show screen talksprite("bjorn neutral")

    ni "What sort of thing?"

    hide screen talksprite
    show screen talksprite("bjorn talk")

    scav "Now, that's the question, isn't it? I could tell you more, of course..."

    hide screen talksprite
    show screen talksprite("bjorn neutral")

    ni "For a memory?"

    hide screen talksprite
    show screen talksprite("bjorn talk eyes closed")

    scav "You've caught on! A little memory for a little insight. I'd say that's a bargain."

    hide screen talksprite
    show screen talksprite("bjorn neutral")

    ni "I think I'll pass."

    hide screen talksprite
    show screen talksprite("bjorn talk eyes closed")

    scav "Your loss. Could've been the most interesting thing you've heard all day."

    jump scavenger_first_choices

label scavenger_mayor:

    hide screen talksprite
    show screen talksprite("bjorn neutral")

    ni "Do you know where I can find the mayor?"

    hide screen talksprite
    show screen talksprite("bjorn talk")

    scav "Andres? Oh, yes, yes. Town hall, naturally."

    scav "The building here in Land's End with the big clock on it! Can't miss it."

    scav "Though I wouldn't go in there without knowing what you're getting yourself into."

    hide screen talksprite
    show screen talksprite("bjorn neutral")

    ni "Why?"

    hide screen talksprite
    show screen talksprite("bjorn talk")

    scav "I've heard he's been keeping a rather important secret. Something about an old lighthouse somewhere, perhaps? Or was it the fishing boats..."

    hide screen talksprite
    show screen talksprite("bjorn neutral")

    ni "You don't actually know, do you?"

    hide screen talksprite
    show screen talksprite("bjorn talk eyes closed")

    scav "I know enough to know there's something worth knowing!"

    hide screen talksprite
    show screen talksprite("bjorn neutral")

    ni "That's not very reassuring."

    hide screen talksprite
    show screen talksprite("bjorn talk")

    scav "Well, if you want the full story, I could always make you a deal."

    hide screen talksprite
    show screen talksprite("bjorn neutral")

    ni "No, thank you."

    hide screen talksprite
    show screen talksprite("bjorn talk eyes closed")

    scav "Suit yourself. Tell him I said hello!"

    jump scavenger_exit

label scavenger_own_memories:

    hide screen talksprite
    show screen talksprite("bjorn neutral")

    ni "Why don't you sell your own memories?"

    hide screen talksprite
    show screen talksprite("bjorn talk")

    scav "My own? Oh, heavens no!"

    hide screen talksprite
    show screen talksprite("bjorn neutral")

    ni "Why not? You seem pretty comfortable asking other people to do it."

    hide screen talksprite
    show screen talksprite("bjorn talk eyes closed")

    "Bjorn gives a little chuckle, though his smile doesn't quite reach his eyes."

    scav "Well, that's different, isn't it?"

    hide screen talksprite
    show screen talksprite("bjorn neutral")

    ni "How?"

    hide screen talksprite
    show screen talksprite("bjorn talk")

    scav "A man needs to know what he's worth. And what am I without my memories?"

    scav "Besides, I've spent a long time collecting them. It'd be a shame to throw all that hard work away."

    hide screen talksprite
    show screen talksprite("bjorn neutral")

    ni "So you just sell other people's?"

    hide screen talksprite
    show screen talksprite("bjorn talk eyes closed")

    "He shrugs, completely unbothered."

    scav "Someone has to make a living, little miss."

    hide screen talksprite
    show screen talksprite("bjorn neutral")

    ni "That's a pretty convenient way of looking at it."

    hide screen talksprite
    show screen talksprite("bjorn talk")

    scav "And a profitable one, too!"

    scav "Now, was there anything else? Or are you finally ready to hear one of my offers?"

    jump scavenger_first_choices

label scavenger_exit:

    hide screen talksprite
    show screen talksprite("bjorn neutral")

    ni "I should go."

    hide screen talksprite
    show screen talksprite("bjorn talk")

    scav "Of course, of course! Don't let me keep you."

    scav "But do come back if you find yourself in need of a little information."

    hide screen talksprite
    show screen talksprite("bjorn talk eyes closed")

    scav "Ol' Bjorn is always around!"

    hide screen talksprite
    with fade

    jump show_current_world_location
 

label camp_canopy_text:
    "It's so high up... I wonder if anyone has ever slept there."
    jump show_current_world_location

label camp_firepit_text:
    "A firepit! Nice and toasty."
    jump show_current_world_location

label camp_water_text:
    "Pescasola only survives because of how many fish are down there..."
    jump show_current_world_location


#######WHARF#########

label wharf_barrel_text:
    "Sometimes the fishermen will roll these for the kids to jump over."

    jump show_current_world_location

label wharf_shack_text:
    "They keep all the fishing equipment and the big catches in there. It kinda reeks."

    jump show_current_world_location

label fisherman_convo_1:

    if volyaTalked == True:
        jump fisherman_convo_repeat

    "An older man sits on the edge of the boardwalk. 
    He grips a fishing pole in his hands, although how he is able to catch anything from this high up eludes me."

    show screen talksprite("volya neutral")
    with fade

    "He looks tired, but in a content way. Like the lulling push and pull of the waves."

    show screen talksprite("volya talk eyes left")

    fish "You just gonna stand and stare, or are you gonna say hello?"

    show screen talksprite("volya neutral")

    "I jump slightly at the sudden voice. I don't know how long I was standing there."

    ni "Apologies. Do you know me? I'm Niamh. I'm from this village, I think."

    "He chuckles. His face is steady as stone, it's hard for me to tell what he's thinking."

    show screen talksprite("volya talk eyes closed")

    fish "Nope. Don't remember much of anything these days."

    show screen talksprite("volya neutral")

    menu:
        "Do you remember the mayor?":
            ni "Do you remember the mayor?"

            show screen talksprite("volya talk")

            fish "Didn't know we had one."

            show screen talksprite("volya neutral")

            ni "Did you sell the memory?"

            show screen talksprite("volya talk")

            fish "Can't sell what you never had."
        
            show screen talksprite("volya neutral")

        "What are you fishing for?":
            ni "What are you fishing for?"

            show screen talksprite("volya talk eyes left")

            fish "Why don't you grab a rod and find out?"

            show screen talksprite("volya neutral")

            ni "No, no thank you."

            show screen talksprite("volya talk")

            fish "Your loss."

            show screen talksprite("volya talk eyes closed")

            fish "Not really fishing for anything in particular. Just enjoying the ocean breeze."

            show screen talksprite("volya neutral")

            ni "Do you do this often?"

            show screen talksprite("volya talk")

            fish "I can't recall."
        
            show screen talksprite("volya neutral")

        "Are you running low on sunlight?":
            show screen talksprite("volya neutral")
        
    ni "Are you running low on sunlight?"

    show screen talksprite("volya talk")

    fish "Aren't we all these days?"

    show screen talksprite("volya neutral")

    menu:
        "Offer to share your sunlight.":
            jump fisherman_convo_2
        "Do not.":
            jump fisherman_convo_2

label fisherman_convo_2:

    show screen talksprite("volya talk")

    fish "I see that look, don't bother. I have no need for sunlight, 'cept for buying more bait."

    show screen talksprite("volya neutral")

    ni "Don't you have any memories you want to keep?"

    show screen talksprite("volya talk")

    fish "Nope."

    show screen talksprite("volya talk eyes left")

    fish "Do you?"

    show screen talksprite("volya neutral")

    "I open my mouth to speak, but hesitate. I'm not really sure of my response. Do I even have any memories I want to keep?"

    menu:
        "Of course.":
            ni "Of course."

            show screen talksprite("volya talk eyes closed")

            fish "If you say so. I don't know you nor your memories, maybe you got something real special in there."
        "No... maybe, I don't know.":
            ni "No... maybe, I don't know."
            
            show screen talksprite("volya talk eyes closed")

            "He chuckles. I'm caught off guard and I'm sure the confusion shows on my face."

            show screen talksprite("volya talk")

            fish "That sounds about right."

    show screen talksprite("volya talk eyes left")

    fish "If we were meant to hold onto our memories, they wouldn't fade so quick, would they?"

    show screen talksprite("volya talk eyes closed")

    fish "You can't get caught up in the past, you'll miss the whole present."

    show screen talksprite("volya neutral")

    ni "I suppose. But… what if I were to forget something I'd miss."

    show screen talksprite("volya talk")

    fish "Sit down with me."

    show screen talksprite("volya neutral")

    "I do. I swing my legs over the edge. 
    The boardwalk is damp, but looking out over the expansive ocean, I barely notice it."

    show screen talksprite("volya talk")

    fish "It's almost sunrise, you can see the light peaking over the water."

    # CG Goes here if we have one

    fish "Most of the folks 'round here see that shining light as a resource. Something to harvest, to hoard."

    show screen talksprite("volya talk eyes closed")

    fish "But it ain't none of that. It's warm and natural and a blessing upon this cold world."
    
    fish "And when you don't remember, every time you see it is like the first. 
    There's no need to hoard the past, when there's so much beauty in every present moment."

    show screen talksprite("volya neutral")

    "He turns to look at me. 
    His expression is the same flat stone, but his eyes shine with tears and kindness. It pushes me to talk."

    ni "I have too many memories. They make it hard to focus."

    ni "I can't even tell which ones are worth keeping, which ones are real."

    show screen talksprite("volya talk eyes left")

    fish "Well, I can't say I know what that's like. But what I do with any memory that sticks around..."

    show screen talksprite("volya talk")

    fish "I let the ocean take it."

    fish "You could do the same."

    show screen talksprite("volya neutral")

    menu:
        "Toss a memory into the water.":
            jump throw_memory
        "Do not.":
            "I stand abruptly."

            "This isn't helping me."

            jump no_throw_memory

label no_throw_memory:

    show screen talksprite("volya talk eyes left")

    fish "That's fine too."

    show screen talksprite("volya neutral")

    "I turn to go. I don't have the luxury of throwing away memories for nothing. 
    Any one of them might have the answers I'm looking for."

    show screen talksprite("volya talk eyes closed")

    fish "I hope you find your peace, even if it's in the past."

    show screen talksprite("volya neutral")

    hide screen talksprite 

    $ volyaTalked = True

    jump show_current_world_location

label throw_memory:

    show screen expression "toss"

    # extra line for bug reasons? not sure why but this fixes it

    fish "Hmm..."

    if not didTossItem:

        "I stand abruptly."

        show screen talksprite("volya talk eyes left")

        fish "Cold feet?"

        jump no_throw_memory
    # choice in which memory to throw goes here

    # if this is the last memory, jump to different scene
    if len(player.memories) == 1:
        jump fisherman_last_memory

    if threwMemory == False:
        show screen talksprite("volya talk")

        fish "Don't you feel lighter now?"

        show screen talksprite("volya neutral")

        menu:
            "Yes, I think I do.":
                "I don't say anything."
            "I feel sick.":
                "I don't say anything."

        "The memory of my past is gone and soon the memory of this entire conversation will fade."

        "I stand. It's time to go."

        show screen talksprite("volya talk")

        fish "Good luck, Niamh. I hope you find your peace."

        show screen talksprite("volya neutral")
    else:
        "I sit down on the pier again. He hands me another candle to light. 
        I repeat the same ritual as before and watch as the memory falls into the uncaring ocean."

        "I don't know if that helped."

        "I get up to leave."

        show screen talksprite("volya talk")

        fish "Take care, Niamh. I'll be here if you ever want to let another one go."

        show screen talksprite("volya neutral")

    $ threwMemory = True
    $ volyaTalked = True
    hide screen talksprite 
    jump show_current_world_location

label fisherman_convo_repeat:

    show screen talksprite("volya neutral")
    with fade

    show screen talksprite("volya talk")

    fish "Welcome back."

    if(threwMemory == False):
        fish "You change your mind?"
    else:
        fish "You here to let another piece of the past float away?"

    show screen talksprite("volya neutral")

    menu:
        "Nod.":
            jump throw_memory
        "Walk away.":
            if (threwMemory == False):
                ni "No. No I didn't."
            else:
                ni "No. No I'm not."
            
            show screen talksprite("volya talk")

            fish "Well, I'll be here if you change your mind."

    hide screen talksprite 
    jump show_current_world_location

label fisherman_last_memory:

    if volyaTalked == False:
        jump fisherman_last_memory_2

    ni "I think I get it now."
            
    show screen talksprite("volya talk")

    fish "I'm glad."
            
    show screen talksprite("volya neutral")

    ni "I don't want to stay locked in the past anymore."
            
    show screen talksprite("volya talk eyes closed")

    fish "If that's what you want."
            
    show screen talksprite("volya neutral")

    "He passes a candle to me. I only have one memory left, one last remnant of the past before I can be free. 
    Free like the fisherman, free like the birds and the fish."

    menu:
        "Light the candle.":
            "This is my last memory... Can I really just throw it away? Just like that?"
        "No":
            "No, no, I can't. It's the last connection I have. I stand up."

            ni "No. No it's not."
            
            show screen talksprite("volya talk")

            fish "Well, I'll be here if you change your mind."
    
            jump show_current_world_location
    
    menu:
        "Yes.":
            "The past is gone. I don't even remember it, and this is the last thing keeping me tied to something 
            I can't return to. I light the candle and watch as the past is consumed by the ocean."
            
            show screen talksprite("volya talk")

            fish "Why not grab a pole and join me?"

            show screen talksprite("volya neutral")

            girl "Yeah, okay. That sounds nice."

            show screen end_screen()

        "No.":
            "No, no, I can't. It's the last connection I have. I stand up."

            ni "No. No it's not."
            
            show screen talksprite("volya talk")

            fish "Well, I'll be here if you change your mind."
    
    jump show_current_world_location

label fisherman_last_memory_2:

    "This is my last memory... Can I really just throw it away? Just like that?"
    
    menu:
        "Yes.":
            "The past is gone. I don't even remember it, and this is the last thing keeping me tied to something 
            I can't return to. I light the candle and watch as the past is consumed by the ocean."
            
            show screen talksprite("volya talk")

            fish "Don't you feel lighter now?"

            show screen talksprite("volya neutral")

            girl "I do. I really do."
            
            show screen talksprite("volya talk")

            fish "That's good, that's good. Why not grab a pole and join me?"

            show screen talksprite("volya neutral")

            girl "Yeah, okay. That sounds nice."

            show screen end_screen()

        "No.":
            "No, no, I can't. It's the last connection I have. I stand up."

            ni "No. No it's not."
            
            show screen talksprite("volya talk")

            fish "Well, I'll be here if you change your mind."
    
    jump show_current_world_location


#########TOWN HALL#########

label townhall_corkboard_text:
    "Looks like the annual boat race is coming up soon!"
    jump show_current_world_location

label andres_convo:

    if andresTalked == True:
        jump andres_repeat

    "A kindly looking older man sits at the desk. He looks up from his papers as I approach him."

    show screen talksprite("andres talk")

    mayor "Niamh? Is that really you? I had heard you were back in town but I hadn't had time to go find you. 
    I'm so glad you made it back okay! Sit, sit, let's chat."

    show screen talksprite("andres neutral")

    ni "Hello, sir. I am back in Pescasola, but struggling a bit to tell what's really going on. 
    My memories are a mess... The Collector said I consumed too much sunlight."

    show screen talksprite("andres talk eyes closed")

    mayor "Please Niamh, call me Andres. I'm not sure how much of a mess you mean but I'm absolutely happy 
    to help. First thing though, have you spoken with Raina? She's been a wreck while you were gone, 
    poor girl couldn't focus on anything else but worrying about you."

    show screen talksprite("andres neutral")

    if rainaKnown == False:
        ni "I'm sorry, but who is Raina?"
    
        show screen talksprite("andres talk")

        mayor "Oh... She's your..."

        show screen talksprite("andres neutral")

        "He pauses for a long moment. She was probably someone important to me."
        
        show screen talksprite("andres talk eyes closed")

        mayor "I'll explain when we work on getting your memories back in order, how's that?"

        show screen talksprite("andres neutral")

        ni "Sure, she sounds nice enough."

        show screen talksprite("andres talk")

        mayor "Before we can get to that though, I need your help with something while 
        I finish up my tasks for the week, then we can sit down and really hammer out your memory issues."
        
        show screen talksprite("andres talk eyes closed")

        mayor "I want to give that my full attention, but I really do need to handle these things before I can do that. 
        Think you can help?"

        show screen talksprite("andres neutral")

        "I do want to get my memories back in order, but I don't know this man... Can I really trust him?"
    else:
        "I feel my cheeks heat suddenly at the mention of Raina."
        
        if rainaTalked == True:
            ni "Oh yes, I did run into her already."
        
            show screen talksprite("andres talk eyes closed")

            mayor "Thank goodness, it's been rough seeing my little girl so miserable and not being able to do 
            anything about it. She always seems to light up when you're around."
        else:
            ni "I haven't seen her yet, I should definitely go let her know I'm okay... 
            well as okay as I can be given the circumstances."

            show screen talksprite("andres talk")

            mayor "Please do, I'm not sure how much longer I can stomach seeing her like that. 
            Without you around I doubt she'd ever leave that library ever again."

        show screen talksprite("andres talk")

        mayor "In addition to Raina, I need your help with something while 
        I finish up my tasks for the week, then we can sit down and really hammer out your memory issues."
        
        show screen talksprite("andres talk eyes closed")

        mayor "I want to give that my full attention, but I really do need to handle these things before I can do that. 
        Think you can help?"

        show screen talksprite("andres neutral")

        "I'm glad he's willing to help me with all this. Based on what little memories I have, I think I can trust him."

    menu:
        "Sure, happy to help.":
            ni "Sure, happy to help."

            ni "What do you need from me?"

            show screen talksprite("andres talk")

            mayor "One of the villagers, a woman named Kara, has been completely obsessed with preserving one single memory. 
            Nobody is really sure what it is, but she has been completely entranced by it and doesn't really do 
            anything other than frantically try to collect more sunlight to preserve it."

            show screen talksprite("andres talk eyes closed")
            
            mayor "Honestly, I'm really worried about her."

            show screen talksprite("andres neutral")

            ni "Whatever it is must be super important to her..."

            "I wonder if any of my memories are that important to me. I can't tell anymore."

            ni "But, that does sound pretty bad. How can I help?"

            show screen talksprite("andres talk")

            mayor "I'm honestly not sure. People can struggle with stuff like this for so many different reasons. 
            Maybe start with just trying to talk to her? 
            It could end up being much easier to help her if you know what she's so obsessed with."

            show screen talksprite("andres neutral")

            ni "It's worth a shot. I'll give it a try."

            show screen talksprite("andres talk")

            mayor "Thanks, Niamh."

            mayor "She lives in the residental area, just tell her I sent you." 
            show screen talksprite("andres neutral")

            $ questAccepted = True

        "I'll get back to you on that.":
            ni "I'll get back to you on that."

            show screen talksprite("andres talk eyes closed")

            mayor "I understand, I'll be here handling all these other tasks when you're ready!"
            
            show screen talksprite("andres neutral")
            

    $ andresTalked = True
    hide screen talksprite
    jump show_current_world_location

label andres_repeat:

    mayor "Hello again."

    if questAccepted == False:
        mayor "Are you able to help with that task now?"
            
        show screen talksprite("andres neutral")

        menu:
            "Yes.":
                "I nod."

                ni "What do you need from me?"

                show screen talksprite("andres talk")

                mayor "One of the villagers, a woman named Kara, has been completely obsessed with preserving one single memory. 
                Nobody is really sure what it is, but she has been completely entranced by it and doesn't really do 
                anything other than frantically try to collect more sunlight to preserve it."

                show screen talksprite("andres talk eyes closed")
                
                mayor "Honestly, I'm really worried about her."

                show screen talksprite("andres neutral")

                ni "Whatever it is must be super important to her..."

                "I wonder if any of my memories are that important to me. I can't tell anymore."

                ni "But, that does sound pretty bad. How can I help?"

                show screen talksprite("andres talk")

                mayor "I'm honestly not sure. People can struggle with stuff like this for so many different reasons. 
                Maybe start with just trying to talk to her? 
                It could end up being much easier to help her if you know what she's so obsessed with."

                show screen talksprite("andres neutral")

                ni "It's worth a shot. I'll give it a try."

                show screen talksprite("andres talk")

                mayor "Thanks, Niamh."

                mayor "She lives in the residental area, just tell her I sent you." 
                show screen talksprite("andres neutral")

                $ questAccepted = True
            "Not yet.":
                ni "Not yet."

                show screen talksprite("andres talk eyes closed")

                mayor "I understand, I'll be here handling all these other tasks when you're ready!"
            
                show screen talksprite("andres neutral")
    else:
        mayor "Have you spoken to Kara yet?"
            
        show screen talksprite("andres neutral")

        ni "Not yet."

        show screen talksprite("andres talk")

        mayor "Let me know when you have. I'll be here."
            
        show screen talksprite("andres neutral")
    
    hide screen talksprite
    jump show_current_world_location


##########LIBRARY############

label library_bookshelf_text:
    "For such a small town, we sure do have an enormous book collection!"

    jump show_current_world_location

label library_window_text:
    "You can see the ocean from here. It's much prettier when the sun is out though..."

    jump show_current_world_location

label raina_convo:
    
    if player.has_memory(Memory10) == False and player.has_memory(Memory13) == False:
        $ rainaKnown = False
    else:
        $ rainaKnown = True

    if rainaTalked == True:
        jump raina_convo_repeat
    
    $ rainaTalked = True
    "A young girl sits in a comfortable looking chair. She has a book in her hands, 
    but quickly puts it down when I approach."

    "Her eyes light up when she sees me."

    show screen talksprite("raina talk smile")

    raina "Niamh! How are you? Where have you been all this time?"

    show screen talksprite("raina neutral")

    "She immediately goes for a hug. Her arms wrapping around me."

    if rainaKnown == False:

        "I hesitate, arms at my side. I don't know this person."

        menu:
            "Reject the hug.":
                "I push her away from me. She stumbles in surprise."

                ni "I'm sorry. Do I know you?"

                show screen talksprite("raina talk")

                raina "Haha, very funny... you are joking, right?"

                show screen talksprite("raina neutral")

                menu:
                    "I'm not.":
                        ni "I'm not joking. I don't know you."

                        show screen talksprite("raina talk")
                
                        raina "You got rid of me?"

                        show screen talksprite("raina neutral")

                        "She sounds heartbroken. I feel terrible, and I don't even remember her."

                        ni "I just... took on too many memories and I had to get rid of some. 
                        I didn't realize you were one of them."

                        show screen talksprite("raina talk smile")

                        raina "...That's okay! We can just get to know each other all over again."

                        "Her smile looks forced."

                        show screen talksprite("raina talk smile")

                        raina "I'm Raina. I've known you my whole life. We're.... friends."

                        show screen talksprite("raina neutral")

                        ni "...just friends?"

                        "She looks even sadder now."

                        show screen talksprite("raina talk smile")

                        raina "Maybe more than that."

                        show screen talksprite("raina neutral")

                        ni "Oh..."

                        "I feel my cheeks start to heat. I have no memory of her, but she was clearly important to me."

                        "I look away to hide the blush, and I notice a box full of bottles in the corner."

                        ni "What are those bottles for?"

                        show screen talksprite ("raina talk")

                        raina "Oh, the bottles..."

                        show screen talksprite ("raina neutral")

                        "She hesitates."

                        jump raina_convo_help

                    "Haha. Just kidding.":
                        ni "Haha. Just kidding! You got me! I was just joking around."

                        "It sounds fake even to me."

                        ni "Sorry, I do recognize you. Names are just tough right now. My memories are all mixed up."

                        show screen talksprite("raina talk smile")

                        raina "Oh gosh! That's okay!  I'm Raina, we've known each other our whole lives. 
                        How'd you manage to get your head all twisted up like that, love?"

                        show screen talksprite("raina neutral")

                        ni "I'm not sure, I was hoping the Mayor could help me figure all that out."

                        show screen talksprite("raina talk")

                        raina "Oh, yes, my father is in his office. He'll be so happy to see you again."

                        show screen talksprite("raina neutral")

                        if andresTalked == True:
                            ni "I've ready spoken with him. He needs me do something before he can help me."

                            show screen talksprite("raina talk")

                            raina "Oh... you should probably go do that."

                            show screen talksprite ("raina talk smile")

                            raina "Come back if you want to chat."
                        
                        else:
                            ni "Okay, great. I'll go see him now."

                            show screen talksprite("raina talk")

                            raina "Oh. Okay..."

                            show screen talksprite ("raina talk smile")

                            raina "Come back if you want to chat."

            "Return hug.":
                "I awkwardly return the hug."

                ni "Haha, I'm okay, I've been... around."

                "She pulls away from the hug, and looks at mem in confusion."

                show screen talksprite("raina talk")

                raina "You seem weird... Are you okay?"

                show screen talksprite("raina neutral")

                menu:
                    "I'm not.":
                        ni "No, I'm not."
                        
                        ni "I just... took on too many memories and I had to get rid of some. 
                        I didn't realize you were one of them."

                        show screen talksprite("raina talk smile")

                        raina "...That's okay! We can just get to know each other all over again."

                        "Her smile looks forced."

                        show screen talksprite("raina talk smile")

                        raina "I'm Raina. I've known you my whole life. We're.... friends."

                        show screen talksprite("raina neutral")

                        ni "...just friends?"

                        "She looks even sadder now."

                        show screen talksprite("raina talk smile")

                        raina "Maybe more than that."

                        show screen talksprite("raina neutral")

                        ni "Oh..."

                        "I feel my cheeks start to heat. I have no memory of her, but she was clearly important to me."

                        "I look away to hide the blush, and I notice a box full of bottles in the corner."

                        ni "What are those bottles for?"

                        show screen talksprite ("raina talk")

                        raina "Oh, the bottles..."

                        show screen talksprite ("raina neutral")

                        "She hesitates."

                        $ rainaTalked = True
                        jump raina_convo_help

                    "Haha. Just kidding.":
                        ni "Haha. Just kidding! You got me! I was just joking around."

                        "It sounds fake even to me."

                        ni "Sorry, I do recognize you. Names are just tough right now. My memories are all mixed up."

                        show screen talksprite("raina talk smile")

                        raina "Oh gosh! That's okay!  I'm Raina, we've known each other our whole lives. 
                        How'd you manage to get your head all twisted up like that, love?"

                        show screen talksprite("raina neutral")

                        ni "I'm not sure, I was hoping the Mayor could help me figure all that out."

                        show screen talksprite("raina talk")

                        raina "Oh, yes, my father is in his office. He'll be so happy to see you again."

                        show screen talksprite("raina neutral")

                        if andresTalked == True:
                            ni "I've ready spoken with him. He needs me do something before he can help me."

                            show screen talksprite("raina talk")

                            raina "Oh... you should probably go do that."

                            show screen talksprite ("raina talk smile")

                            raina "Come back if you want to chat."
                        
                        else:
                            ni "Okay, great. I'll go see him now."

                            show screen talksprite("raina talk")

                            raina "Oh. Okay..."

                            show screen talksprite ("raina talk smile")

                            raina "Come back if you want to chat."
    else:
        "I can't help but grin. I throw my arms around her and squeeze tight."

        ni "Raina! I've missed you so much."

        raina "You look rough, are you okay?"

        ni "My memories are a mess, the Collector said I consumed too much sunlight.
        But I'm working on it. How about you?"

        raina "I'm doing better now that you're here, I really missed you too... 
        I was wondering, if you're not busy, there's something I need to ask you about."

        ni "What's up? Does it have to do with these bottles?"

        "She sighs."

        jump raina_convo_help


    $ rainaTalked = True
    hide screen talksprite
    jump show_current_world_location

label raina_convo_help:

    $ helpAsked = True

    show screen talksprite ("raina talk")

    raina "Truth be told, I'm still trying to save up enough sunlight to get out of here. Did you want to help me?"

    show screen talksprite ("raina neutral")

    menu:
        "What do you need?":
            $ rainaQuest = True

            ni "What do you need?"

            show screen talksprite ("raina talk")

            raina "You'll help?"

            if rainaKnown == True:
                ni "Of course, I'll do anything for you."

                "The words exit my mouth before my brain has caught up. I can feel the blush rising."

                "Raina blushes too."

                show screen talksprite ("raina talk smile")

                raina "Thanks, love."
            else:
                ni "I mean... Yeah. I'll do what I can."

                raina "Thank you."

            raina "I only need around 100 more bottles, and then I'll be able to leave."

            menu:
                "Donate all sunlight":
                    $ totalDonation += player.sunlight

                    if player.sunlight >= 100 or totalDonation >= 100:
                        jump raina_ending_short
                    else:
                        show screen talksprite ("raina talk smile")

                        raina "Thank you, Niamh! This means so much to me."

                        ni "Hopefully, I can help you get some more. I'll be back soon."
                        
                "Don't donate yet":
                    ni "Alright, I'll see what I can do. I'll be back soon."
            
        "I can't.":
            ni "I can't. I'm sorry."

            raina "Oh..."

            ni "My memories are a mess right now, and I need to figure that out."

            if andresTalked == False:
                ni "I think the mayor might be able to help. So I need to talk to him first."

                show screen talksprite ("raina talk")

                raina "Oh... yes, of course. He's upstairs in his office. I think he was hoping to see you, actually."

                show screen talksprite ("raina neutral")
                
                ni "Okay, great. I'll go see him now."

                show screen talksprite ("raina talk smile")

                raina "Come back after?"

                show screen talksprite ("raina neutral")

                if rainaKnown == True:
                    ni "Of course."
                else:
                    ni "..."
            else:
                ni "The mayor said he'd help me after I did a task for him."

                show screen talksprite ("raina talk")

                raina "Oh... of course. You should probably help him with that."

                raina "Come back after you're done?"

                show screen talksprite ("raina neutral")

                if rainaKnown == True:
                    ni "Of course."
                else:
                    ni "..."
    
    hide screen talksprite
    jump show_current_world_location

label raina_convo_repeat:
    
    if rainaRejected == True:
        "Better not."
        jump show_current_world_location

    if helpAsked == False:
        raina "Hey Niamh. You have time to chat?"

        menu:
            "Yes.":
                "I nod."

                "She smiles."

                raina "Great, I actually have something to ask."

                jump raina_convo_help
            "No.":
                ni "No, sorry."

                raina "It's okay, just let me know when you are."
    else:
        if rainaQuest == True:
            raina "Did you bring more sunlight?"
            
            menu:
                "Donate all sunlight":
                    ni "Yup!"
                    $ totalDonation += player.sunlight

                    if player.sunlight >= 100 or totalDonation >= 100:
                        jump raina_ending_short
                    else:
                        show screen talksprite ("raina talk smile")

                        raina "Thank you, Niamh!"

                        ni "I'll try and get some more."
                        
                "Don't donate yet":
                    ni "No, not right now."

                    raina "Alright, no worries. Just let me know."
        else:
            raina "Did you change your mind about helping me?"
            
            menu:
                "Yes.":
                    ni "What do you need?"

                    show screen talksprite ("raina talk")

                    raina "You'll help?"

                    if rainaKnown == True:
                        ni "Of course, I'll do anything for you."

                        "The words exit my mouth before my brain has caught up. I can feel the blush rising."

                        "Raina blushes too."

                        show screen talksprite ("raina talk smile")

                        raina "Thanks, love."
                    else:
                        ni "I mean... Yeah. I'll do what I can."

                        raina "Thank you."

                    raina "I only need around 100 more bottles worth, and then I'll be able to leave."

                    menu:
                        "Donate all sunlight":
                            $ totalDonation += player.sunlight

                            if player.sunlight >= 100 or totalDonation >= 100:
                                jump raina_ending_short
                            else:
                                show screen talksprite ("raina talk smile")

                                raina "Thank you, Niamh! This means so much to me."

                                ni "Hopefully, I can help you get some more. I'll be back soon."
                                    
                        "Don't donate yet":
                            ni "Alright, I'll see what I can do. I'll be back soon."
                "No, sorry.":
                    ni "No, sorry."

                    raina "...It's okay. Let me know if you change your mind."
            
    hide screen talksprite
    jump show_current_world_location

label raina_ending_short:
    show screen talksprite ("raina talk")

    raina "This is... this is enough."

    show screen talksprite ("raina neutral")

    "She looks at the bottles of sunlight in disbelief."

    show screen talksprite ("raina talk smile")

    raina "...Niamh. Thank you... you have no idea what this means to me I---"

    show screen talksprite ("raina neutral")

    "She looks up at me and she looks serious in a way I've never seen. She's looking at me like..."

    show screen talksprite ("raina talk")

    raina "You should come with me."

    show screen talksprite ("raina neutral")

    ni "You mean...?"

    if rainaKnown == True:

        "She blushes."

        show screen talksprite ("raina talk")

        raina "I... I know we're friends but.... I like you, Niamh. Let's leave, we can go together and 
        with the excess of memories you have we can sell them to get by until we settle somewhere new.... 
        I want you to come with me."

        show screen talksprite ("raina neutral")

        menu:
            "Accept.":
                "I feel a matching blush cover my face."

                ni "I think- No, I mean... I like you too. Let's get out of here... together."

                "Her smile is worth all the sunlight in the world."

                show screen end_screen()

            "Reject her.":
                ni "..."

                ni "I'm sorry, Raina. I can't. You understand why right?"

                show screen talksprite ("raina talk")

                raina "Oh, um. Okay... My father! 
                He's in his office if you wanted to see him. I have to go now, I'm sorry."

                show screen talksprite ("raina neutral")

                ni "It's not-"

                hide screen talksprite
                with fade
                
                "Raina runs away with heartbroken eyes before I can finish."

                "..."

                "I'll talk to her again, once I've figured out what happened to me."

                $ rainaRejected = True
    else:

        "She takes a deep breath."

        show screen talksprite ("raina talk")

        raina "Look. I know you don't remember me. But... but I like you Niamh. Let's leave, we can go together and 
        with the excess of memories you have we can sell them to get by until we settle somewhere new.... 
        I want you to come with me."

        raina "I want you to know me again."

        "I'm frozen. I don't know what to do. I don't want to make her upset."

        "But I don't know this person."

        menu:
            "Reject her.":
                ni "..."

            "Reject her.":
                ni "..."

            "Reject her.":
                ni "..."

        ni "I'm sorry. But... I don't remember you."

        "She looks like she expected this, but I can see tears appear in her vision."

        show screen talksprite ("raina talk")

        raina "Okay... um, my father! 
        He's in his office if you wanted to see him. I have to go now, I'm sorry."
        
        show screen talksprite ("raina neutral")

        hide screen talksprite
        with fade

        "Raina runs away with heartbroken eyes. I don't try and stop her."

        "..."

        "I'm sorry Raina."

        $ rainaRejected = True

    hide screen talksprite
    jump show_current_world_location


########COAST#############

label coast_crabtrap_text:
    "This doesn't look like it would keep those pinchy monsters trapped very well…"

    jump show_current_world_location

label coast_moonlight_text:
    "I wonder what moonlight tastes like…"

    jump show_current_world_location

label coast_mushrooms_text:

    if player.has_memory(Memory10) == False and player.has_memory(Memory13) == False:
        $ rainaKnown = False
    else:
        $ rainaKnown = True

    if rainaKnown == False:
        "Pretty mushrooms! I wonder if anyone here knows what they're called."
    else:
        "Pretty mushrooms! I bet Raina would know exactly what they are."


    jump show_current_world_location


##########MAIN STREET##########

label mainst_emptyhouse_text:
    "Nobody's lived there for years..."

    jump show_current_world_location

label mainst_sign_text:
    "We Pescasolans really do love us some fish."
    
    jump show_current_world_location


#########KARA'S HOUSE#########

label house_bed_text:
    "It looks barely slept in..."

    jump show_current_world_location

label house_memory_text:
    "I can't imagine any single memory could be worth all of this."

    jump show_current_world_location

label house_window_text:
    "Somehow even the window view here seems bleak."

    jump show_current_world_location

label kara_convo:

    if candleOut == True:

        "She no longer wishes to speak to me. But at the very least, I seem to have saved her life."

        jump show_current_world_location

    if karaTalked == False:
        "The house is in a terrible state. Dust covers the furniture, and the walls are cracked and peeling. 
        Old bottles lie scattered across the floor."

        "In the middle of the room, a woman sits hunched over, hands clenched around a single candle."

        "Its flame is barely flickering. The wax has almost completely melted away."
        $ karaTalked = True

    show screen talksprite("kara neutral")
    with fade

    if questAccepted == True:
        ni "Hello... Are you Kara?"
    else:
        ni "Hello?"

    show screen talksprite("kara shock")

    kara "Who are you? Did someone send you here?"

    show screen talksprite("kara neutral")

    if questAccepted == False:
        ni "No, I just... walked in."

        show screen talksprite("kara shock")

        kara "Get out! Now!"

        show screen talksprite("kara neutral")

        "Maybe I shouldn't talk to her without a good reason..."

        hide screen talksprite
        jump show_current_world_location
    else:
        ni "Yes, the mayor did. Andres. He said you might need some help."

    show screen talksprite("kara talk")

    kara "Help? No, no, I don't need help."

    kara "Just sunlight. A little more sunlight. Yes, that's it... That's all I need..."

    "She looks down at the candle in her hands, rubbing her thumb against its side."

    show screen talksprite("kara neutral")

    ni "What's that candle?"

    show screen talksprite("kara shock")

    kara "This candle?"

    kara "..."

    show screen talksprite("kara talk")

    kara "It's all I have left. It's everything."

    kara "I... I've been keeping it alive for so long. You don't understand... You don't know how much I've sacrificed."

    kara "Thrown away... I don't even know how much I've thrown away..."

    show screen talksprite("kara neutral")

    ni "What happens if it burns out?"

    show screen talksprite("kara shock")

    kara "Don't say that!"

    "She pulls the candle into her chest."

    show screen talksprite("kara talk")

    kara "It won't burn out. Not if I have enough sunlight. I just need another bottle. Just one more."

    kara "I've tried everything. I've sold everything. I've given up on everything. I can't give this up, too."

    show screen talksprite("kara neutral")

    ni "Kara, you've been doing this for a long time, haven't you?"

    "She doesn't answer. Her eyes are fixed on whatever is left of the fading flame."

    ni "Kara? The mayor is worried about you."

    show screen talksprite("kara talk")

    kara "I thought if I kept it safe, if I kept it burning, eventually it wouldn't hurt anymore."

    kara "But it still hurts. It still hurts so much."

    show screen talksprite("kara shock")

    kara "But I don't remember why? Why does it hurt?"

    "Her voice begins to shake."

    show screen talksprite("kara neutral")

    ni "Kara, how can I-"

    "She cuts me off."

    show screen talksprite("kara shock")

    kara "Nothing! Nothing, just... just give me some sunlight. Please."

    kara "I just can't... I can't let it go out."

    "She reaches toward me with one trembling hand, never letting go of the candle."

    kara "Please, just a little. I know it'll work this time. I know it."

    menu:

        "Give Kara some sunlight.":

            show screen talksprite("kara shock")

            "I take out a bottle of sunlight and hold it out to her."

            kara "Oh... Oh, thank you."

            "She snatches it from my hands and pours its contents over the candle."

            show screen talksprite("kara talk")

            kara "There. There we go. See? It's getting brighter."

            "The flame grows, illuminating the room in a harsh, blinding light."

            kara "Just a little more. I can keep it. I can keep it forever."

            "She reaches for another empty bottle, desperately searching for something that isn't there."

            kara "No... no, no, no. It's not enough."

            show screen talksprite("kara shock")

            kara "I need more! I NEED MORE!"

            "The candle erupts in a brilliant flash of light."

            "For a moment, I can see every crack in the walls, every bottle scattered across the floor, every little detail of the room."

            "Then everything disappears into white."

            hide screen talksprite
            with fade

            "When the light finally fades, Kara is gone."

            show screen end_screen()

            ## IF IT’S POSSIBLE TO MAKE HER SPRITE DISAPPEAR I THINK THAT COULD BE A COOL ENDING OTHERWISE MAKE THE END STATE HERE!

        "Refuse to give her sunlight.":

            show screen talksprite("kara neutral")

            ni "Kara, I can't give you any more. You have to let it go."

            show screen talksprite("kara shock")

            kara "No..."

            "She curls up around the candle, shielding its dying flame with both hands."

            kara "No, you don't understand. I can't. I can't let it go."

            ni "It's hurting you. Look at what you've done to yourself."

            show screen talksprite("kara talk")

            kara "I don't care!"

            kara "I don't care about any of that! I just want to keep it. I just want it to stay."

            "The candle flickers weakly between her hands."

            kara "Please... please don't leave me with nothing."

            "I take a step toward her, but she recoils."

            show screen talksprite("kara shock")

            kara "GET AWAY!"

            "The little flame sputters and goes out."

            "Kara stares at the wick. For a moment, she doesn't move."

            kara "No..."

            "She slowly opens her hands. The candle has melted into a small, dark lump of wax."

            "There is nothing left to save."

    "The room falls silent."

    "I look around at the empty bottles and the dust-covered furniture."

    "Whatever Kara was trying to preserve, she had given everything to keep it alive."

    ni "Kara..."

    "She no longer wishes to speak to me. But at the very least, I seem to have saved her life."

    $ candleOut = True

    hide screen talksprite
    with fade

    show screen end_screen()

    jump show_current_world_location






# DEBUG TEST
# label test_volya:
#     hide screen world
#     hide screen shop
#     scene black

#     show screen talksprite("volya neutral")
#     with dissolve

#     pause 3

#     show screen talksprite("volya talk")
#     with dissolve

#     pause 3

#     return

# label wharf_to_landsend:

#     scene landsend
#     with fade

#     "The gravel crunches under my feet as I head back to the village proper."

#     jump landsend

# label wharf_to_mainst:

#     scene mainst
#     with Fade

#     "I leave the boats behind and approach the houses of the residental area."

#     jump mainst





#label test_label:
#    "HI"
#    "THIS IS A TEST LABEL"
#    menu test_menu:
#        "oh okay":
#            "YAY"
#        "what i hate you":
#            "oh :("
#    "END"
#    hide screen say
#    window hide
#    jump start