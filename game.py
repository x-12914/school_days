from room import Room
from command_parser import Parser
from item import Item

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

    def create_rooms(self):
        """ Create all the rooms and link their exits together. """
        Reception = Room("University entrance")
        corridor = Room("Main corridor")
        library = Room("in the Library")
        science_lab = Room("in the Science Lab")
        cafeteria = Room("in the Cafeteria")
        classroom_b = Room("in Classroom B")
        stairs = Room("at the Stairwell")
        hall = Room("in the Second Floor Hall")
        classroom_a = Room("in Classroom A")
        classroom_c = Room("in Classroom C")
        
        # initialise room exits
        Reception.set_exit("north", corridor)

        corridor.set_exit("south", Reception)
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

        hall.set_exit("south", library)
        hall.set_exit("east", classroom_a)
        hall.set_exit("west", classroom_c)

        classroom_a.set_exit("west", hall)

        classroom_b.set_exit("south", cafeteria)

        classroom_c.set_exit("east", hall)

        overdue_book = Item(
            "overdue book",
            "an overdue book",
            "2"
        )


        self.__current_room = Reception;  # start game outside

    def play(self):
        """ Main play routine.  Loops until end of play """
        self.print_welcome()

        # Enter the main command loop.  Here we repeatedly read commands and
        # execute them until the game is over.
                
        finished = False
        while finished == False:
            command = self.__parser.get_command()
            finished = self.process_command(command)
        print("Thank you for playing.  Good bye.")

    def print_welcome(self):
        """ Print out the opening message for the player """
        print()
        print("Welcome to the World of Zuul!")
        print("World of Zuul is a new, incredibly boring adventure game.")
        print("Type 'help' if you need help.")
        print()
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
            print(self.__current_room.get_long_description())
        elif command_word == "back":
            self.back()
        
        return want_to_quit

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

        # Try to leave current room.
        next_room = self.__current_room.get_exit(direction)

        if next_room == None:           # None is a special Python value that says the variable contains nothing
            print("There is no door!")
        else:
            self.__previous_room = self.__current_room
            self.__current_room = next_room
            print(self.__current_room.get_long_description())

    def back(self):
        "Back was entered, so go back to previous room"
        if self.__previous_room == None:
            print("You cannot go back")
            return
        else:
            self.__current_room = self.__previous_room
            print(self.__current_room.get_long_description)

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
        print(inventory)

    def display_time(self):
        hours = self.__current_time // 60
        minutes = self.__current_time % 60
        print(f"Current Time: {hours:02}:{minutes:02}")

    def advance_time(self, minutes):
        self.__current_time += minutes
        self.display_time()

    
