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
            player.move_to(self.nextLocation)
    
    class interactable(world_content):
        def __init__(self, image, label, disableSelf):
            self.image = image
            self.label = label
            self.active = True
            self.disableSelf = disableSelf

        def on_interact(self):
            renpy.call(self.label)
            if disableSelf:
                set_active(False)
    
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
            return self.memories.contains(item)
        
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

    config.keymap['player_menu'] = 'K_i'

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
    landsEndMainst = door("sprites/bgsprites/landsend/landsend mainst %s.png", mainstWorld)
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
    mainstSign = interactable("sprites/bgsprites/mainst/mainst emptyhouse %s.png", "mainst_emptyhouse_text", False)
    mainstKaraHouse = door("sprites/bgsprites/mainst/mainst karahouse %s.png", houseWorld)
    mainstWharf = door("sprites/bgsprites/mainst/mainst wharf %s.png", wharfWorld)
    mainstWorld.add_content(mainstEmptyHouse)
    mainstWorld.add_content(mainstSign)
    mainstWorld.add_content(mainstKaraHouse)
    mainstWorld.add_content(mainstWharf)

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
    townhallMainst = door("sprites/bgsprites/townhall/townhall mainst %s.png", mainstWorld)
    townhallLibrary = door("sprites/bgsprites/townhall/townhall library %s.png", libraryWorld)
    townhallWorld.add_content(townhallCorkboard)
    townhallWorld.add_content(townhallAndres)
    townhallWorld.add_content(townhallMainst)
    townhallWorld.add_content(townhallLibrary)

    ##### LIBRARY #####
    libraryBookshelf = interactable("sprites/bgsprites/library/library bookshelf %s.png", "library_bookshelf_text", False)
    libraryWindow = interactable("sprites/bgsprites/library/library window %s.png", "library_window_text", False)
    libraryRaina = interactable("sprites/bgsprites/library/raina %s.png", "raina_convo", True)
    libraryTownhall = door("sprites/bgsprites/library/libraryTownhall %s.png", townhallWorld)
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

    ##### TESTING #####
    testMemory1 = memory_data("test memory 1", "i remember... something", 20)
    testMemory2 = memory_data("test memory 2", "i forgor D:", 0)
    testMemory3 = memory_data("test memory 3", "mmmm tasty tasty memories", 100)
    player.add_memory(testMemory1)
    player.add_memory(testMemory2)
    player.add_memory(testMemory3)

    currMenuScreen = "memories"
    selectedItem: item_data = None
    selectedMemory: memory_data = None
    didBuyItem = False
    collector_stock = []
    collector_stock.append(testMemory3)
    currShopScreen: memory_data = "buy"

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

define col = Character('The Collector', color="#000000")

define scav = Character('The Scavenger', color="#000000")

define fish = Character('The Fisherman', color="#000000")

# The game starts here.

label start:
    # variables---------------------
    $ opening = True
    $ shopIntro = True

    # fisherman_convo variables
    $ volyaTalked = False
    $ threwMemory = False

    show screen menu_button
    #jump show_current_world_location
    #show screen expression "world" pass(player.currLocation)

    scene coast at large_size
    with fade

    ni "Huh...?"

    ni "Ugh... my head."

    # Screen Fade
    scene coast at large_size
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
    window hide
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
    if shopIntro:
        col "I thought you were in the business of selling your memories, not buying more..."
        col "Surely even in your pitiful state you can understand the difference between buying and selling, right?"
    else:
        col "Come now, you've not lost so many of your marbles you forget how money works, Niamh."
        col "Come back when you actually have sunlight to spend."
    jump show_current_world_location

label collector_last_memory_label:
    if shopIntro:
        col "I know you're overwhelmed, but I think you'd rather keep a few memories of your own."
        col "It won't do to have you stumbling around town an amnesiac, yes?"
    else:
        col "Please don't sell me your last memory, Niamh. It may not look it, but I have principles, you know."
        col "If you're really that desperate to do that to yourself, I certainly won't be helping you."
    jump show_current_world_location

label collector_default_exit:
    $ shopIntro = False;
    if opening:
        show collector neutral at move_col
        if didBuyItem:
            col "Feeling better? Not that I don't appreciate the business, but I certainly hope it will be under better circumstances going forward."
            col "Don't do something so rash as overdosing on sunlight again, yes?"
            $ opening = False
        else:
            col "I'm not sure you want to be wandering town in your condition... You may want to sell me at least one of your memories, that'll help take the load off."
            show screen expression "shop" pass(collector_stock, "collector_default_exit")
            jump show_current_world_location
    elif didBuyItem:
        col "A pleasure doing business with you. Please do come again."
    else:
        col "Return anytime if you do wish to make an exchange."
    jump show_current_world_location

