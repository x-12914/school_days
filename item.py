class Item:
    def __init__(self, name, description, weight):
        self.__name = name
        self.__description = description
        self.__weight = weight

    def get_name(self):
        return self.__name

    def get_description(self):
        return self.__description

    def get_weight(self):
        return self.__weight