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
        
    class door(world_content):
        def __init__(self, image, nextLocation):
            self.image = image
            self.nextLocation = nextLocation

        def on_interact(self):
            renpy.show_screen(self.nextLocation)
    
    class interactable(world_content):
        def __init__(self, image, label):
            self.image = image
            self.label = label

        def on_interact(self):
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
            return self.memories.contains(item)
        
        def modify_sunlight(self, amount):
            self.sunlight += amount
    
    class item_data:
        def __init__(self, name, image, decription):
            self.name = name
            self.image = image
            self.description = description
    
    def do_nothing():
        pass

    config.keymap['player_menu'] = 'K_i'

    testWorld = world_data("test world", "bg.png")
    testObject = interactable("test/%s.png", "test_label")
    testWorld.add_content(testObject)
    player = player_data(testWorld)
    currMenuScreen = "memories"

transform large_size: 
    zoom 1.15 #adjust as required

transform half_size:
    zoom 0.5

#Game Characters
define ni = Character('Niamh', color="#000000")

define col = Character('The Collector', color="#000000")

define scav = Character('The Scavenger', color="#000000")

define fish = Character('The Fisherman', color="#000000")

# The game starts here.

label start:
    #show screen expression "world" pass(player.currLocation)

    $ opening = True

    scene bg coast at large_size
    with fade

    ni "Huh...?"

    ni "Ugh... my head."

    # Screen Fade
    scene bg coast at large_size
    with fade

    ni "These... memories."

    "My head is pounding. I can't think straight. My vision fades in and out."

    "These memories. Are they mine? Why do I have... so many?"

    ni "I need... to get rid of them..."

    "There's someone... someone who takes memories. What was her name?"

    ni "The Collector..."

    "I need to find her."

    # player can now intereact with background images
    jump coast_opening

label coast_opening:
    hide screen say
    window hide

    # possible interactions go here, but have limited dialogue

    # show screen expression "world" pass(player.currLocation)
    # $ renpy.pause(100000000, hard=True)

    # after interacting with town

    jump mainst_opening

label mainst_opening:
    scene bg mainst
    with fade

    scene bg landsend
    with fade

    ni "Augh... where's the emporium?"

    jump emporium_opening

label emporium_opening:
    scene bg emporium
    with fade

    ni "Collector..."

    show collector
    with fade

    col "Well, what an unexpected face. I never thought I'd see you back in Pescasola."

    col "When did you get back?"

    ni "I.. don't know."

    scene bg emporium
    show collector
    with fade

    ni "Augh!"

    col "You do have a lot of memories in that head of yours. I'd recommend getting rid of few."

    show collector_with_hand

    col "And I'd be happy to take them off your hands."

    # selling to Collector Interaction Goes Here

    # end of selling to collector

    show collector

    col "Well. It was a pleasure doing business with you."

    col "Return if you wish to relieve yourself of any more memories."

    jump emporium_to_landsend

label emporium:

    "The Collector sits silently at her desk."

    menu:
        "Talk to Collector":
            jump collector_sell
        "Leave":
            jump emporium_to_landsend

label collector_sell:
    show collector
    with fade

    col "Leave the girl we don't need her"

    hide collector

    jump emporium

label emporium_to_landsend:
    scene bg landsend
    with fade
    
    if opening == True:
        
        "I exit the emporium onto the main street. Land's End, I think it's called. My head feels a touch lighter."

        $ opening = False

    else:

        "I exit the emporium to Land's End. Where to now?"

    jump landsend

label landsend:

    #This is where the player can interact with the main street

    #For now this is a menu
    menu:
        "Go to the Emporium":
            jump landsend_to_emporium
        "Go to the Camp":
            jump landsend_to_camp
        "Go to the Creek":
            jump landsend_to_wharf
        "Go to the Main Street":
            jump landsend_to_mainst
        "Enter the Town Hall":
            jump landsend_to_townhall

label landsend_to_emporium:
    scene bg emporium
    with fade

    "I enter the emporium from the street. The smell of burning wax immediately assults my noise."

    jump emporium

label landsend_to_camp:
    scene bg camp
    with fade

    "I walk along the gravel path into a desolate refuge camp."
    
    jump camp

label landsend_to_wharf:
    scene bg wharf
    with fade

    "I walk down the gravel path and across the bridge to the wharf."

    jump wharf

label landsend_to_mainst:
    scene bg mainst
    with fade

    "I cross the bridge to the residential section of town."
    
    jump mainst

label landsend_to_townhall:
    scene bg townhall
    with fade

    "I push open the doors to the town hall."

label camp:

    #camp interactions
    menu:
        "Talk to Scavenger":
            jump scavenger_convo
        "Go to Land's End":
            jump camp_to_landsend

label scavenger_convo:
    show bjorn at half_size
    with fade

    "There's an older man lurking around the building.
    He's got a sharp smile and attentive eyes, the second I make eye contact he immediately makes his way over to me."

    scav "Why hello there, little miss. I have an absolutely amazing deal for you."

    ni "Not interested."

    hide bjorn
    with fade

    jump camp 

label camp_to_landsend:
    scene bg landsend
    with fade

    "I leave the refuge camp behind."

    jump landsend

label mainst:
    "fucking main street babey"

    menu:
        "Go to Land's End":
            jump mainst_to_landsend
        "Go to Coast":
            jump mainst_to_coast
        "Go to Wharf":
            jump mainst_to_wharf
        "Enter House":
            "it's locked bastard"

label mainst_to_landsend:
    scene bg landsend
    with fade

    "I walk across the bridge toward the rest of town."

    jump landsend

label mainst_to_coast:
    scene bg coast at large_size
    with fade

    "I climb down the rockface to the coast."

    jump coast

label mainst_to_wharf:
    scene bg wharf
    with fade
    
    "I walk down the gravel path and across the bridge to the wharf."

    jump wharf

label coast:

    # coast interactions go here
    # for now it is a menu

    menu:
        "Mushrooms":
            "testing"
        "Go to Main Street":
            jump coast_to_mainst

label coast_to_mainst:
    scene bg mainst
    with fade

    "I climb up the rock face to the main street."

    jump mainst

label wharf:

    "Boats sit on scaffolding, ready to be lowered into the water. The smell of salt and seafood pervades through the air."

    menu:
        "Talk to Fisherman":
            jump fisherman_convo
        "Go to Land's End":
            jump wharf_to_landsend
        "Go to Main Street":
            jump wharf_to_landsend

# fisherman_convo variables


label fisherman_convo:

    "An older man sits on the edge of the boardwalk. 
    He grips a fishing pole in his hands, although how he is able to catch anything from this high up eludes me."

    show volya neutral
    with fade

    "He looks tired, but in a content way. Like the lulling push and pull of the waves."

    jump wharf

label wharf_to_landsend:

    scene bg landsend
    with fade

    "The gravel crunches under my feet as I head back to the village proper."

    jump landsend

label wharf_to_mainst:

    scene bg mainst
    with Fade

    "I leave the boats behind and approach the houses of the residental area."

    jump mainst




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