# label emporium:

#     # "The Collector sits silently at her desk."
#     jump show_current_world_location


# label emporium_to_landsend:
#     scene landsend
#     with fade
    
#     if opening == True:
        
#         "I exit the emporium onto the main street. Land's End, I think it's called. My head feels a touch lighter."

#         $ opening = False

#     else:

#         "I exit the emporium to Land's End. Where to now?"

#     jump landsend


# label landsend:
#     jump show_current_world_location
   

# label camp:
#     jump show_current_world_location

label scavenger_convo:

    "There's an older man lurking around the building.
    He's got a sharp smile and attentive eyes, the second I make eye contact he immediately makes his way over to me."

    show bjorn talk at move_scav
    with fade

    scav "Why hello there, little miss. I have an absolutely amazing deal for you."

    ni "Not interested."

    hide bjorn talk
    with fade

    jump show_current_world_location 

label camp_canopy_text:
    "Canopy Text"
    jump show_current_world_location

label camp_firepit_text:
    "Firepit text"
    jump show_current_world_location

label camp_water_text:
    "Water Text"
    jump show_current_world_location

# label mainst:
#     "fucking main street babey"

#     menu:
#         "Go to Land's End":
#             jump mainst_to_landsend
#         "Go to Coast":
#             jump mainst_to_coast
#         "Go to Wharf":
#             jump mainst_to_wharf
#         "Enter House":
#             "it's locked bastard"

# label mainst_to_landsend:
#     scene landsend
#     with fade

#     "I walk across the bridge toward the rest of town."

#     jump landsend

# label mainst_to_coast:
#     scene coast at large_size
#     with fade

#     "I climb down the rockface to the coast."

#     jump coast

# label mainst_to_wharf:
#     scene wharf
#     with fade
    
#     "I walk down the gravel path and across the bridge to the wharf."

#     jump wharf


# label coast:

#     # coast interactions go here
#     # for now it is a menu

#     menu:
#         "Mushrooms":
#             "testing"
#         "Go to Main Street":
#             jump coast_to_mainst

# label coast_to_mainst:
#     scene mainst
#     with fade

#     "I climb up the rock face to the main street."

#     jump mainst


# label wharf:
#     jump show_current_world_location


label wharf_barrel_text:
    "Barrels"

    jump show_current_world_location

label wharf_shack_text:
    "Shack"

    jump show_current_world_location

label fisherman_convo_1:

    "An older man sits on the edge of the boardwalk. 
    He grips a fishing pole in his hands, although how he is able to catch anything from this high up eludes me."

    show volya neutral
    with fade

    "He looks tired, but in a content way. Like the lulling push and pull of the waves."

    show volya talk eyes left

    fish "You just gonna stand and stare, or are you gonna say hello?"

    show volya neutral

    "I jump slightly at the sudden voice. I don't know how long I was standing there."

    ni "Apologies. Do you know me? I'm Niamh. I'm from this village, I think."

    "He chuckles. His face is steady as stone, it's hard for me to tell what he's thinking."

    show volya talk eyes closed

    fish "Nope. Don't remember much of anything these days."

    show volya neutral

    menu:
        "Do you remember the mayor?":
            ni "Do you remember the mayor?"

            show volya talk

            fish "Didn't know we had one."

            show volya neutral

            ni "Did you sell the memory?"

            show volya talk

            fish "Can't sell what you never had."
        
            show volya neutral

        "What are you fishing for?":
            ni "What are you fishing for?"

            show volya talk eyes left

            fish "Why don't you grab a rod and find out?"

            show volya neutral

            ni "No, no thank you."

            show volya talk

            fish "Your loss."

            show volya talk eyes closed

            fish "Not really fishing for anything in particular. Just enjoying the ocean breeze."

            show volya neutral

            ni "Do you do this often?"

            show volya talk

            fish "I can't recall."
        
            show volya neutral

        "Are you running low on sunlight?":
            show volya neutral
        
    ni "Are you running low on sunlight?"

    show volya talk

    fish "Aren't we all these days?"

    show volya neutral

    menu:
        "Offer to share your sunlight.":
            jump fisherman_convo_2
        "Do not.":
            jump fisherman_convo_2

