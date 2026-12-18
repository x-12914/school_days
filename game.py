from room import Room
from command_parser import Parser
from item import Item
from npc import npc

"""
 *  This class is the main class of the "World of Zuul" application. 
 *  "World of Zuul" is a very simple, text based adventure game.  Users 
 *  can walk around some scenery. That's all. It should really be extended 
 *  to make it more interesting!
 * 
 *  To play this game, create an instance of this class and call the "play"
 *  method.
 * 
 *  This main class creates and initialises all the others: it creates all
 *  rooms, creates the parser and starts the game.  It also evaluates and
 *  executes the commands that the parser returns.
"""

class Game():
    """ To play this game, create an instance of this class and call the "play"  method.
    This main class creates and initialises all the others: it creates all
    rooms, creates the parser and starts the game.  It also evaluates and
    executes the commands that the parser returns.
    """
    def __init__(self):
        """ Create the game and initialise its internal map. """
        self.create_rooms()
        self.__parser = Parser()
        self.__previous_room = None
        self.__inventory = []
        self.__max_weight = 15
        self.__current_weight = 0
        self.__current_time = 540
        self.__closing_time = 1080
        self.__books_returned = 0
        self.__attendance = 0
        self.__interactable = True
        self.__game_won = False

    def create_rooms(self):
        """ Create all the rooms and link their exits together. """
        Bedroom = Room("Your bedroom")
        corridor = Room("Main corridor")
        library = Room("in the Library")
        science_lab = Room("in the Science Lab")
        cafeteria = Room("in the Cafeteria")
        classroom_b = Room("in Classroom B")
        stairs = Room("at the Stairwell")
        hall = Room("in the Second Floor Hall")
        classroom_a = Room("in Classroom A")
        classroom_c = Room("in Classroom C")
        self.__bedroom = Bedroom
        self.__stairs = stairs
        self.__library = library
        
        # initialise room exits
        Bedroom.set_exit("north", corridor)

        corridor.set_exit("south", Bedroom)
        corridor.set_exit("west", library)
        corridor.set_exit("east", science_lab)
        corridor.set_exit("north", cafeteria)

        cafeteria.set_exit("south",corridor)
        cafeteria.set_exit("north",classroom_b)

        library.set_exit("east", corridor)
        library.set_exit("north", stairs)

        science_lab.set_exit("west", corridor)

        stairs.set_exit("south", library)
        stairs.set_exit("north", hall)

        hall.set_exit("south", stairs)
        hall.set_exit("east", classroom_a)
        hall.set_exit("west", classroom_c)

        classroom_a.set_exit("west", hall)

        classroom_b.set_exit("south", cafeteria)

        classroom_c.set_exit("east", hall)

        book1 = Item(
            "book1",
            "an overdue novel",
            2
        )
        science_lab.add_item(book1)

        book2 = Item(
            "book2",
            "An overdue manga",
            2
        )
        classroom_c.add_item(book2)

        book3 = Item(
            "book3",
            "An overdue magazine",
            3
        )
        hall.add_item(book3)

        Key = Item(
            "key",
            "A key to the Second floor",
            0
        )
        self.__key = Key

        Timetable = Item(
            "Timetable",
            "Maths - classroom B - 9:00-11:00\n"
            "Software Engineering - classroom C - 12:00-14:00\n"
            "Electrical Principles - classroom A - 15:00-17:00",
            2
        )
        library.add_item(Timetable)

        ID =Item(
            "ID",
            "a card to log your attendance",
            0.5
        )
        Bedroom.add_item(ID)

        Tacos =Item(
            "Tacos",
            "its taco tuesday!",
            0.5
        )
        cafeteria.add_item(Tacos)

        Gold =Item(
            "Gold",
            "why do you have this?",
            12)
        Bedroom.add_item(Gold)

        Umbrella =Item(
            "Umbrella",
            "Keeps you dry",
            3)
        Bedroom.add_item(Umbrella)

        Pizza =Item(
            "Pizza",
            "Pepperoni pizza",
            1)
        Bedroom.add_item(Pizza)

        librarian = npc("librarian",["book1","book2","book3"])
        library.add_npc(librarian)

        janitor = npc("janitor",["tacos"])
        science_lab.add_npc(janitor)

        teacher = npc("teacher",["id"])
        self.__teacher = teacher
        classroom_b.add_npc(teacher)
        self.__teacher_room = classroom_b
        self.__classroom_a = classroom_a
        self.__classroom_b = classroom_b
        self.__classroom_c = classroom_c

        self.__current_room = Bedroom;  # start game outside

    def play(self):
        """ Main play routine.  Loops until end of play """
        self.print_welcome()

        # Enter the main command loop.  Here we repeatedly read commands and
        # execute them until the game is over.
                
        finished = False
        while finished == False:
            command = self.__parser.get_command()
            finished = self.process_command(command)
            if not finished:
                finished = self.check_closing_time()
            if not finished:
                if self.check_normal_ending():
                    self.__game_won = True
                    finished = True
        print("Thank you for playing.  Good bye.")

    def print_welcome(self):
        """ Print out the opening message for the player """
        print()
        print("Welcome to the World of Zuul!")
        print("World of Zuul is a new, incredibly boring adventure game.")
        print("Type 'help' if you need help.")
        print()
        self.display_time()
        print(self.__current_room.get_long_description())

    def process_command(self, command):
        """ Given a command, process (that is: execute) the command.

        Parameters
        ----------
        command: Command
            The command to be processed
        
        Returns true If the command ends the game, false otherwise.
        """
        want_to_quit = False

        if command.is_unknown():
            print("I don't know what you mean...")
            return False

        command_word = command.get_command_word()
        if command_word == "help":
            self.print_help()
        elif command_word == "go":
            self.go_room(command)
        elif command_word == "quit":
            want_to_quit = self.quit(command)
        elif command_word == "look":
            self.look()
        elif command_word == "back":
            self.back()
        elif command_word == "inventory":
            self.show_inventory()
        elif command_word == "take":
            self.take(command)
        elif command_word == "drop":
            self.drop(command)
        elif command_word == "give":
            self.give(command)
        elif command_word == "wait":
            self.wait()
        
        return want_to_quit or self.__game_won

    # implementations of user commands:

    def print_help(self):
        """ Print out some help information. """
        print("You are lost. You are alone. You wander")
        print("around at the university.")
        print()
        print("Your command words are:")
        self.__parser.show_commands()

    """
     * Try to in to one direction. If there is an exit, enter the new
     * room, otherwise print an error message.
    """
    def go_room(self, command):
        """ Try to in to one direction. If there is an exit, enter the new
        room, otherwise print an error message.

        Parameters
        ----------
        command: Command
            The command to be processed
        """
        if command.has_second_word() == False:
            # if there is no second word, we don't know where to go...
            print("Go where?")
            return

        direction = command.get_second_word()

        if direction == "secret":
            if self.__current_room != self.__library:
                print("There is no secret passage here.")
                return
            if self.__attendance == 3 and self.__books_returned == 3 and self.__current_time < self.__closing_time:
                print()
                print("A bookshelf slides aside, revealing a hidden passage.")
                print("You step through it")
                print("...")
                print("SECRET ENDING ACHIEVED")
                self.__game_won = True
                return
            print("The bookshelf doesn't move.")
            print("Perhaps you should explore more")
            return

        # Try to leave current room.
        next_room = self.__current_room.get_exit(direction)

        if next_room == None:           # None is a special Python value that says the variable contains nothing
            print("There is no door!")
            return
        elif next_room == self.__stairs:
            if self.__key not in self.__inventory:
                print("The stairwell is locked")
                print("You need a key to head upstairs")
                return
        self.__previous_room = self.__current_room
        self.__current_room = next_room
        print(self.__current_room.get_long_description())
        self.advance_time(5)

    def back(self):
        "Back was entered, so go back to previous room"
        if self.__previous_room == None:
            print("You cannot go back")
            return
        else:
            self.__current_room, self.__previous_room = (self.__previous_room,self.__current_room)
            print(self.__current_room.get_long_description())
            self.advance_time(5)

    def quit(self, command):
        """ "Quit" was entered. Check the rest of the command to see whether we really quit the game.

        Parameters
        ----------
        command: Command
            The command to be processed
        
        Returns true, if this command quits the game, false otherwise.
        """
        if command.has_second_word():
            print("Quit what?")
            return False
        else:
            return True  # signal that we want to quit

    def get_inventory_weight(self):
        #incomplete - Bash
        print(self.__current_weight)

    def show_inventory(self):
        #incomplete - Bash
        if len(self.__inventory) == 0:
            print("Your inventory is empty")
            return
        else:
            print("Inventory")
            for item in self.__inventory:
                print(f"{item.get_name()} -Weight:{item.get_weight()}")
        print(f"Total Weight: {self.__current_weight}/{self.__max_weight}")

    def display_time(self):
        hours = self.__current_time // 60
        minutes = self.__current_time % 60
        print(f"Current Time: {hours:02}:{minutes:02}")

    def advance_time(self, minutes):
        self.__current_time += minutes
        self.update_teacher_location()
        self.display_time()

    def take(self, command):
        if not command.has_second_word():
            print("Take what ?")
            return
        self.advance_time(2)
        item_name =command.get_second_word()
        for item in self.__current_room.get_items():
            if item.get_name().lower() == item_name.lower():
                if self.__current_weight + item.get_weight() > self.__max_weight:
                    print("That item is too heavy")
                    return
                else:
                    self.__inventory.append(item)
                    self.__current_weight += item.get_weight()
                    self.__current_room.remove_item(item)
                    print(f"{item_name} taken")
                    return
        print("That item is unavailable in this room")

    def drop(self, command):
            if self.__current_room != self.__bedroom:
                print("Don't litter, you can only drop items in your bedroom")
                return
            if not command.has_second_word():
                print("Drop what ?")
                return
            self.advance_time(2)
            item_name =command.get_second_word()
            for item in self.__inventory:
                if item.get_name().lower() == item_name.lower():
                    self.__inventory.remove(item)
                    self.__current_weight -= item.get_weight()
                    self.__current_room.add_item(item)
                    print(f"{item_name} dropped")
                    return
            print("That item is not in your inventory")

    def update_teacher_location(self):
        if 540 <= self.__current_time < 660:
            new_room = self.__classroom_b
            self.__interactable = True
        elif 720 <= self.__current_time < 840:
            new_room = self.__classroom_c
            self.__interactable = True
        elif 900 <= self.__current_time < 1020:
            new_room = self.__classroom_a
            self.__interactable = True
        else:
            new_room = None
        if new_room != self.__teacher_room:
            if self.__teacher_room is not None:
                self.__teacher_room.remove_npc(self.__teacher)
            if new_room is not None:
                new_room.add_npc(self.__teacher)
            self.__teacher_room = new_room

    def give(self, command):
        if not command.has_second_word():
            print("Give what?")
            return
        item_name = command.get_second_word()
        for item in self.__inventory:
            if item.get_name().lower() == item_name.lower():
                for npc in self.__current_room.get_npcs():
                    if npc.accepts_item(item):
                        if npc.get_name() == "teacher" and self.__interactable == True:
                            self.__inventory.remove(item)
                            self.__current_weight -= item.get_weight()
                        elif npc.get_name() != "teacher":
                            self.__inventory.remove(item)
                            self.__current_weight -= item.get_weight()
                        print(f"{npc.get_name()} accepted {item.get_name()}.")
                        if npc.get_name() == "janitor":
                            self.__inventory.append(self.__key)
                            print("You have received the key to the stairs")
                            print("Janitor- Yummy Taco")
                        if npc.get_name() == "teacher" and self.__interactable == True:
                            print("Teacher- Your attendance has been recorded")
                            self.__inventory.append(item)
                            self.__current_weight += item.get_weight()
                            self.__attendance +=1
                            if 540 <= self.__current_time < 660:
                                self.__current_time = 660
                                self.__interactable = False
                                self.update_teacher_location()
                            elif 720 <= self.__current_time < 840:
                                self.__current_time = 840
                                self.__interactable = False
                                self.update_teacher_location()
                            elif 900 <= self.__current_time < 1020:
                                self.__current_time = 1020
                                self.__interactable = False
                                self.update_teacher_location()
                        elif npc.get_name() == "teacher" and self.__interactable == False:
                            print("Teacher- You have already gotten your attendance for this class") 
                        if npc.get_name() == "librarian":
                            self.__books_returned += 1
                            if self.__books_returned == 1:
                                print("Librarian-Thank you so much, can you help me get the rest?")
                            elif self.__books_returned == 2:
                                print("Librarian-Wow you found the second one.")
                                print("Librarian- I think there should be one more")
                            elif self.__books_returned ==3:
                                print("Librarian- Well that should be the last, thanks again")
                                #incomplete

                        self.advance_time(1)
                        return
                print("Nobody here wants that item.")
                return
        print("That item is not in your inventory")

    def look(self):
        print(self.__current_room.get_long_description())
        npcs = self.__current_room.get_npcs()
        if len(npcs) > 0:
            print("The npcs in this room are:")
            for npc in npcs:
                print(f"- {npc.get_name()}")
        print()
        items = self.__current_room.get_items()
        if len(items) > 0:
            print("The items in this room are:")
            for item in items:
                print(f"- {item.get_name()}")

    def wait(self):
        print("You wait for 15 minutes.")
        self.advance_time(15)

    def check_closing_time(self):
        if self.__current_time >= self.__closing_time:
            print()
            print("The school has closed")
            print("You ran out of time.")
            return True
        return False

    def check_normal_ending(self):
        if self.__attendance == 3 and self.__current_room == self.__bedroom and self.__current_time < self.__closing_time:
            print()
            print("You return home after a successful school day.")
            print("You attended all three classes!")
            print("NORMAL ENDING ACHIEVED!")
            return True
        return False
