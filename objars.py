class Club:
    def __init__(self, name):
        self.name = name
        self.players = []

    def __len__(self):
         return len(self.players)

    def __getitem__(self,i):
        return  self.players[i]
    def __repr__(self):
         return f"culub {self.name}: with {len(self.players)} palyers"
    def __printer__(self):
        return self.players
         



some_club=Club ("Arsenal")
some_club.players.append("Rolf")
some_club.players.append("Bob")
some_club.players.append("Anne")

print(some_club[1])
print(len(some_club))
print((some_club))
print(some_club.__printer__())