label fisherman_convo_2:

    show volya talk

    fish "I see that look, don't bother. I have no need for sunlight, 'cept for buying more bait."

    show volya neutral

    ni "Don't you have any memories you want to keep?"

    show volya talk

    fish "Nope."

    show volya talk eyes left

    fish "Do you?"

    show volya neutral

    "I open my mouth to speak, but hesitate. I'm not really sure of my response. Do I even have any memories I want to keep?"

    menu:
        "Of course.":
            ni "Of course."

            show volya talk eyes closed

            fish "If you say so. I don't know you nor your memories, maybe you got something real special in there."
        "No... maybe, I don't know.":
            ni "No... maybe, I don't know."
            
            show volya talk eyes closed

            "He chuckles. I'm caught off guard and I'm sure the confusion shows on my face."

            show volya talk

            fish "That sounds about right."

    show volya talk eyes left

    fish "If we were meant to hold onto our memories, they wouldn't fade so quick, would they?"

    show volya talk eyes closed

    fish "You can't get caught up in the past, you'll miss the whole present."

    show volya neutral

    ni "I suppose. But… what if I were to forget something I'd miss."

    show volya talk

    fish "Sit down with me."

    show volya neutral

    "I do. I swing my legs over the edge. 
    The boardwalk is damp, but looking out over the expansive ocean, I barely notice it."

    show volya talk

    fish "It's almost sunrise, you can see the light peaking over the water."

    # CG Goes here if we have one

    fish "Most of the folks 'round here see that shining light as a resource. Something to harvest, to hoard."

    show volya talk eyes closed

    fish "But it ain't none of that. It's warm and natural and a blessing upon this cold world."
    
    fish "And when you don't remember, every time you see it is like the first. 
    There's no need to hoard the past, when there's so much beauty in every present moment."

    show volya neutral

    "He turns to look at me. 
    His expression is the same flat stone, but his eyes shine with tears and kindness. It pushes me to talk."

    ni "I have too many memories. They make it hard to focus."

    ni "I can't even tell which ones are worth keeping, which ones are real."

    show volya talk eyes left

    fish "Well, I can't say I know what that's like. But what I do with any memory that sticks around..."

    show volya talk

    fish "I let the ocean take it."

    fish "You could do the same."

    show volya neutral

    menu:
        "Toss a memory into the water.":
            jump throw_memory
        "Do not.":
            "I stand abruptly."

            "This isn't helping me."

            show volya talk eyes left

            fish "That's fine too."

            show volya neutral

            "I turn to go. I don't have the luxury of throwing away memories for nothing. 
            Any one of them might have the answers I'm looking for."

            show volya talk eyes closed

            fish "I hope you find your peace, even if it's in the past."

            show volya neutral

            hide volya neutral

            $ volyaTalked = True

            jump show_current_world_location

label throw_memory:

    # choice in which memory to throw goes here

    # if this is the last memory, jump to different scene

    if threwMemory == False:
        show volya talk

        fish "Don't you feel lighter now?"

        show volya neutral

        menu:
            "Yes, I think I do.":
                "I don't say anything."
            "I feel sick.":
                "I don't say anything."

        "The memory of my past is gone and soon the memory of this entire conversation will fade."

        "I stand. It's time to go."

        show volya talk

        fish "Good luck, Niamh. I hope you find your peace."

        show volya neutral
    else:
        "I sit down on the pier again. He hands me another candle to light. 
        I repeat the same ritual as before and watch as the memory falls into the uncaring ocean."

        "I don't know if that helped."

        "I get up to leave."

        show volya talk

        fish "Take care, Niamh. I'll be here if you ever want to let another one go."

        show volya neutral

    $ threwMemory = True
    $ volyaTalked = True
    hide volya neutral
    jump show_current_world_location

label fisherman_convo_repeat:

    show volya neutral
    with fade

    show volya talk

    fish "Welcome back."

    if(threwMemory == False):
        fish "You change your mind?"
    else:
        fish "You here to let another piece of the past float away?"

    show volya neutral

    menu:
        "Nod.":
            jump throw_memory
        "Walk away.":
            if (threwMemory == False):
                ni "No. No I didn't."
            else:
                ni "No. No I'm not."
            
            show volya talk

            fish "Well, I'll be here if you change your mind."
    
    jump show_current_world_location

label fisherman_last_memory:

    "This is my last memory."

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