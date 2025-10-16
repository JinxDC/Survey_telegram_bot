import re


# %save Roblox - R0BUX0V3RL04D 1000 робуксов
#
# %save The Sims - MOTHERLODE 50 000 симолеонов
#
# %save Fallout - tgm включить режим Бога


PATTERN = r"%save ((\w+\s*)+) - ((\w+\s*)+)"
PATTERNN = r"\+\d\(\d{3}\)-\d{3}-\d{2}"
message1 = "%save Roblox - R0BUX0V3RL04D 1000 робуксов"
message2 = "%save The Sims - MOTHERLODE 50 000 симолеонов"
message3 = "%save Fallout/ tgm включить режим Бога"
message4 = "+1(234)-567-89"

match1 = re.match(PATTERN, message1)
match2 = re.match(PATTERN, message2)
match3 = re.match(PATTERN, message3)
match4 = re.match(PATTERNN, message4)

print(match4.groups())