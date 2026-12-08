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


define ni = Character('Niamh', color="#000000")

define col = Character('The Collector', color="#000000")

define scav = Character('The Scavenger', color="#000000")

define fish = Character('The Fisherman', color="#000000")

# The game starts here.

label start:
    # show screen expression "world" pass(player.currLocation)

    show "coast"
    with fade

    ni "Huh...?"

    ni "Ugh... my head."

    # Screen Fade
    show images background "coast"
    with fade


    $ renpy.pause(100000000, hard=True)


label test_label:
    "HI"
    "THIS IS A TEST LABEL"
    menu test_menu:
        "oh okay":
            "YAY"
        "what i hate you":
            "oh :("
    "END"
    hide screen say
    window hide
    jump start