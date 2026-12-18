class npc:
    def __init__(self,name,accepted_item):
        self.__name = name
        self.__accepted_item = accepted_item

    def get_name(self):
        return self.__name

    def accepts_item(self, item):

        return item.get_name().lower() in self.__accepted_item