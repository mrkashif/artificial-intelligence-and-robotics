household = "Hussain"
kanal = 8
hours_per_kanal = 168 / 46
is_long_turn = kanal * hours_per_kanal > 12
print(type(household), type(kanal))
print(type(hours_per_kanal), type(is_long_turn))
print(round(hours_per_kanal, 3), is_long_turn)
