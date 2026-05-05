# -*- coding: utf-8 -*-
"""
Created on Wed Oct 29 14:23:34 2025

@author: Joshua
"""


import random
import statistics
import math
import tkinter as tk
from PIL import Image, ImageTk, ImageFilter
import urllib
import time
from pathlib import Path
import copy

##Name, Box, Card Types, Cost, Required Materials, Tags

##Tags:
## Buy: can give extra buys
## Defense: prevents attacks in some way
## Plus Action: gives at least +2 actions

Kingdom = [["Artisan", "Base", ["Action"], 6, [], [], "https://wiki.dominionstrategy.com/images/1/1d/Artisan.jpg"],
           ["Bandit", "Base", ["Action", "Attack"], 5, ["Trash"], [], "https://wiki.dominionstrategy.com/images/4/46/Bandit.jpg"],
           ["Bureaucrat", "Base", ["Action", "Attack"], 4, [], [], "https://wiki.dominionstrategy.com/images/4/4d/Bureaucrat.jpg"],
           ["Cellar", "Base", ["Action"], 2, [], [], "https://wiki.dominionstrategy.com/images/1/1c/Cellar.jpg"],
           ["Chapel", "Base", ["Action"], 2, ["Trash"], [], "https://wiki.dominionstrategy.com/images/2/29/Chapel.jpg"],
           ["Council Room", "Base", ["Action"], 5, [], ["Buy"], "https://wiki.dominionstrategy.com/images/e/e0/Council_Room.jpg"],
           ["Festival", "Base", ["Action"], 5, [], ["Buy", "Plus Action"], "https://wiki.dominionstrategy.com/images/e/ec/Festival.jpg"],
           ["Gardens", "Base", ["Victory"], 4, [], [], "https://wiki.dominionstrategy.com/images/8/8c/Gardens.jpg"],
           ["Harbinger", "Base", ["Action"], 3, [], [], "https://wiki.dominionstrategy.com/images/3/32/Harbinger.jpg"],
           ["Laboratory", "Base", ["Action"], 5, [], [], "https://wiki.dominionstrategy.com/images/0/0c/Laboratory.jpg"],
           ["Library", "Base", ["Action"], 5, [], [], "https://wiki.dominionstrategy.com/images/9/98/Library.jpg"],
           ["Market", "Base", ["Action"], 5, [], ["Buy"], "https://wiki.dominionstrategy.com/images/7/7e/Market.jpg"],
           ["Merchant", "Base", ["Action"], 3, [], [], "https://wiki.dominionstrategy.com/images/7/78/Merchant.jpg"],
           ["Militia", "Base", ["Action", "Attack"], 4, [], [], "https://wiki.dominionstrategy.com/images/a/a0/Militia.jpg"],
           ["Mine", "Base", ["Action"], 5, ["Trash"], [], "https://wiki.dominionstrategy.com/images/8/8e/Mine.jpg"],
           ["Moat", "Base", ["Action", "Reaction"], 2, [], ["Defense"], "https://wiki.dominionstrategy.com/images/f/fe/Moat.jpg"],
           ["Moneylender", "Base", ["Action"], 4, ["Trash"], [], "https://wiki.dominionstrategy.com/images/7/70/Moneylender.jpg"],
           ["Poacher", "Base", ["Action"], 4, [], [], "https://wiki.dominionstrategy.com/images/a/a0/Poacher.jpg"],
           ["Remodel", "Base", ["Action"], 4, ["Trash"], [], "https://wiki.dominionstrategy.com/images/2/2e/Remodel.jpg"],
           ["Sentry", "Base", ["Action"], 5, ["Trash"], [], "https://wiki.dominionstrategy.com/images/4/4c/Sentry.jpg"],
           ["Smithy", "Base", ["Action"], 4, [], [], "https://wiki.dominionstrategy.com/images/3/36/Smithy.jpg"],
           ["Throne Room", "Base", ["Action"], 4, [], [], "https://wiki.dominionstrategy.com/images/d/d1/Throne_Room.jpg"],
           ["Vassal", "Base", ["Action"], 3, [], [], "https://wiki.dominionstrategy.com/images/0/0b/Vassal.jpg"],
           ["Village", "Base", ["Action"], 3, [], ["Plus Action"], "https://wiki.dominionstrategy.com/images/5/5a/Village.jpg"],
           ["Witch", "Base", ["Action", "Attack"], 5, ["Curse"], [], "https://wiki.dominionstrategy.com/images/f/f3/Witch.jpg"],
           ["Workshop", "Base", ["Action"], 3, [], [], "https://wiki.dominionstrategy.com/images/5/50/Workshop.jpg"],
           ["Alchemist", "Alchemy", ["Action"], 3.5, ["Potion"], [], "https://wiki.dominionstrategy.com/images/2/22/Alchemist.jpg"],
           ["Apothecary", "Alchemy", ["Action"], 2.5, ["Potion"], [], "https://wiki.dominionstrategy.com/images/6/69/Apothecary.jpg"],
           ["Apprentice", "Alchemy", ["Action"], 5, ["Trash"], [], "https://wiki.dominionstrategy.com/images/2/20/Apprentice.jpg"],
           ["Familiar", "Alchemy", ["Action", "Attack"], 3.5, ["Potion", "Curse"], [], "https://wiki.dominionstrategy.com/images/4/48/Familiar.jpg"],
           ["Golem", "Alchemy", ["Action"], 4.5, ["Potion"], [], "https://wiki.dominionstrategy.com/images/d/dc/Golem.jpg"],
           ["Herbalist", "Alchemy", ["Action"], 2, ["Trash"], ["Buy"], "https://wiki.dominionstrategy.com/images/2/26/Herbalist.jpg"],
           ["Philosphers Stone", "Alchemy", ["Treasure"], 3.5, ["Potion"], [], "https://wiki.dominionstrategy.com/images/3/32/Philosopher%27s_Stone.jpg"],
           ["Possession", "Alchemy", ["Action"], 6.5, ["Potion"], [], "https://wiki.dominionstrategy.com/images/3/3b/Possession.jpg"],
           ["Scrying Pool", "Alchemy", ["Action"], 2.5, ["Potion"], [], "https://wiki.dominionstrategy.com/images/7/79/Scrying_Pool.jpg"],
           ["Transmute", "Alchemy", ["Action"], 0.5, ["Potion", "Trash"], [], "https://wiki.dominionstrategy.com/images/2/22/Transmute.jpg"],
           ["University", "Alchemy", ["Action"], 2.5, ["Potion"], [], "https://wiki.dominionstrategy.com/images/9/9b/University.jpg"],
           ["Vineyard", "Alchemy", ["Victory"], 0.5, ["Potion"], [], "https://wiki.dominionstrategy.com/images/c/c8/Vineyard.jpg"],
           ["Bank", "Prosperity", ["Treasure"], 7, [], [], "https://wiki.dominionstrategy.com/images/f/fd/BankOld2.jpg"],
           ["Bishop", "Prosperity", ["Acton"], 4, ["Victory Token"], [], "https://wiki.dominionstrategy.com/images/b/b5/BishopOld2.jpg"],
           ["City", "Prosperity", ["Action"], 5, [], ["Plus Action"], "https://wiki.dominionstrategy.com/images/1/1e/CityOld2.jpg"],
           ["Contraband", "Prosperity", ["Treasure"], 5, [], ["Buy"], "https://wiki.dominionstrategy.com/images/5/58/Contraband.jpg"],
           ["Counting House", "Prosperity", ["Action"], 5, [], [], "https://wiki.dominionstrategy.com/images/5/5d/Counting_House.jpg"],
           ["Expand", "Prosperity", ["Action"], 7, ["Trash"], [], "https://wiki.dominionstrategy.com/images/2/26/ExpandOld2.jpg"],
           ["Forge", "Prosperity", ["Action"], 7, ["Trash"], [], "https://wiki.dominionstrategy.com/images/2/25/ForgeOld2.jpg"],
           ["Goons", "Prosperity", ["Action", "Attack"], 6, ["Victory Token"], ["Buy"], "https://wiki.dominionstrategy.com/images/e/e2/Goons.jpg"],
           ["Grand Market", "Prosperity", ["Action"], 6, [], ["Buy"], "https://wiki.dominionstrategy.com/images/b/b0/Grand_MarketOld2.jpg"],
           ["Hoard", "Prosperity", ["Treasure"], 6, [], [], "https://wiki.dominionstrategy.com/images/a/a1/HoardOld2.jpg"],
           ["Kings Court", "Prosperity", ["Action"], 7, [], [], "https://wiki.dominionstrategy.com/images/c/c5/King%27s_CourtOld2.jpg"],
           ["Loan", "Prosperity", ["Treasure"], 3, ["Trash"], [], "https://wiki.dominionstrategy.com/images/1/11/Loan.jpg"],
           ["Mint", "Prosperity", ["Action"], 5, ["Trash"], [], "https://wiki.dominionstrategy.com/images/5/56/MintOld2.jpg"],
           ["Monument", "Prosperity", ["Action"], 4, ["Victory Token"], [], "https://wiki.dominionstrategy.com/images/c/c1/MonumentOld2.jpg"],
           ["Mountebank", "Prosperity", ["Action", "Attack"], 5, ["Curse"], [], "https://wiki.dominionstrategy.com/images/8/89/Mountebank.jpg"],
           ["Peddler", "Prosperity", ["Action"], 8, [], [], "https://wiki.dominionstrategy.com/images/4/4a/PeddlerOld2.jpg"],
           ["Quarry", "Prosperity", ["Treasure"], 4, [], [], "https://wiki.dominionstrategy.com/images/7/7d/QuarryOld2.jpg"],
           ["Rabble", "Prosperity", ["Action", "Attack"], 5, [], [], "https://wiki.dominionstrategy.com/images/0/0c/RabbleOld2.jpg"],
           ["Royal Seal", "Prosperity", ["Treasure"], 5, [], [], "https://wiki.dominionstrategy.com/images/d/dd/Royal_Seal.jpg"],
           ["Talisman", "Prosperity", ["Treasure"], 4, [], [], "https://wiki.dominionstrategy.com/images/c/cf/Talisman.jpg"],
           ["Trade Route", "Prosperity", ["Action"], 3, ["Trash", "Coin Token"], [], "https://wiki.dominionstrategy.com/images/a/a7/Trade_Route.jpg"],
           ["Vault", "Prosperity", ["Action"], 5, [], [], "https://wiki.dominionstrategy.com/images/7/7f/VaultOld2.jpg"],
           ["Venture", "Prosperity", ["Treasure"], 5, [], [], "https://wiki.dominionstrategy.com/images/e/ef/Venture.jpg"],
           ["Watchtower", "Prosperity", ["Action", "Reaction"], 3, ["Trash"], ["Defense"], "https://wiki.dominionstrategy.com/images/f/f0/WatchtowerOld2.jpg"],
           ["Workers Village", "Prosperity", ["Action"], 4, [], ["Plus Action", "Buy"], "https://wiki.dominionstrategy.com/images/a/ab/Worker%27s_VillageOld2.jpg"],
           ["Anvil", "Prosperity2", ["Treasure"], 3, [], [], "https://wiki.dominionstrategy.com/images/4/49/Anvil.jpg"],
           ["Charlatan", "Prosperity2", ["Action", "Attack"], 5, ["Curse"], [], "https://wiki.dominionstrategy.com/images/f/f9/Charlatan.jpg"],
           ["Clerk", "Prosperity2", ["Action", "Reaction", "Attack"], 4, [], [], "https://wiki.dominionstrategy.com/images/2/2f/Clerk.jpg"],
           ["Collection", "Prosperity2", ["Treasure"], 5, ["Victory Token"], [], "https://wiki.dominionstrategy.com/images/d/d7/Collection.jpg"],
           ["Crystal Ball", "Prosperity2", ["Treasure"], 5, ["Trash"], [], "https://wiki.dominionstrategy.com/images/5/5d/Crystal_Ball.jpg"],
           ["Investment", "Prosperity2", ["Treasure"], 4, ["Trash", "Victory Token"], [], "https://wiki.dominionstrategy.com/images/a/a4/Investment.jpg"],
           ["Magnate", "Prosperity2", ["Action"], 5, [], [], "https://wiki.dominionstrategy.com/images/7/75/Magnate.jpg"],
           ["Tiara", "Prosperity2", ["Treasure"], 4, [], ["Buy"], "https://wiki.dominionstrategy.com/images/8/88/Tiara.jpg"],
           ["War Chest", "Prosperity2", ["Treasure"], 5, [], [], "https://wiki.dominionstrategy.com/images/4/41/War_Chest.jpg"],
           ["Altar", "Dark Ages", ["Action"], 6, ["Trash"], [], "https://wiki.dominionstrategy.com/images/b/b3/Altar.jpg"],
           ["Armory", "Dark Ages", ["Action"], 4, [], [], "https://wiki.dominionstrategy.com/images/a/a7/Armory.jpg"],
           ["Band of Misfits", "Dark Ages", ["Action", "Command"], 5, [], [], "https://wiki.dominionstrategy.com/images/5/51/Band_of_Misfits.jpg"],
           ["Bandit Camp", "Dark Ages", ["Action"], 5, ["Spoils"], ["Plus Action"], "https://wiki.dominionstrategy.com/images/4/43/Bandit_Camp.jpg"],
           ["Beggar", "Dark Ages", ["Action", "Reaction"], 2, [], ["Defense"], "https://wiki.dominionstrategy.com/images/2/2f/Beggar.jpg"],
           ["Catacombs", "Dark Ages", ["Action"], 5, [], ["Trash"], "https://wiki.dominionstrategy.com/images/c/cd/Catacombs.jpg"],
           ["Count", "Dark Ages", ["Action"], 5, ["Trash"], [], "https://wiki.dominionstrategy.com/images/a/a1/Count.jpg"],
           ["Counterfeit", "Dark Ages", ["Treasure"], 5, ["Trash"], ["Buy"], "https://wiki.dominionstrategy.com/images/2/28/Counterfeit.jpg"],
           ["Cultist", "Dark Ages", ["Action", "Attack", "Looter"], 5, ["Ruins"], ["Trash"], "https://wiki.dominionstrategy.com/images/1/18/Cultist.jpg"],
           ["Death Cart", "Dark Ages", ["Action", "Looter"], 4, ["Ruins"], ["Trash"], "https://wiki.dominionstrategy.com/images/5/50/Death_Cart.jpg"],
           ["Feodum", "Dark Ages", ["Victory"], 4, [], ["Trash"], "https://wiki.dominionstrategy.com/images/1/1f/Feodum.jpg"],
           ["Forager", "Dark Ages", ["Action"], 3, ["Trash"], ["Trash"], "https://wiki.dominionstrategy.com/images/e/e6/Forager.jpg"],
           ["Fortress", "Dark Ages", ["Action"], 4, [], ["Trash", "Plus Action"], "https://wiki.dominionstrategy.com/images/8/8a/Fortress.jpg"],
           ["Graverobber", "Dark Ages", ["Action"], 5, ["Trash"], ["Trash"], "https://wiki.dominionstrategy.com/images/1/13/Graverobber.jpg"],
           ["Hermit", "Dark Ages", ["Action"], 3, ["Trash", "Madman"], [], "https://wiki.dominionstrategy.com/images/8/8e/Hermit.jpg"],
           ["Hunting Grounds", "Dark Ages", ["Action"], 5, [], ["Trash"], "https://wiki.dominionstrategy.com/images/6/6a/Hunting_Grounds.jpg"],
           ["Ironmonger", "Dark Ages", ["Action"], 4, [], [], "https://wiki.dominionstrategy.com/images/9/93/Ironmonger.jpg"],
           ["Junk Dealer", "Dark Ages", ["Action"], 5, ["Trash"], [], "https://wiki.dominionstrategy.com/images/c/c2/Junk_Dealer.jpg"],
           ["Knights", "Dark Ages", ["Action", "Attack", "Knight"], 5, ["Trash"], ["Plus Action", "Buy", "Trash", "Split"], "https://wiki.dominionstrategy.com/images/9/9a/Knights.jpg"],
           ["Marauder", "Dark Ages", ["Action", "Attack", "Looter"], 4, ["Spoils", "Ruins"], [], "https://wiki.dominionstrategy.com/images/5/5e/Marauder.jpg"],
           ["Market Square", "Dark Ages", ["Action", "Reaction"], 3, [], ["Trash"], "https://wiki.dominionstrategy.com/images/f/f1/Market_Square.jpg"],
           ["Mystic", "Dark Ages", ["Action"], 5, [], [], "https://wiki.dominionstrategy.com/images/3/37/Mystic.jpg"],
           ["Pillage", "Dark Ages", ["Action", "Attack"], 5, ["Trash", "Spoils"], [], "https://wiki.dominionstrategy.com/images/7/74/Pillage.jpg"],
           ["Poor House", "Dark Ages", ["Action"], 1, [], [], "https://wiki.dominionstrategy.com/images/d/d6/Poor_House.jpg"],
           ["Procession", "Dark Ages", ["Action"], 4, ["Trash"], [], "https://wiki.dominionstrategy.com/images/7/7a/Procession.jpg"],
           ["Rats", "Dark Ages", ["Action"], 4, ["Trash"], ["Trash"], "https://wiki.dominionstrategy.com/images/7/70/Rats.jpg"],
           ["Rebuild", "Dark Ages", ["Action"], 5, ["Trash"], [], "https://wiki.dominionstrategy.com/images/f/f8/Rebuild.jpg"],
           ["Rogue", "Dark Ages", ["Action", "Attack"], 5, ["Trash"], ["Trash"], "https://wiki.dominionstrategy.com/images/f/f6/Rogue.jpg"],
           ["Sage", "Dark Ages", ["Action"], 3, [], [], "https://wiki.dominionstrategy.com/images/7/70/Sage.jpg"],
           ["Scavenger", "Dark Ages", ["Action"], 4, [], [], "https://wiki.dominionstrategy.com/images/d/d9/Scavenger.jpg"],
           ["Squire", "Dark Ages", ["Action"], 2, [], ["Trash", "Buy"], "https://wiki.dominionstrategy.com/images/7/79/Squire.jpg"],
           ["Storeroom", "Dark Ages", ["Action"], 3, [], ["Buy"], "https://wiki.dominionstrategy.com/images/b/b4/Storeroom.jpg"],
           ["Urchin", "Dark Ages", ["Action", "Attack"], 3, ["Trash", "Mercenary"], [], "https://wiki.dominionstrategy.com/images/7/74/Urchin.jpg"],
           ["Vagrant", "Dark Ages", ["Action"], 2, [], [], "https://wiki.dominionstrategy.com/images/3/3f/Vagrant.jpg"],
           ["Wandering Minstrel", "Dark Ages", ["Action"], 4, [], ["Plus Action"], "https://wiki.dominionstrategy.com/images/f/f9/Wandering_Minstrel.jpg"],
           ["Amulet", "Adventures", ["Action", "Duration"], 3, ["Trash"], [], "https://wiki.dominionstrategy.com/images/5/50/Amulet.jpg"],
           ["Artificer", "Adventures", ["Action"], 5, [], [], "https://wiki.dominionstrategy.com/images/0/01/Artificer.jpg"],
           ["Bridge Troll", "Adventures", ["Action", "Duration", "Attack"], 5, ["Minus Coin Token"], ["Buy"], "https://wiki.dominionstrategy.com/images/7/77/Bridge_Troll.jpg"],
           ["Caravan Guard", "Adventures", ["Action", "Duration", "Reaction"], 3, [], ["Defense"], "https://wiki.dominionstrategy.com/images/f/fa/Caravan_Guard.jpg"],
           ["Coin of the Realm", "Adventures", ["Treasure", "Reserve"], 2, ["Tavern Mat"], ["Plus Action"], "https://wiki.dominionstrategy.com/images/7/76/Coin_of_the_Realm.jpg"],
           ["Distant Lands", "Adventures", ["Action", "Reserve", "Victory"], 5, ["Tavern Mat"], [], "https://wiki.dominionstrategy.com/images/3/3e/Distant_Lands.jpg"],
           ["Dungeon", "Adventures", ["Action", "Duration"], 3, [], [], "https://wiki.dominionstrategy.com/images/1/1e/Dungeon.jpg"],
           ["Duplicate", "Adventures", ["Action", "Reserve"], 4, ["Tavern Mat"], [], "https://wiki.dominionstrategy.com/images/5/59/Duplicate.jpg"],
           ["Gear", "Adventures", ["Action", "Duration"], 3, [], [], "https://wiki.dominionstrategy.com/images/e/ec/Gear.jpg"],
           ["Giant", "Adventures", ["Action", "Attack"], 5, ["Journey Token", "Trash", "Curse"], [], "https://wiki.dominionstrategy.com/images/4/4c/Giant.jpg"],
           ["Guide", "Adventures", ["Action", "Reserve"], 3, ["Tavern Mat"], [], "https://wiki.dominionstrategy.com/images/e/e1/Guide.jpg"],
           ["Haunted Woods", "Adventures", ["Action", "Duration", "Attack"], 5, [], [], "https://wiki.dominionstrategy.com/images/5/54/Haunted_Woods.jpg"],
           ["Hireling", "Adventures", ["Action", "Duration"], 6, [], [], "https://wiki.dominionstrategy.com/images/9/91/Hireling.jpg"],
           ["Lost City", "Adventures", ["Action"], 5, [], ["Plus Action"], "https://wiki.dominionstrategy.com/images/9/9a/Lost_City.jpg"],
           ["Magpie", "Adventures", ["Action"], 4, [], [], "https://wiki.dominionstrategy.com/images/1/10/Magpie.jpg"],
           ["Messenger", "Adventures", ["Action"], 4, [], ["Buy"], "https://wiki.dominionstrategy.com/images/3/3c/Messenger.jpg"],
           ["Miser", "Adventures", ["Action"], 4, ["Tavern Mat"], [], "https://wiki.dominionstrategy.com/images/f/f6/Miser.jpg"],
           ["Page", "Adventures", ["Action", "Traveller"], 2, [], [], "https://wiki.dominionstrategy.com/images/6/60/Page.jpg"],
           ["Peasant", "Adventures", ["Action", "Traveller"], 2, ["Plus Card Token", "Plus Action Token", "Plus Buy Token", "Plus Coin Token", "Tavern Mat"], [], "https://wiki.dominionstrategy.com/images/7/70/Peasant.jpg"],
           ["Port", "Adventures", ["Action"], 4, [], ["Plus Action"], "https://wiki.dominionstrategy.com/images/d/d0/Port.jpg"],
           ["Ranger", "Adventures", ["Action"], 4, ["Journey Token"], ["Buy"], "https://wiki.dominionstrategy.com/images/3/37/Ranger.jpg"],
           ["Ratcatcher", "Adventures", ["Action", "Reserve"], 2, ["Tavern Mat", "Trash"], [], "https://wiki.dominionstrategy.com/images/1/1d/Ratcatcher.jpg"],
           ["Raze", "Adventures", ["Action"], 2, ["Trash"], [], "https://wiki.dominionstrategy.com/images/d/d3/Raze.jpg"],
           ["Relic", "Adventures", ["Treasure", "Attack"], 5, ["Minus Card Token"], [], "https://wiki.dominionstrategy.com/images/d/d3/Relic.jpg"],
           ["Royal Carriage", "Adventures", ["Action", "Reserve"], 5, ["Tavern Mat"], [], "https://wiki.dominionstrategy.com/images/c/cf/Royal_Carriage.jpg"],
           ["Storyteller", "Adventures", ["Action"], 5, [], [], "https://wiki.dominionstrategy.com/images/6/6a/Storyteller.jpg"],
           ["Swamp Hag", "Adventures", ["Action", "Duration", "Attack"], 5, ["Curse"], [], "https://wiki.dominionstrategy.com/images/d/db/Swamp_Hag.jpg"],
           ["Transmogrify", "Adventures", ["Action", "Reserve"], 4, ["Tavern Mat", "Trash"], [], "https://wiki.dominionstrategy.com/images/a/a9/Transmogrify.jpg"],
           ["Treasure Trove", "Adventures", ["Treasure"], 5, [], [], "https://wiki.dominionstrategy.com/images/2/22/Treasure_Trove.jpg"],
           ["Wine Merchant", "Adventures", ["Action", "Reserve"], 5, ["Tavern Mat"], ["Buy"], "https://wiki.dominionstrategy.com/images/b/b2/Wine_Merchant.jpg"],
           ["Archive", "Empires", ["Action", "Duration"], 5, [], [], "https://wiki.dominionstrategy.com/images/2/26/Archive.jpg"],
           ["Capital", "Empires", ["Treasure"], 5, ["Debt"], ["Buy"], "https://wiki.dominionstrategy.com/images/e/eb/Capital.jpg"],
           ["Castles", "Empires", ["Victory", "Castle", "Treasure", "Action"], 3, ["Victory Token", "Trash"], ["Trash", "Split"], "https://wiki.dominionstrategy.com/images/d/df/Castles.jpg"],
           ["Catapult and Rocks", "Empires", ["Action", "Attack", "Treasure"], 3, ["Trash", "Curse"], ["Trash", "Split"], "https://wiki.dominionstrategy.com/images/7/75/Catapult_Rocks.jpg"],
           ["Chariot Race", "Empires", ["Action"], 3, ["Victory Token"], [], "https://wiki.dominionstrategy.com/images/7/7c/Chariot_Race.jpg"],
           ["Charm", "Empires", ["Treasure"], 5, [], ["Buy"], "https://wiki.dominionstrategy.com/images/d/de/Charm.jpg"],
           ["City Quarter", "Empires", ["Action"], -8, ["Debt"], ["Plus Action"], "https://wiki.dominionstrategy.com/images/4/4e/City_Quarter.jpg"],
           ["Crown", "Empires", ["Action", "Treasure"], 5, [], [], "https://wiki.dominionstrategy.com/images/9/91/Crown.jpg"],
           ["Encampment and Plunder", "Empires", ["Action", "Treasure"], 2, ["Victory Token"], ["Split"], "https://wiki.dominionstrategy.com/images/9/94/Encampment_Plunder.jpg"],
           ["Enchantress", "Empires", ["Action", "Attack", "Duration"], 3, [], [], "https://wiki.dominionstrategy.com/images/b/bb/Enchantress.jpg"],
           ["Engineer", "Empires", ["Action"], -4, ["Trash", "Debt"], [], "https://wiki.dominionstrategy.com/images/a/ab/Engineer.jpg"],
           ["Farmers Market", "Empires", ["Action", "Gathering"], 3, ["Victory Token"], ["Buy"], "https://wiki.dominionstrategy.com/images/3/37/Farmers%27_Market.jpg"],
           ["Forum", "Empires", ["Action"], 5, [], ["Buy"], "https://wiki.dominionstrategy.com/images/1/15/Forum.jpg"],
           ["Gladiator and Fortune", "Empires", ["Action", "Treasure"], 3, ["Debt"], ["Buy", "Split"], "https://wiki.dominionstrategy.com/images/5/5d/Gladiator_Fortune.jpg"],
           ["Groundskeeper", "Empires", ["Action"], 5, ["Victory Token"], [], "https://wiki.dominionstrategy.com/images/3/33/Groundskeeper.jpg"],
           ["Legionary", "Empires", ["Action", "Attack"], 5, [], [], "https://wiki.dominionstrategy.com/images/6/64/Legionary.jpg"],
           ["Overlord", "Empires", ["Action", "Command"], -8, ["Debt"], [], "https://wiki.dominionstrategy.com/images/5/5e/Overlord.jpg"],
           ["Patrician and Emporium", "Empires", ["Action"], 2, ["Victory Token"], ["Split"], "https://wiki.dominionstrategy.com/images/0/0b/Patrician_Emporium.jpg"],
           ["Royal Blacksmith", "Empires", ["Action"], -8, ["Debt"], [], "https://wiki.dominionstrategy.com/images/c/cb/Royal_Blacksmith.jpg"],
           ["Sacrifice", "Empires", ["Action"], 4, ["Trash", "Victory Token"], [], "https://wiki.dominionstrategy.com/images/5/51/Sacrifice.jpg"],
           ["Settlers and Bustling Village", "Empires", ["Action"], 2, [], ["Split", "Plus Action"], "https://wiki.dominionstrategy.com/images/4/48/Settlers_Bustling_Village.jpg"],
           ["Temple", "Empires", ["Action", "Gathering"], 4, ["Victory Token", "Trash"], [], "https://wiki.dominionstrategy.com/images/9/9f/Temple.jpg"],
           ["Villa", "Empires", ["Action"], 4, [], ["Plus Action"], "https://wiki.dominionstrategy.com/images/f/f7/Villa.jpg"],
           ["Wild Hunt", "Empires", ["Action", "Gathering"], 5, ["Victory Token"], [], "https://wiki.dominionstrategy.com/images/4/48/Wild_Hunt.jpg"],
           ["Bard", "Nocturne", ["Action", "Fate"], 4, ["Boon", "Trash", "Will-o-Wisp"], [], "https://wiki.dominionstrategy.com/images/e/ee/Bard.jpg"],
           ["Blessed Village", "Nocturne", ["Action", "Fate"], 4, ["Boon", "Trash", "Will-o-Wisp"], ["Plus Action"], "https://wiki.dominionstrategy.com/images/e/e4/Blessed_Village.jpg"],
           ["Cemetery", "Nocturne", ["Victory"], 4, ["Trash", "Ghost"], ["Heirloom"], "https://wiki.dominionstrategy.com/images/1/18/Cemetery.jpg"],
           ["Changeling", "Nocturne", ["Night"], 3, ["Trash"], [], "https://wiki.dominionstrategy.com/images/e/e9/Changeling.jpg"],
           ["Cobbler", "Nocturne", ["Night", "Duration"], 5, [], [], "https://wiki.dominionstrategy.com/images/5/51/Cobbler.jpg"],
           ["Conclave", "Nocturne", ["Action"], 4, [], [], "https://wiki.dominionstrategy.com/images/1/1f/Conclave.jpg"],
           ["Crypt", "Nocturne", ["Night", "Duration"], 5, [], [], "https://wiki.dominionstrategy.com/images/8/84/Crypt.jpg"],
           ["Cursed Village", "Nocturne", ["Action", "Doom"], 5, ["Hex", "Trash", "Curse"], ["Plus Action"], "https://wiki.dominionstrategy.com/images/c/c9/Cursed_Village.jpg"],
           ["Den of Sin", "Nocturne", ["Night", "Duration"], 5, [], [], "https://wiki.dominionstrategy.com/images/d/d7/Den_of_Sin.jpg"],
           ["Devils Workshop", "Nocturne", ["Night"], 4, ["Imp"], [], "https://wiki.dominionstrategy.com/images/0/07/Devil%27s_Workshop.jpg"],
           ["Druid", "Nocturne", ["Action", "Fate"], 2, ["Boon", "Trash", "Will-o-Wisp"], [], "https://wiki.dominionstrategy.com/images/f/f0/Druid.jpg"],
           ["Exorcist", "Nocturne", ["Night"], 4, ["Ghost", "Imp", "Will-o-Wisp", "Trash"], [], "https://wiki.dominionstrategy.com/images/5/51/Exorcist.jpg"],
           ["Faithful Hound", "Nocturne", ["Action", "Reaction"], 2, [], [], "https://wiki.dominionstrategy.com/images/a/ae/Faithful_HoundOld.jpg"],
           ["Fool", "Nocturne", ["Action", "Fate"], 3, ["Lost in the Woods", "Boon", "Trash", "Will-o-Wisp"], ["Heirloom"], "https://wiki.dominionstrategy.com/images/d/d2/Fool.jpg"],
           ["Ghost Town", "Nocturne", ["Night", "Duration"], 3, [], [], "https://wiki.dominionstrategy.com/images/7/73/Ghost_Town.jpg"],
           ["Guardian", "Nocturne", ["Night", "Duration"], 2, [], ["Defense"], "https://wiki.dominionstrategy.com/images/f/fa/Guardian.jpg"],
           ["Idol", "Nocturne", ["Treasure", "Attack", "Fate"], 5, ["Boon", "Trash", "Will-o-Wisp", "Curse"], [], "https://wiki.dominionstrategy.com/images/7/79/Idol.jpg"],
           ["Leprechaun", "Nocturne", ["Action", "Doom"], 3, ["Hex", "Trash", "Curse", "Wish"], [], "https://wiki.dominionstrategy.com/images/2/23/Leprechaun.jpg"],
           ["Monastery", "Nocturne", ["Night"], 2, ["Trash"], [], "https://wiki.dominionstrategy.com/images/7/71/MonasteryOld.jpg"],
           ["Necromancer", "Nocturne", ["Action"], 4, [], ["Trash"], "https://wiki.dominionstrategy.com/images/7/7e/Necromancer.jpg"],
           ["Night Watchman", "Nocturne", ["Night"], 3, [], [], "https://wiki.dominionstrategy.com/images/2/20/Night_WatchmanOld.jpg"],
           ["Pixie", "Nocturne", ["Action", "Fate"], 2, ["Boon", "Trash", "Will-o-Wisp"], ["Heirloom"], "https://wiki.dominionstrategy.com/images/f/f7/Pixie.jpg"],
           ["Pooka", "Nocturne", ["Action"], 5, ["Curse", "Trash"], ["Heirloom"], "https://wiki.dominionstrategy.com/images/a/a1/PookaOld.jpg"],
           ["Raider", "Nocturne", ["Night", "Duration", "Attack"], 6, [], [], "https://wiki.dominionstrategy.com/images/3/3e/RaiderOld.jpg"],
           ["Sacred Grove", "Nocturne", ["Action", "Fate"], 5, ["Boon", "Trash", "Will-o-Wisp"], [], "https://wiki.dominionstrategy.com/images/3/3a/Sacred_Grove.jpg"],
           ["Secret Cave", "Nocturne", ["Action", "Duration"], 3, ["Trash", "Wish"], ["Heirloom"], "https://wiki.dominionstrategy.com/images/8/8d/Secret_Cave.jpg"],
           ["Shepherd", "Nocturne", ["Action"], 4, [], ["Heirloom"], "https://wiki.dominionstrategy.com/images/a/a9/Shepherd.jpg"],
           ["Skulk", "Nocturne", ["Action", "Attack", "Doom"], 4, ["Hex", "Trash", "Curse"], ["Buy"], "https://wiki.dominionstrategy.com/images/4/4f/Skulk.jpg"],
           ["Tormentor", "Nocturne", ["Action", "Attack", "Doom"], 5, ["Hex", "Trash", "Curse", "Imp"], [], "https://wiki.dominionstrategy.com/images/0/07/Tormentor.jpg"],
           ["Tracker", "Nocturne", ["Action", "Fate"], 2, ["Boon", "Trash", "Will-o-Wisp"], ["Heirloom"], "https://wiki.dominionstrategy.com/images/9/9a/Tracker.jpg"],
           ["Tragic Hero", "Nocturne", ["Action"], 5, ["Trash"], ["Buy"], "https://wiki.dominionstrategy.com/images/9/9a/Tragic_HeroOld.jpg"],
           ["Vampire", "Nocturne", ["Night", "Attack", "Doom"], 5, ["Hex", "Trash", "Curse"], [], "https://wiki.dominionstrategy.com/images/2/2a/VampireOld.jpg"],
           ["Werewolf", "Nocturne", ["Night", "Attack", "Doom", "Action"], 5, ["Hex", "Trash", "Curse"], [], "https://wiki.dominionstrategy.com/images/4/4b/Werewolf.jpg"],
           ["Augurs", "Allies", ["Action", "Augur", "Attack"], 3, ["Trash", "Curse"], ["Split", "Buy"], "https://wiki.dominionstrategy.com/images/c/c3/Augurs.jpg"],
           ["Barbarian", "Allies", ["Action", "Attack"], 5, ["Curse", "Trash"], [], "https://wiki.dominionstrategy.com/images/9/99/Barbarian.jpg"],
           ["Bauble", "Allies", ["Treasure", "Liaison"], 2, [], ["Buy"], "https://wiki.dominionstrategy.com/images/2/2e/Bauble.jpg"],
           ["Broker", "Allies", ["Action", "Liaison"], 4, ["Trash"], [], "https://wiki.dominionstrategy.com/images/3/32/Broker.jpg"],
           ["Captial City", "Allies", ["Action"], 5, [], ["Plus Action"], "https://wiki.dominionstrategy.com/images/2/28/Capital_City.jpg"],
           ["Carpenter", "Allies", ["Action"], 4, ["Trash"], [], "https://wiki.dominionstrategy.com/images/5/51/Carpenter.jpg"],
           ["Clashes", "Allies", ["Action", "Clash", "Attack", "Duration", "Victory"], 3, [], ["Split"], "https://wiki.dominionstrategy.com/images/c/ca/Clashes.jpg"],
           ["Contract", "Allies", ["Treasure", "Duration", "Liaison"], 5, [], [], "https://wiki.dominionstrategy.com/images/b/bb/Contract.jpg"],
           ["Courier", "Allies", ["Action"], 4, [], [], "https://wiki.dominionstrategy.com/images/6/6f/Courier.jpg"],
           ["Emissary", "Allies", ["Action", "Liaison"], 5, [], [], "https://wiki.dominionstrategy.com/images/9/99/Emissary.jpg"],
           ["Forts", "Allies", ["Action", "Fort", "Duration", "Victory"], 3, ["Coin Token"], ["Split"], "https://wiki.dominionstrategy.com/images/7/74/Forts.jpg"],
           ["Galleria", "Allies", ["Action"], 5, [], ["Buy"], "https://wiki.dominionstrategy.com/images/2/23/Galleria.jpg"],
           ["Guildmaster", "Allies", ["Action", "Liaison"], 5, [], [], "https://wiki.dominionstrategy.com/images/b/ba/Guildmaster.jpg"],
           ["Highwayman", "Allies", ["Action", "Duration", "Attack"], 5, [], [], "https://wiki.dominionstrategy.com/images/7/7c/Highwayman.jpg"],
           ["Hunter", "Allies", ["Action"], 5, [], [], "https://wiki.dominionstrategy.com/images/2/2a/Hunter.jpg"],
           ["Importer", "Allies", ["Action", "Duration", "Liaison"], 5, [], [], "https://wiki.dominionstrategy.com/images/a/a2/Importer.jpg"],
           ["Innkeeper", "Allies", ["Action"], 4, [], [], "https://wiki.dominionstrategy.com/images/0/01/Innkeeper.jpg"],
           ["Marquis", "Allies", ["Action"], 6, [], ["Buy"], "https://wiki.dominionstrategy.com/images/4/41/Marquis.jpg"],
           ["Merchant Camp", "Allies", ["Action"], 3, [], ["Plus Action"], "https://wiki.dominionstrategy.com/images/c/c3/Merchant_Camp.jpg"],
           ["Modify", "Allies", ["Action"], 5, ["Trash"], [], "https://wiki.dominionstrategy.com/images/d/d8/Modify.jpg"],
           ["Odysseys", "Allies", ["Action", "Odyssey", "Duration", "Treasure", "Victory"], 3, [], ["Split"], "https://wiki.dominionstrategy.com/images/d/d1/Odysseys.jpg"],
           ["Royal Galley", "Allies", ["Action", "Duration"], 4, [], [], "https://wiki.dominionstrategy.com/images/9/95/Royal_Galley.jpg"],
           ["Sentinel", "Allies", ["Action"], 3, [], [], "https://wiki.dominionstrategy.com/images/9/90/Sentinel.jpg"],
           ["Skirmisher", "Allies", ["Action", "Attack"], 5, [], [], "https://wiki.dominionstrategy.com/images/7/7f/Skirmisher.jpg"],
           ["Specialist", "Allies", ["Action"], 5, [], [], "https://wiki.dominionstrategy.com/images/4/41/Specialist.jpg"],
           ["Swap", "Allies", ["Action"], 5, [], [], "https://wiki.dominionstrategy.com/images/5/50/Swap.jpg"],
           ["Sycophant", "Allies", ["Action", "Liaison"], 2, [], ["Trash"], "https://wiki.dominionstrategy.com/images/4/4b/Sycophant.jpg"],
           ["Town", "Allies", ["Action"], 4, [], ["Plus Action", "Buy"], "https://wiki.dominionstrategy.com/images/8/8b/Town.jpg"],
           ["Townsfolk", "Allies", ["Action"], 2, [], ["Split"], "https://wiki.dominionstrategy.com/images/8/83/Townsfolk.jpg"],
           ["Underling", "Allies", ["Action", "Liaison"], 3, [], [], "https://wiki.dominionstrategy.com/images/c/c6/Underling.jpg"],
           ["Wizards", "Allies", ["Action", "Wizard", "Liaison", "Duration", "Attack"], 3, ["Trash", "Curse"], ["Trash"], "https://wiki.dominionstrategy.com/images/3/3d/Wizards.jpg"],
           ["Abundance", "Plunder", ["Treasure", "Duration"], 4, [], ["Buy"], "https://wiki.dominionstrategy.com/images/a/ac/Abundance.jpg"],
           ["Buried Treasure", "Plunder", ["Treasure", "Duration"], 5, [], ["Buy"], "https://wiki.dominionstrategy.com/images/4/4c/Buried_Treasure.jpg"],
           ["Cabin Boy", "Plunder", ["Action", "Duration"], 4, ["Trash"], [], "https://wiki.dominionstrategy.com/images/d/d1/Cabin_Boy.jpg"],
           ["Cage", "Plunder", ["Treasure", "Duration"], 2, ["Trash"], [], "https://wiki.dominionstrategy.com/images/6/60/Cage.jpg"],
           ["Crew", "Plunder", ["Action", "Duration"], 5, [], [], "https://wiki.dominionstrategy.com/images/d/da/Crew.jpg"],
           ["Crucible", "Plunder", ["Treasure"], 4, ["Trash"], [], "https://wiki.dominionstrategy.com/images/9/9a/Crucible.jpg"],
           ["Cutthroat", "Plunder", ["Action", "Duration", "Attack"], 5, ["Loot", "Trash"], [], "https://wiki.dominionstrategy.com/images/2/22/Cutthroat.jpg"],
           ["Enlarge", "Plunder", ["Action", "Duration"], 5, [], [], "https://wiki.dominionstrategy.com/images/9/90/Enlarge.jpg"],
           ["Figurine", "Plunder", ["Treasure"], 5, [], ["Buy"], "https://wiki.dominionstrategy.com/images/c/cf/Figurine.jpg"],
           ["First Mate", "Plunder", ["Action"], 5, [], [], "https://wiki.dominionstrategy.com/images/7/79/First_Mate.jpg"],
           ["Flagship", "Plunder", ["Action", "Duration", "Command"], 4, [], [], "https://wiki.dominionstrategy.com/images/2/28/Flagship.jpg"],
           ["Fortune Hunter", "Plunder", ["Action"], 4, [], [], "https://wiki.dominionstrategy.com/images/1/1a/Fortune_Hunter.jpg"],
           ["Frigate", "Plunder", ["Action", "Duration", "Attack"], 5, [], [], "https://wiki.dominionstrategy.com/images/1/1c/Frigate.jpg"],
           ["Gondola", "Plunder", ["Treasure", "Duration"], 4, [], [], "https://wiki.dominionstrategy.com/images/e/eb/Gondola.jpg"],
           ["Grotto", "Plunder", ["Action", "Duration"], 2, [], [], "https://wiki.dominionstrategy.com/images/2/2a/Grotto.jpg"],
           ["Harbor Village", "Plunder", ["Action"], 4, [], ["Plus Action"], "https://wiki.dominionstrategy.com/images/5/5c/Harbor_Village.jpg"],
           ["Jewelled Egg", "Plunder", ["Treasure"], 2, ["Loot", "Trash"], ["Trash", "Buy"], "https://wiki.dominionstrategy.com/images/f/fd/Jewelled_Egg.jpg"],
           ["Kings Cache", "Plunder", ["Treasure"], 7, [], [], "https://wiki.dominionstrategy.com/images/e/e7/King%27s_Cache.jpg"],
           ["Landing Party", "Plunder", ["Action", "Duration"], 4, [], ["Plus Action"], "https://wiki.dominionstrategy.com/images/0/0d/Landing_Party.jpg"],
           ["Longship", "Plunder", ["Action", "Duration"], 5, [], ["Plus Action"], "https://wiki.dominionstrategy.com/images/8/8d/Longship.jpg"],
           ["Mapmaker", "Plunder", ["Action", "Reaction"], 4, [], [], "https://wiki.dominionstrategy.com/images/7/7e/Mapmaker.jpg"],
           ["Maroon", "Plunder", ["Action"], 4, ["Trash"], [], "https://wiki.dominionstrategy.com/images/4/4a/Maroon.jpg"],
           ["Mining Road", "Plunder", ["Action"], 5, [], ["Buy"], "https://wiki.dominionstrategy.com/images/9/9b/Mining_Road.jpg"],
           ["Pendant", "Plunder", ["Treasure"], 5, [], [], "https://wiki.dominionstrategy.com/images/c/c2/Pendant.jpg"],
           ["Pickaxe", "Plunder", ["Treasure"], 5, ["Loot", "Trash"], [], "https://wiki.dominionstrategy.com/images/d/d3/Pickaxe.jpg"],
           ["Pilgrim", "Plunder", ["Action"], 5, [], [], "https://wiki.dominionstrategy.com/images/6/61/Pilgrim.jpg"],
           ["Quartermaster", "Plunder", ["Action", "Duration"], 5, [], [], "https://wiki.dominionstrategy.com/images/3/3c/Quartermaster.jpg"],
           ["Rope", "Plunder", ["Treasure", "Duration"], 4, ["Trash"], ["Buy"], "https://wiki.dominionstrategy.com/images/2/2a/Rope.jpg"],
           ["Sack of Loot", "Plunder", ["Treasure"], 6, ["Loot", "Trash"], ["Buy"], "https://wiki.dominionstrategy.com/images/5/51/Sack_of_Loot.jpg"],
           ["Search", "Plunder", ["Action", "Duration"], 2, ["Loot", "Trash"], [], "https://wiki.dominionstrategy.com/images/0/01/Search.jpg"],
           ["Secluded Shrine", "Plunder", ["Action", "Duration"], 3, ["Trash"], [], "https://wiki.dominionstrategy.com/images/8/80/Secluded_Shrine.jpg"],
           ["Shaman", "Plunder", ["Action"], 2, ["Trash"], [], "https://wiki.dominionstrategy.com/images/d/d1/Shaman.jpg"],
           ["Silver Mine", "Plunder", ["Treasure"], 5, [], [], "https://wiki.dominionstrategy.com/images/c/ca/Silver_Mine.jpg"],
           ["Siren", "Plunder", ["Action", "Duration", "Attack"], 3, ["Trash", "Curse"], [], "https://wiki.dominionstrategy.com/images/6/6b/Siren.jpg"],
           ["Stowaway", "Plunder", ["Action", "Duration", "Reaction"], 3, [], [], "https://wiki.dominionstrategy.com/images/6/66/Stowaway.jpg"],
           ["Swamp Shacks", "Plunder", ["Action"], 4, [], ["Plus Action"], "https://wiki.dominionstrategy.com/images/6/64/Swamp_Shacks.jpg"],
           ["Taskmaster", "Plunder", ["Action", "Duration"], 3, [], [], "https://wiki.dominionstrategy.com/images/c/cc/Taskmaster.jpg"],
           ["Tools", "Plunder", ["Treasure"], 4, [], [], "https://wiki.dominionstrategy.com/images/c/cc/Tools.jpg"],
           ["Trickster", "Plunder", ["Action", "Attack"], 5, ["Curse"], [], "https://wiki.dominionstrategy.com/images/8/8a/Trickster.jpg"],
           ["Wealthy Village", "Plunder", ["Action"], 5, ["Loot", "Trash"], ["Plus Action"], "https://wiki.dominionstrategy.com/images/2/20/Wealthy_Village.jpg"],
           ["Alley", "Rising Sun", ["Action", "Shadow"], 4, [], [], "https://wiki.dominionstrategy.com/images/3/3a/Alley.jpg"],
           ["Aristocrat", "Rising Sun", ["Action"], 3, [], ["Buy", "Plus Action"], "https://wiki.dominionstrategy.com/images/0/01/Aristocrat.jpg"],
           ["Arist", "Rising Sun", ["Action"], -8, ["Debt"], [], "https://wiki.dominionstrategy.com/images/4/4f/Artist.jpg"],
           ["Change", "Rising Sun", ["Action"], 4, ["Debt", "Trash"], [], "https://wiki.dominionstrategy.com/images/5/56/Change.jpg"],
           ["Craftsman", "Rising Sun", ["Action"], 3, ["Debt"], [], "https://wiki.dominionstrategy.com/images/7/75/Craftsman.jpg"],
           ["Daimyo", "Rising Sun", ["Action", "Command"], -6, ["Debt"], [], "https://wiki.dominionstrategy.com/images/0/04/Daimyo.jpg"],
           ["Fishmonger", "Rising Sun", ["Action", "Shadow"], 2, [], ["Buy"], "https://wiki.dominionstrategy.com/images/5/54/Fishmonger.jpg"],
           ["Gold Mine", "Rising Sun", ["Action"], 5, ["Debt"], ["Buy"], "https://wiki.dominionstrategy.com/images/c/c2/Gold_Mine.jpg"],
           ["Imperial Envoy", "Rising Sun", ["Action"], 5, ["Debt"], ["Buy"], "https://wiki.dominionstrategy.com/images/5/5e/Imperial_Envoy.jpg"],
           ["Kitsune", "Rising Sun", ["Action", "Attack", "Omen"], 5, ["Curse"], ["Plus Action"], "https://wiki.dominionstrategy.com/images/d/dc/Kitsune.jpg"],
           ["Litter", "Rising Sun", ["Action"], 5, ["Debt"], ["Plus Action"], "https://wiki.dominionstrategy.com/images/6/6d/Litter.jpg"],
           ["Mountain Shrine", "Rising Sun", ["Action", "Omen"], -5, ["Debt", "Trash"], ["Trash"], "https://wiki.dominionstrategy.com/images/5/5a/Mountain_Shrine.jpg"],
           ["Ninja", "Rising Sun", ["Action", "Attack", "Shadow"], 4, [], [], "https://wiki.dominionstrategy.com/images/7/76/Ninja.jpg"],
           ["Poet", "Rising Sun", ["Action", "Omen"], 4, [], [], "https://wiki.dominionstrategy.com/images/4/42/Poet.jpg"],
           ["Rice", "Rising Sun", ["Treasure"], 7, [], ["Buy"], "https://wiki.dominionstrategy.com/images/c/cd/Rice.jpg"],
           ["Rice Broker", "Rising Sun", ["Action"], 5, ["Trash"], [], "https://wiki.dominionstrategy.com/images/a/ac/Rice_Broker.jpg"],
           ["River Shrine", "Rising Sun", ["Action", "Omen"], 4, ["Trash"], [], "https://wiki.dominionstrategy.com/images/b/bb/River_Shrine.jpg"],
           ["Riverboat", "Rising Sun", ["Action", "Duration"], 3, [], [], "https://wiki.dominionstrategy.com/images/d/d8/Riverboat.jpg"],
           ["Ronin", "Rising Sun", ["Action", "Shadow"], 5, [], [], "https://wiki.dominionstrategy.com/images/f/f6/Ronin.jpg"],
           ["Root Cellar", "Rising Sun", ["Action"], 3, ["Debt"], [], "https://wiki.dominionstrategy.com/images/1/16/Root_Cellar.jpg"],
           ["Rustic Village", "Rising Sun", ["Action", "Omen"], 4, [], ["Plus Action"], "https://wiki.dominionstrategy.com/images/0/06/Rustic_Village.jpg"],
           ["Samurai", "Rising Sun", ["Action", "Duration", "Attack"], 6, [], [], "https://wiki.dominionstrategy.com/images/0/0e/Samurai.jpg"],
           ["Snake Witch", "Rising Sun", ["Action", "Attack"], 2, ["Curse"], [], "https://wiki.dominionstrategy.com/images/d/d6/Snake_Witch.jpg"],
           ["Tanuki", "Rising Sun", ["Action", "Shadow"], 5, ["Trash"], [], "https://wiki.dominionstrategy.com/images/7/71/Tanuki.jpg"],
           ["Tea House", "Rising Sun", ["Action", "Omen"], 5, [], [], "https://wiki.dominionstrategy.com/images/3/39/Tea_House.jpg"],
           ["Ambassador", "Seaside", ["Action", "Attack"], 3, [], [], "https://wiki.dominionstrategy.com/images/7/74/Ambassador.jpg"],
           ["Bazaar", "Seaside", ["Action"], 5, [], ["Plus Action"], "https://wiki.dominionstrategy.com/images/3/3d/BazaarOld2.jpg"],
           ["Caravan", "Seaside", ["Action", "Duration"], 4, [], [], "https://wiki.dominionstrategy.com/images/3/3b/CaravanOld2.jpg"],
           ["Cutpurse", "Seaside", ["Action", "Attack"], 4, [], [], "https://wiki.dominionstrategy.com/images/4/4e/CutpurseOld2.jpg"],
           ["Embargo", "Seaside", ["Action"], 2, ["Trash", "Embargo Token", "Curse"], [], "https://wiki.dominionstrategy.com/images/f/fb/Embargo.jpg"],
           ["Explorer", "Seaside", ["Action"], 5, [], [], "https://wiki.dominionstrategy.com/images/3/3a/Explorer.jpg"],
           ["Fishing Village", "Seaside", ["Action", "Duration"], 3, [], ["Plus Action"], "https://wiki.dominionstrategy.com/images/1/1e/Fishing_VillageOld2.jpg"],
           ["Ghost Ship", "Seaside", ["Action", "Attack"], 5, [], [], "https://wiki.dominionstrategy.com/images/0/0a/Ghost_Ship.jpg"],
           ["Haven", "Seaside", ["Action", "Duration"], 2, [], [], "https://wiki.dominionstrategy.com/images/c/c2/HavenOld2.jpg"],
           ["Island", "Seaside", ["Action", "Victory"], 4, ["Island Mat"], [], "https://wiki.dominionstrategy.com/images/b/b3/IslandOld2.jpg"],
           ["Lighthouse", "Seaside", ["Action", "Duration"], 2, [], ["Defense"], "https://wiki.dominionstrategy.com/images/c/c9/LighthouseOld2.jpg"],
           ["Lookout", "Seaside", ["Action"], 3, ["Trash"], [], "https://wiki.dominionstrategy.com/images/a/a8/LookoutOld2.jpg"],
           ["Merchant Ship", "Seaside", ["Action", "Duration"], 5, [], [], "https://wiki.dominionstrategy.com/images/9/92/Merchant_ShipOld2.jpg"],
           ["Native Village", "Seaside", ["Action"], 2, ["Native Village Mat"], ["Plus Action"], "https://wiki.dominionstrategy.com/images/d/d3/Native_VillageOld2.jpg"],
           ["Navigator", "Seaside", ["Action"], 4, [], [], "https://wiki.dominionstrategy.com/images/d/dd/Navigator.jpg"],
           ["Outpost", "Seaside", ["Action", "Duration"], 5, [], [], "https://wiki.dominionstrategy.com/images/f/fc/OutpostOld2.jpg"],
           ["Pearl Diver", "Seaside", ["Action"], 2, [], [], "https://wiki.dominionstrategy.com/images/5/56/Pearl_Diver.jpg"],
           ["Pirate Ship", "Seaside", ["Action", "Attack"], 4, ["Coin Token", "Pirate Ship Mat", "Trash"], [], "https://wiki.dominionstrategy.com/images/4/42/Pirate_Ship.jpg"],
           ["Salvager", "Seaside", ["Action"], 4, ["Trash"], ["Buy"], "https://wiki.dominionstrategy.com/images/0/01/SalvagerOld2.jpg"],
           ["Sea Hag", "Seaside", ["Action", "Attack"], 4, ["Curse"], [], "https://wiki.dominionstrategy.com/images/8/8d/Sea_Hag.jpg"],
           ["Smugglers", "Seaside", ["Action"], 3, [], [], "https://wiki.dominionstrategy.com/images/7/74/SmugglersOld2.jpg"],
           ["Tactician", "Seaside", ["Action", "Duration"], 5, [], ["Buy"], "https://wiki.dominionstrategy.com/images/3/3f/TacticianOld2.jpg"],
           ["Treasure Map", "Seaside", ["Action"], 4, ["Trash"], [], "https://wiki.dominionstrategy.com/images/0/0a/Treasure_MapOld2.jpg"],
           ["Treasury", "Seaside", ["Action"], 5, [], [], "https://wiki.dominionstrategy.com/images/3/38/TreasuryOld2.jpg"],
           ["Warehouse", "Seaside", ["Action"], 3, [], [], "https://wiki.dominionstrategy.com/images/5/5b/WarehouseOld2.jpg"],
           ["Wharf", "Seaside", ["Action", "Duration"], 5, [], ["Buy"], "https://wiki.dominionstrategy.com/images/0/0d/WharfOld2.jpg"],
           ["Astrolabe", "Seaside2", ["Treasure", "Duration"], 3, [], ["Buy"], "https://wiki.dominionstrategy.com/images/1/1b/Astrolabe.jpg"],
           ["Blockade", "Seaside2", ["Action", "Duration", "Attack"], 4, ["Curse"], [], "https://wiki.dominionstrategy.com/images/d/df/Blockade.jpg"],
           ["Corsair", "Seaside2", ["Action", "Duration", "Attack"], 5, ["Trash"], [], "https://wiki.dominionstrategy.com/images/e/ea/Corsair.jpg"],
           ["Monkey", "Seaside2", ["Action", "Duration"], 3, [], [], "https://wiki.dominionstrategy.com/images/3/30/Monkey.jpg"],
           ["Pirate", "Seaside2", ["Action", "Duration", "Reaction"], 6, [], [], "https://wiki.dominionstrategy.com/images/e/ec/Pirate.jpg"],
           ["Sailor", "Seaside2", ["Action"], 4, ["Trash"], [], "https://wiki.dominionstrategy.com/images/b/bd/Sailor.jpg"],
           ["Sea Chart", "Seaside2", ["Action"], 3, [], [], "https://wiki.dominionstrategy.com/images/a/a7/Sea_Chart.jpg"],
           ["Sea Witch", "Seaside2", ["Action", "Duration", "Attack"], 5, ["Curse"], [], "https://wiki.dominionstrategy.com/images/1/14/Sea_Witch.jpg"],
           ["Tide Pools", "Seaside2", ["Action", "Duration"], 4, [], [], "https://wiki.dominionstrategy.com/images/d/de/Tide_Pools.jpg"],
           ["Animal Fair", "Menagerie", ["Action"], 7, ["Trash"], ["Buy"], "https://wiki.dominionstrategy.com/images/f/fb/Animal_Fair.jpg"],
           ["Barge", "Menagerie", ["Action", "Duration"], 5, [], ["Buy"], "https://wiki.dominionstrategy.com/images/a/ac/Barge.jpg"],
           ["Black Cat", "Menagerie", ["Action", "Attack", "Reaction"], 2, ["Curse"], [], "https://wiki.dominionstrategy.com/images/7/77/Black_Cat.jpg"],
           ["Bounty Hunter", "Menagerie", ["Action"], 4, ["Exile"], [], "https://wiki.dominionstrategy.com/images/2/26/Bounty_Hunter.jpg"],
           ["Camel Train", "Menagerie", ["Action"], 3, ["Exile"], [], "https://wiki.dominionstrategy.com/images/1/1a/Camel_Train.jpg"],
           ["Cardinal", "Menagerie", ["Action", "Attack"], 4, ["Exile"], [], "https://wiki.dominionstrategy.com/images/d/da/Cardinal.jpg"],
           ["Cavalry", "Menagerie", ["Action"], 4, ["Horse"], [], "https://wiki.dominionstrategy.com/images/b/bb/Cavalry.jpg"],
           ["Coven", "Menagerie", ["Action", "Attack"], 5, ["Exile", "Curse"], [], "https://wiki.dominionstrategy.com/images/0/05/Coven.jpg"],
           ["Destrier", "Menagerie", ["Action"], 6, [], [], "https://wiki.dominionstrategy.com/images/4/48/Destrier.jpg"],
           ["Displace", "Menagerie", ["Action"], 5, ["Exile"], [], "https://wiki.dominionstrategy.com/images/9/9f/Displace.jpg"],
           ["Falconer", "Menagerie", ["Action", "Reaction"], 5, [], [], "https://wiki.dominionstrategy.com/images/a/ad/Falconer.jpg"],
           ["Fisherman", "Menagerie", ["Action"], 5, [], [], "https://wiki.dominionstrategy.com/images/a/ac/Fisherman.jpg"],
           ["Gatekeeper", "Menagerie", ["Action", "Duration", "Attack"], 5, ["Exile"], [], "https://wiki.dominionstrategy.com/images/3/36/Gatekeeper.jpg"],
           ["Goatherder", "Menagerie", ["Action"], 3, ["Trash"], ["Trash"], "https://wiki.dominionstrategy.com/images/f/ff/Goatherd.jpg"],
           ["Groom", "Menagerie", ["Action"], 4, ["Horse"], [], "https://wiki.dominionstrategy.com/images/a/a1/Groom.jpg"],
           ["Hostelry", "Menagerie", ["Action"], 4, ["Horse"], ["Plus Action"], "https://wiki.dominionstrategy.com/images/7/72/Hostelry.jpg"],
           ["Hunting Lodge", "Menagerie", ["Action"], 5, [], ["Plus Action"], "https://wiki.dominionstrategy.com/images/a/a5/Hunting_Lodge.jpg"],
           ["Kiln", "Menagerie", ["Action"], 5, [], [], "https://wiki.dominionstrategy.com/images/a/ad/Kiln.jpg"],
           ["Livery", "Menagerie", ["Action"], 5, ["Horse"], [], "https://wiki.dominionstrategy.com/images/b/b6/Livery.jpg"],
           ["Mastermind", "Menagerie", ["Action", "Duration"], 5, [], [], "https://wiki.dominionstrategy.com/images/2/2d/Mastermind.jpg"],
           ["Paddock", "Menagerie", ["Action"], 5, ["Horse"], [], "https://wiki.dominionstrategy.com/images/6/6b/Paddock.jpg"],
           ["Sanctuary", "Menagerie", ["Action"], 5, ["Exile"], ["Buy"], "https://wiki.dominionstrategy.com/images/9/94/Sanctuary.jpg"],
           ["Scrap", "Menagerie", ["Action"], 3, ["Trash", "Horse"], [], "https://wiki.dominionstrategy.com/images/b/b8/Scrap.jpg"],
           ["Sheepdog", "Menagerie", ["Action", "Reaction"], 3, [], [], "https://wiki.dominionstrategy.com/images/2/21/Sheepdog.jpg"],
           ["Sleigh", "Menagerie", ["Action", "Reaction"], 2, ["Horse"], [], "https://wiki.dominionstrategy.com/images/9/92/Sleigh.jpg"],
           ["Snowy Village", "Menagerie", ["Action"], 3, [], ["Plus Action", "Buy"], "https://wiki.dominionstrategy.com/images/7/7e/Snowy_Village.jpg"],
           ["Stockpile", "Menagerie", ["Treasure"], 3, ["Exile"], ["Buy"], "https://wiki.dominionstrategy.com/images/6/62/Stockpile.jpg"],
           ["Supplies", "Menagerie", ["Treasure"], 2, ["Horse"], [], "https://wiki.dominionstrategy.com/images/9/94/Supplies.jpg"],
           ["Village Green", "Menagerie", ["Action", "Duration", "Reaction"], 4, [], ["Plus Action"], "https://wiki.dominionstrategy.com/images/6/6a/Village_GreenOld.jpg"],
           ["Wayfarer", "Menagerie", ["Action"], 6, [], [], "https://wiki.dominionstrategy.com/images/2/24/Wayfarer.jpg"],
           ["Black Market", "Promo", ["Action"], 3, ["Potion"], [], "https://wiki.dominionstrategy.com/images/f/fa/Black_Market.jpg"],
           ["Captain", "Promo", ["Action", "Duration", "Command"], 6, [], [], "https://wiki.dominionstrategy.com/images/8/81/Captain.jpg"],
           ["Church", "Promo", ["Action", "Duration"], 3, ["Trash"], [], "https://wiki.dominionstrategy.com/images/d/df/Church.jpg"],
           ["Dismantle", "Promo", ["Action"], 4, ["Trash"], [], "https://wiki.dominionstrategy.com/images/c/c5/Dismantle.jpg"],
           ["Envoy", "Promo", ["Action"], 4, [], [], "https://wiki.dominionstrategy.com/images/0/0c/Envoy.jpg"],
           ["Governor", "Promo", ["Action"], 4, [], [], "https://wiki.dominionstrategy.com/images/a/a2/Governor.jpg"],
           ["Marchland", "Promo", ["Victory"], 5, [], ["Buy"], "https://wiki.dominionstrategy.com/images/b/bc/Marchland.jpg"],
           ["Prince", "Promo", ["Action", "Duration", "Command"], 8, [], [], "https://wiki.dominionstrategy.com/images/e/ea/Prince.jpg"],
           ["Sauna and Avanto", "Promo", ["Action"], 4, ["Trash"], [], "https://wiki.dominionstrategy.com/images/4/4a/Sauna_Avanto.jpg"],
           ["Stash", "Promo", ["Treasure"], 5, [], [], "https://wiki.dominionstrategy.com/images/2/23/Stash.jpg"],
           ["Walled Village", "Promo", ["Action"], 4, [], ["Plus Action"], "https://wiki.dominionstrategy.com/images/6/6c/Walled_Village.jpg"],
           ["Acting Troupe", "Renaissance", ["Action"], 3, ["Trash", "Villagers"], ["Plus Action"], "https://wiki.dominionstrategy.com/images/9/90/Acting_Troupe.jpg"],
           ["Border Guard", "Renaissance", ["Action"], 2, [], [], "https://wiki.dominionstrategy.com/images/8/88/Border_Guard.jpg"],
           ["Cargo Ship", "Renaissance", ["Action", "Duration"], 3, [], [], "https://wiki.dominionstrategy.com/images/b/ba/Cargo_Ship.jpg"],
           ["Ducat", "Renaissance", ["Treasure"], 2, ["Coffers", "Trash"], ["Plus Buy"], "https://wiki.dominionstrategy.com/images/d/dc/Ducat.jpg"],
           ["Experiment", "Renaissance", ["Action"], 3, [], [], "https://wiki.dominionstrategy.com/images/d/d3/Experiment.jpg"],
           ["Flag Bearer", "Renaissance", ["Action"], 4, [], ["Trash"], "https://wiki.dominionstrategy.com/images/e/e4/Flag_Bearer.jpg"],
           ["Hideout", "Renaissance", ["Action"], 4, ["Trash", "Curse"], ["Plus Action"], "https://wiki.dominionstrategy.com/images/3/3e/Hideout.jpg"],
           ["Improve", "Renaissance", ["Action"], 3, ["Trash"], [], "https://wiki.dominionstrategy.com/images/5/5a/Improve.jpg"],
           ["Inventor", "Renaissance", ["Action"], 4, [], [], "https://wiki.dominionstrategy.com/images/9/99/Inventor.jpg"],
           ["Lackeys", "Renaissance", ["Action"], 2, ["Villagers"], [], "https://wiki.dominionstrategy.com/images/e/e8/Lackeys.jpg"],
           ["Mountain Village", "Renaissance", ["Action"], 4, [], ["Plus Action"], "https://wiki.dominionstrategy.com/images/e/ed/Mountain_Village.jpg"],
           ["Old Witch", "Renaissance", ["Action", "Attack"], 5, ["Curse", "Trash"], [], "https://wiki.dominionstrategy.com/images/0/0e/Old_Witch.jpg"],
           ["Patron", "Renaissance", ["Action", "Reaction"], 4, ["Villager", "Coffers"], [], "https://wiki.dominionstrategy.com/images/7/7e/Patron.jpg"],
           ["Priest", "Renaissance", ["Action"], 4, ["Trash"], [], "https://wiki.dominionstrategy.com/images/b/b6/Priest.jpg"],
           ["Recruiter", "Renaissance", ["Action"], 5, ["Trash", "Villager"], [], "https://wiki.dominionstrategy.com/images/a/af/Recruiter.jpg"],
           ["Researcher", "Renaissance", ["Action", "Duration"], 4, ["Trash"], [], "https://wiki.dominionstrategy.com/images/3/36/Research.jpg"],
           ["Scepter", "Renaissance", ["Treasure", "Command"], 5, [], [], "https://wiki.dominionstrategy.com/images/d/dd/Scepter.jpg"],
           ["Scholar", "Renaissance", ["Action"], 5, [], [], "https://wiki.dominionstrategy.com/images/2/2e/Scholar.jpg"],
           ["Sculptor", "Renaissance", ["Action"], 5, ["Trash", "Villager"], [], "https://wiki.dominionstrategy.com/images/e/ee/Sculptor.jpg"],
           ["Seer", "Renaissance", ["Action"], 5, [], [], "https://wiki.dominionstrategy.com/images/4/4b/Seer.jpg"],
           ["Silk Merchant", "Renaissance", ["Action"], 4, ["Coffers", "Villager"], ["Trash"], "https://wiki.dominionstrategy.com/images/f/f2/Silk_Merchant.jpg"],
           ["Swashbuckler", "Renaissance", ["Action"], 5, ["Coffers"], [], "https://wiki.dominionstrategy.com/images/4/46/Swashbuckler.jpg"],
           ["Treasurer", "Renaissance", ["Action"], 5, ["Trash"], [], "https://wiki.dominionstrategy.com/images/8/87/Treasurer.jpg"],
           ["Villain", "Renaissance", ["Action", "Attack"], 5, ["Coffers"], [], "https://wiki.dominionstrategy.com/images/7/74/Villain.jpg"],
           ["Baron", "Intrigue", ["Action"], 4, [], ["Buy"], "https://wiki.dominionstrategy.com/images/7/73/Baron.jpg"],
           ["Bridge", "Intrigue", ["Action"], 4, [], ["Buy"], "https://wiki.dominionstrategy.com/images/3/39/Bridge.jpg"],
           ["Conspirator", "Intrigue", ["Action"], 4, [], [], "https://wiki.dominionstrategy.com/images/4/42/Conspirator.jpg"],
           ["Courtyard", "Intrigue", ["Action"], 2, [], [], "https://wiki.dominionstrategy.com/images/3/30/Courtyard.jpg"],
           ["Duke", "Intrigue", ["Victory"], 5, [], [], "https://wiki.dominionstrategy.com/images/1/10/Duke.jpg"],
           ["Harem", "Intrigue", ["Victory", "Treasure"], 6, [], [], "https://wiki.dominionstrategy.com/images/9/9d/Harem.jpg"],
           ["Ironworks", "Intrigue", ["Action"], 4, [], [], "https://wiki.dominionstrategy.com/images/7/76/Ironworks.jpg"],
           ["Masquerade", "Intrigue", ["Action"], 3, [], [], "https://wiki.dominionstrategy.com/images/0/0e/Masquerade.jpg"],
           ["Mining Village", "Intrigue", ["Action"], 4, ["Trash"], ["Plus Action"], "hhttps://wiki.dominionstrategy.com/images/7/7f/Mining_Village.jpg"],
           ["Minion", "Intrigue", ["Action", "Attack"], 5, [], [], "https://wiki.dominionstrategy.com/images/4/47/Minion.jpg"],
           ["Nobles", "Intrigue", ["Action", "Victory"], 6, [], ["Plus Action"], "https://wiki.dominionstrategy.com/images/b/b6/Nobles.jpg"],
           ["Pawn", "Intrigue", ["Action"], 2, [], [], "https://wiki.dominionstrategy.com/images/0/0f/Pawn.jpg"],
           ["Shanty Town", "Intrigue", ["Action"], 3, [], ["Plus Action"], "https://wiki.dominionstrategy.com/images/8/8e/Shanty_Town.jpg"],
           ["Steward", "Intrigue", ["Action"], 3, ["Trash"], [], "https://wiki.dominionstrategy.com/images/8/88/Steward.jpg"],
           ["Swindler", "Intrigue", ["Action", "Attack"], 3, ["Trash", "Curse"], [], "https://wiki.dominionstrategy.com/images/e/e7/Swindler.jpg"],
           ["Torturer", "Intrigue", ["Action", "Attack"], 5, ["Curse"], [], "https://wiki.dominionstrategy.com/images/a/a9/Torturer.jpg"],
           ["Trading Post", "Intrigue", ["Action"], 5, ["Trash"], [], "https://wiki.dominionstrategy.com/images/3/36/Trading_Post.jpg"],
           ["Upgrade", "Intrigue", ["Action"], 5, ["Trash"], [], "https://wiki.dominionstrategy.com/images/d/d3/Upgrade.jpg"],
           ["Wishing Well", "Intrigue", ["Action"], 3, [], [], "https://wiki.dominionstrategy.com/images/f/f7/Wishing_Well.jpg"],
           ["Coppersmith", "Intrigue", ["Action"], 4, [], [], "https://wiki.dominionstrategy.com/images/4/40/Coppersmith.jpg"],
           ["Great Hall", "Intrigue", ["Action", "Victory"], 3, [], [], "https://wiki.dominionstrategy.com/images/9/95/Great_Hall.jpg"],
           ["Saboteur", "Intrigue", ["Action", "Attack"], 5, ["Trash"], [], "https://wiki.dominionstrategy.com/images/6/60/Saboteur.jpg"],
           ["Scout", "Intrigue", ["Action"], 4, [], [], "https://wiki.dominionstrategy.com/images/4/46/Scout.jpg"],
           ["Secret Chamber", "Intrigue", ["Action", "Reaction"], 2, [], [], "https://wiki.dominionstrategy.com/images/b/b3/Secret_Chamber.jpg"],
           ["Tribute", "Intrigue", ["Action"], 5, [], ["Plus Action"], "https://wiki.dominionstrategy.com/images/0/00/Tribute.jpg"],
           ["Courtier", "Intrigue2", ["Action"], 5, [], [], "https://wiki.dominionstrategy.com/images/7/7c/Courtier.jpg"],
           ["Diplomat", "Intrigue2", ["Action", "Reaction"], 4, [], ["Plus Action", "Defense"], "https://wiki.dominionstrategy.com/images/8/85/Diplomat.jpg"],
           ["Lurker", "Intrigue2", ["Action"], 2, ["Trash"], [], "https://wiki.dominionstrategy.com/images/f/f7/Lurker.jpg"],
           ["Mill", "Intrigue2", ["Action", "Victory"], 4, [], [], "https://wiki.dominionstrategy.com/images/1/10/Mill.jpg"],
           ["Patrol", "Intrigue2", ["Action"], 5, [], [], "https://wiki.dominionstrategy.com/images/c/c8/Patrol.jpg"],
           ["Replace", "Intrigue2", ["Action", "Attack"], 5, ["Trash", "Curse"], [], "https://wiki.dominionstrategy.com/images/2/27/Replace.jpg"],
           ["Secret Passage", "Intrigue2", ["Action"], 4, [], [], "https://wiki.dominionstrategy.com/images/b/b4/Secret_Passage.jpg"],
           ["Berserker", "Hinterlands2", ["Action", "Attack"], 5, [], [], "https://wiki.dominionstrategy.com/images/c/cc/Berserker.jpg"],
           ["Cauldron", "Hinterlands2", ["Treasure", "Attack"], 5, ["Curse"], ["Buy"], "https://wiki.dominionstrategy.com/images/7/72/Cauldron.jpg"],
           ["Guard Dog", "Hinterlands2", ["Action", "Reaction"], 3, [], ["Defense"], "https://wiki.dominionstrategy.com/images/c/c7/Guard_Dog.jpg"],
           ["Nomads", "Hinterlands2", ["Action"], 4, [], ["Trash", "Buy"], "https://wiki.dominionstrategy.com/images/a/a0/Nomads.jpg"],
           ["Souk", "Hinterlands2", ["Action"], 5, ["Trash"], ["Buy"], "https://wiki.dominionstrategy.com/images/e/e1/Souk.jpg"],
           ["Trail", "Hinterlands2", ["Action", "Reaction"], 4, [], ["Trash"], "https://wiki.dominionstrategy.com/images/6/6b/Trail.jpg"],
           ["Weaver", "Hinterlands2", ["Action", "Reaction"], 4, [], [], "https://wiki.dominionstrategy.com/images/6/6c/Weaver.jpg"],
           ["Wheelwright", "Hinterlands2", ["Action"], 5, [], [], "https://wiki.dominionstrategy.com/images/d/d6/Wheelwright.jpg"],
           ["Witch's Hut", "Hinterlands2", ["Action", "Attack"], 5, ["Curse"], [], "https://wiki.dominionstrategy.com/images/b/bf/Witch%27s_Hut.jpg"],
           ["Carnival", "Cornucopia & Guilds2", ["Action"], 5, [], [], "https://wiki.dominionstrategy.com/images/3/39/Carnival.jpg"],
           ["Farmhands", "Cornucopia & Guilds2", ["Action"], 4, [], ["Plus Action"], "https://wiki.dominionstrategy.com/images/f/f0/Farmhands.jpg"],
           ["Farrier", "Cornucopia & Guilds2", ["Action"], 2, [], ["Buy", "Overpay"], "https://wiki.dominionstrategy.com/images/b/bd/Farrier.jpg"],
           ["Ferryman", "Cornucopia & Guilds2", ["Action"], 5, [], ["Setup"], "https://wiki.dominionstrategy.com/images/7/77/Ferryman.jpg"],
           ["Footpad", "Cornucopia & Guilds2", ["Action", "Attack"], 5, ["Coffers"], [], "https://wiki.dominionstrategy.com/images/e/e8/Footpad.jpg"],
           ["Infirmary", "Cornucopia & Guilds2", ["Action"], 3, ["Trash"], ["Overpay"], "https://wiki.dominionstrategy.com/images/a/ab/Infirmary.jpg"],
           ["Joust", "Cornucopia & Guilds2", ["Action"], 5, [], [], "https://wiki.dominionstrategy.com/images/b/b7/Joust.jpg"],
           ["Shop", "Cornucopia & Guilds2", ["Action"], 3, [], [], "https://wiki.dominionstrategy.com/images/3/3b/Shop.jpg"],
           ["Border Village", "Hinterlands", ["Action"], 6, [], ["Plus Action"], "https://wiki.dominionstrategy.com/images/d/dd/Border_Village.jpg"],
           ["Cartographer", "Hinterlands", ["Action"], 5, [], [], "https://wiki.dominionstrategy.com/images/d/d6/Cartographer.jpg"],
           ["Crossroads", "Hinterlands", ["Action"], 2, [], ["Plus Action"], "https://wiki.dominionstrategy.com/images/c/cd/Crossroads.jpg"],
           ["Develop", "Hinterlands", ["Action"], 3, ["Trash"], [], "https://wiki.dominionstrategy.com/images/f/f7/Develop.jpg"],
           ["Farmland", "Hinterlands", ["Victory"], 6, ["Trash"], [], "https://wiki.dominionstrategy.com/images/e/ea/Farmland.jpg"],
           ["Fool's Gold", "Hinterlands", ["Treasure", "Reaction"], 2, ["Trash"], [], "https://wiki.dominionstrategy.com/images/e/ed/Fool%27s_Gold.jpg"],
           ["Haggler", "Hinterlands", ["Action"], 5, [], [], "https://wiki.dominionstrategy.com/images/9/96/Haggler.jpg"],
           ["Highway", "Hinterlands", ["Action"], 5, [], [], "https://wiki.dominionstrategy.com/images/2/29/Highway.jpg"],
           ["Inn", "Hinterlands", ["Action"], 5, [], ["Plus Action"], "https://wiki.dominionstrategy.com/images/1/1f/Inn.jpg"],
           ["Jack Of All Trades", "Hinterlands", ["Action"], 4, ["Trash"], [], "https://wiki.dominionstrategy.com/images/8/82/Jack_of_All_Trades.jpg"],
           ["Margrave", "Hinterlands", ["Action", "Attack"], 5, [], ["Buy"], "https://wiki.dominionstrategy.com/images/0/06/Margrave.jpg"],
           ["Oasis", "Hinterlands", ["Action"], 3, [], [], "https://wiki.dominionstrategy.com/images/f/fc/Oasis.jpg"],
           ["Scheme", "Hinterlands", ["Action"], 3, [], [], "https://wiki.dominionstrategy.com/images/8/8d/Scheme.jpg"],
           ["Spice Merchant", "Hinterlands", ["Action"], 4, ["Trash"], ["Buy"], "https://wiki.dominionstrategy.com/images/e/e2/Spice_Merchant.jpg"],
           ["Stables", "Hinterlands", ["Action"], 5, [], [], "https://wiki.dominionstrategy.com/images/3/35/Stables.jpg"],
           ["Trader", "Hinterlands", ["Action", "Reaction"], 4, ["Trash"], ["Defense"], "https://wiki.dominionstrategy.com/images/1/12/Trader.jpg"],
           ["Tunnel", "Hinterlands", ["Victory", "Reaction"], 3, [], [], "https://wiki.dominionstrategy.com/images/c/c2/Tunnel.jpg"],
           ["Cache", "Hinterlands", ["Treasure"], 5, [], [], "https://wiki.dominionstrategy.com/images/1/14/CacheOld2.jpg"],
           ["Duchess", "Hinterlands", ["Action"], 2, [], [], "https://wiki.dominionstrategy.com/images/d/df/Duchess.jpg"],
           ["Embassy", "Hinterlands", ["Action"], 2, [], [], "https://wiki.dominionstrategy.com/images/6/62/EmbassyOld2.jpg"],
           ["Ill-Gotten Gains", "Hinterlands", ["Treasure"], 5, ["Curse"], [], "https://wiki.dominionstrategy.com/images/9/91/Ill-Gotten_Gains.jpg"],
           ["Mandarin", "Hinterlands", ["Action"], 5, [], ["Plus Action"], "https://wiki.dominionstrategy.com/images/a/aa/MandarinOld.jpg"],
           ["Noble Brigand", "Hinterlands", ["Action", "Attack"], 4, ["Trash"], [], "https://wiki.dominionstrategy.com/images/6/63/Noble_Brigand.jpg"],
           ["Nomad Camp", "Hinterlands", ["Action"], 4, [], ["Buy"], "https://wiki.dominionstrategy.com/images/6/68/Nomad_CampOld.jpg"],
           ["Oracle", "Hinterlands", ["Action", "Attack"], 3, [], [], "https://wiki.dominionstrategy.com/images/9/97/Oracle.jpg"],
           ["Silk Road", "Hinterlands", ["Victory"], 4, [], [], "https://wiki.dominionstrategy.com/images/f/f6/Silk_Road.jpg"],
           ["Fairgrounds", "Cornucopia", ["Victory"], 6, [], [], "https://wiki.dominionstrategy.com/images/7/7e/Fairgrounds.jpg"],
           ["Farming Village", "Cornucopia", ["Action"], 4, [], ["Plus Action"], "https://wiki.dominionstrategy.com/images/5/51/Farming_Village.jpg"],
           ["Fortune Teller", "Cornucopia", ["Action", "Attack"], 3, [], [], "https://wiki.dominionstrategy.com/images/5/55/Fortune_Teller.jpg"],
           ["Hamlet", "Cornucopia", ["Action"], 2, [], [], "https://wiki.dominionstrategy.com/images/d/df/Hamlet.jpg"],
           ["Harvest", "Cornucopia", ["Action"], 5, [], [], "https://wiki.dominionstrategy.com/images/1/1c/Harvest.jpg"],
           ["Horn of Plenty", "Cornucopia", ["Treasure"], 5, ["Trash"], [], "https://wiki.dominionstrategy.com/images/2/20/Horn_of_Plenty.jpg"],
           ["Horse Traders", "Cornucopia", ["Action", "Reaction"], 3, [], ["Defense", "Buy"], "https://wiki.dominionstrategy.com/images/c/c8/Horse_Traders.jpg"],
           ["Hunting Party", "Cornucopia", ["Action"], 5, [], [], "https://wiki.dominionstrategy.com/images/a/ab/Hunting_Party.jpg"],
           ["Jester", "Cornucopia", ["Action", "Attack"], 5, ["Curse"], [], "https://wiki.dominionstrategy.com/images/1/1b/Jester.jpg"],
           ["Menagerie", "Cornucopia", ["Action"], 3, [], [], "https://wiki.dominionstrategy.com/images/7/71/Menagerie.jpg"],
           ["Remake", "Cornucopia", ["Action"], 4, ["Trash"], [], "https://wiki.dominionstrategy.com/images/2/2b/Remake.jpg"],
           ["Tournament", "Cornucopia", ["Action"], 4, [], [], "https://wiki.dominionstrategy.com/images/c/c4/Tournament.jpg"],
           ["Young Witch", "Cornucopia", ["Action", "Attack"], 4, ["Curse"], ["Setup"], "https://wiki.dominionstrategy.com/images/9/9e/Young_Witch.jpg"],
           ["Advisor", "Guilds", ["Action"], 4, [], [], "https://wiki.dominionstrategy.com/images/5/5e/Advisor.jpg"],
           ["Baker", "Guilds", ["Action"], 5, ["Coffers"], [], "https://wiki.dominionstrategy.com/images/b/b9/Baker.jpg"],
           ["Butcher", "Guilds", ["Action"], 5, ["Coffers", "Trash"], [], "https://wiki.dominionstrategy.com/images/e/ed/Butcher.jpg"],
           ["Candlestick Maker", "Guilds", ["Action"], 2, ["Coffers"], ["Buy"], "https://wiki.dominionstrategy.com/images/2/2c/Candlestick_Maker.jpg"],
           ["Doctor", "Guilds", ["Action"], 3, ["Trash"], [], "https://wiki.dominionstrategy.com/images/f/ff/DoctorDigital.jpg"],
           ["Herald", "Guilds", ["Action"], 4, [], [], "https://wiki.dominionstrategy.com/images/c/c1/Herald.jpg"],
           ["Journeyman", "Guilds", ["Action"], 5, [], [], "https://wiki.dominionstrategy.com/images/8/82/Journeyman.jpg"],
           ["Masterpiece", "Guilds", ["Treasure"], 3, [], [], "https://wiki.dominionstrategy.com/images/e/e2/MasterpieceDigital.jpg"],
           ["Merchant Guild", "Guilds", ["Action"], 5, ["Coffers"], ["Buy"], "https://wiki.dominionstrategy.com/images/a/af/Merchant_Guild.jpg"],
           ["Plaza", "Guilds", ["Action"], 4, ["Coffers"], [], "https://wiki.dominionstrategy.com/images/f/fc/Plaza.jpg"],
           ["Soothsayer", "Guilds", ["Action", "Attack"], 5, ["Curse"], [], "https://wiki.dominionstrategy.com/images/0/01/Soothsayer.jpg"],
           ["Stonemason", "Guilds", ["Action"], 2, ["Trash"], [], "https://wiki.dominionstrategy.com/images/d/d2/Stonemason.jpg"],
           ["Taxman", "Guilds", ["Action", "Attack"], 4, ["Trash"], [], "https://wiki.dominionstrategy.com/images/e/e0/Taxman.jpg"]
           ]

Events = [["Alms", "Adventures", ["Event"], 0, [], [], "https://wiki.dominionstrategy.com/images/a/ac/Alms.jpg"],
          ["Ball", "Adventures", ["Event"], 5, ["Minus Coin Token"], [], "https://wiki.dominionstrategy.com/images/d/df/Ball.jpg"],
          ["Bonfire", "Adventures", ["Event"], 3, ["Trash"], [], "https://wiki.dominionstrategy.com/images/9/90/Bonfire.jpg"],
          ["Borrow", "Adventures", ["Event"], 0, ["Minus Card Token"], [], "https://wiki.dominionstrategy.com/images/8/88/Borrow.jpg"],
          ["Expedition", "Adventures", ["Event"], 3, [], [], "https://wiki.dominionstrategy.com/images/e/e3/Expedition.jpg"],
          ["Ferry", "Adventures", ["Event"], 3, ["Minus 2 Cost Token"], [], "https://wiki.dominionstrategy.com/images/d/d9/Ferry.jpg"],
          ["Inheritance", "Adventures", ["Event"], 7, ["Estate Token"], [], "https://wiki.dominionstrategy.com/images/0/02/Inheritance.jpg"],
          ["Lost Arts", "Adventures", ["Event"], 6, ["Plus Action Token"], [], "https://wiki.dominionstrategy.com/images/4/4b/Lost_Arts.jpg"],
          ["Mission", "Adventures", ["Event"], 4, [], [], "https://wiki.dominionstrategy.com/images/3/34/Mission.jpg"],
          ["Pathfinding", "Adventures", ["Event"], 8, ["Plus Card Token"], [], "https://wiki.dominionstrategy.com/images/2/28/Pathfinding.jpg"],
          ["Pilgrimage", "Adventures", ["Event"], 4, ["Journey Token"], [], "https://wiki.dominionstrategy.com/images/e/ee/Pilgrimage.jpg"],
          ["Plan", "Adventures", ["Event"], 3, ["Trash", "Trash Token"], [], "https://wiki.dominionstrategy.com/images/2/2c/Plan.jpg"],
          ["Quest", "Adventures", ["Event"], 0, ["Curse"], [], "https://wiki.dominionstrategy.com/images/3/36/Quest.jpg"],
          ["Raid", "Adventures", ["Event"], 5, ["Minus Card Token"], [], "https://wiki.dominionstrategy.com/images/8/89/Raid.jpg"],
          ["Save", "Adventures", ["Event"], 1, [], [], "https://wiki.dominionstrategy.com/images/2/2e/Save.jpg"],
          ["Scouting Party", "Adventures", ["Event"], 2, [], [], "https://wiki.dominionstrategy.com/images/b/b2/Scouting_Party.jpg"],
          ["Seaway", "Adventures", ["Event"], 5, ["Plus Buy Token"], [], "https://wiki.dominionstrategy.com/images/d/df/Seaway.jpg"],
          ["Trade", "Adventures", ["Event"], 5, ["Trash"], [], "https://wiki.dominionstrategy.com/images/9/9d/Trade.jpg"],
          ["Training", "Adventures", ["Event"], 6, ["Plus Coin Token"], [], "https://wiki.dominionstrategy.com/images/9/99/Training.jpg"],
          ["Travelling Fair", "Adventures", ["Event"], 2, [], [], "https://wiki.dominionstrategy.com/images/b/be/Travelling_Fair.jpg"],
          ["Advance", "Empires", ["Event"], 0, ["Trash"], [], "https://wiki.dominionstrategy.com/images/3/37/Advance.jpg"],
          ["Annex", "Empires", ["Event"], -8, [], [], "https://wiki.dominionstrategy.com/images/b/be/Annex.jpg"],
          ["Banquet", "Empires", ["Event"], 3, [], [], "https://wiki.dominionstrategy.com/images/e/e4/Banquet.jpg"],
          ["Conquest", "Empires", ["Event"], 6, ["Victory Token"], [], "https://wiki.dominionstrategy.com/images/0/08/Conquest.jpg"],
          ["Delve", "Empires", ["Event"], 2, [], [], "https://wiki.dominionstrategy.com/images/9/9d/Delve.jpg"],
          ["Dominate", "Empires", ["Event"], 14, ["Victory Token"], [], "https://wiki.dominionstrategy.com/images/c/c9/Dominate.jpg"],
          ["Donate", "Empires", ["Event"], -8, ["Trash"], [], "https://wiki.dominionstrategy.com/images/4/42/Donate.jpg"],
          ["Ritual", "Empires", ["Event"], 4, ["Trash", "Curse", "Victory Token"], [], "https://wiki.dominionstrategy.com/images/d/d1/Ritual.jpg"],
          ["Salt the Earth", "Empires", ["Event"], 4, ["Victory Token", "Trash"], [], "https://wiki.dominionstrategy.com/images/6/66/Salt_the_Earth.jpg"],
          ["Tax", "Empires", ["Event"], 2, ["Debt"], [], "https://wiki.dominionstrategy.com/images/9/9d/Tax.jpg"],
          ["Triumph", "Empires", ["Event"], -5, ["Victory Token"], [], "https://wiki.dominionstrategy.com/images/c/c9/Triumph.jpg"],
          ["Wedding", "Empires", ["Event"], 4.3, ["Victory Token"], [], "https://wiki.dominionstrategy.com/images/b/b6/Wedding.jpg"],
          ["Windfall", "Empires", ["Event"], 5, [], [], "https://wiki.dominionstrategy.com/images/f/f8/Windfall.jpg"],
          ["Avoid", "Plunder", ["Event"], 2, [], [], "https://wiki.dominionstrategy.com/images/2/2e/Avoid.jpg"],
          ["Bury", "Plunder", ["Event"], 1, [], [], "https://wiki.dominionstrategy.com/images/0/04/Bury.jpg"],
          ["Deliver", "Plunder", ["Event"], 2, [], [], "https://wiki.dominionstrategy.com/images/7/7e/Deliver.jpg"],
          ["Foray", "Plunder", ["Event"], 3, ["Loot"], [], "https://wiki.dominionstrategy.com/images/7/70/Foray.jpg"],
          ["Invasion", "Plunder", ["Event"], 10, ["Loot"], [], "https://wiki.dominionstrategy.com/images/8/84/Invasion.jpg"],
          ["Journey", "Plunder", ["Event"], 4, [], [], "https://wiki.dominionstrategy.com/images/3/31/Journey.jpg"],
          ["Launch", "Plunder", ["Event"], 3, [], [], "https://wiki.dominionstrategy.com/images/c/c1/Launch.jpg"],
          ["Looting", "Plunder", ["Event"], 6, ["Loot"], [], "https://wiki.dominionstrategy.com/images/f/f3/Looting.jpg"],
          ["Maelstorm", "Plunder", ["Event"], 4, ["Trash"], [], "https://wiki.dominionstrategy.com/images/d/dd/Maelstrom.jpg"],
          ["Mirror", "Plunder", ["Event"], 3, [], [], "https://wiki.dominionstrategy.com/images/5/52/Mirror.jpg"],
          ["Peril", "Plunder", ["Event"], 2, ["Trash", "Loot"], [], "https://wiki.dominionstrategy.com/images/b/b5/Peril.jpg"],
          ["Prepare", "Plunder", ["Event"], 3, [], [], "https://wiki.dominionstrategy.com/images/1/19/Prepare.jpg"],
          ["Prosper", "Plunder", ["Event"], 10, ["Loot"], [], "https://wiki.dominionstrategy.com/images/f/ff/Prosper.jpg"],
          ["Rush", "Plunder", ["Event"], 2, [], [], "https://wiki.dominionstrategy.com/images/f/fb/Rush.jpg"],
          ["Scrounge", "Plunder", ["Event"], 3, ["Trash"], [], "https://wiki.dominionstrategy.com/images/8/8e/Scrounge.jpg"],
          ["Amass", "Rising Sun", ["Event"], 2, [], [], "https://wiki.dominionstrategy.com/images/6/63/Amass.jpg"],
          ["Ascetism", "Rising Sun", ["Event"], 2, [], [], "https://wiki.dominionstrategy.com/images/0/00/Asceticism.jpg"],
          ["Continue", "Rising Sun", ["Event"], -8, [], [], "https://wiki.dominionstrategy.com/images/d/dc/Continue.jpg"],
          ["Credit", "Rising Sun", ["Event"], 2, ["Debt"], [], "https://wiki.dominionstrategy.com/images/7/72/Credit.jpg"],
          ["Foresight", "Rising Sun", ["Event"], 2, [], [], "https://wiki.dominionstrategy.com/images/f/fd/Foresight.jpg"],
          ["Gather", "Rising Sun", ["Event"], 7, [], [], "https://wiki.dominionstrategy.com/images/d/da/Gather.jpg"],
          ["Kintsugi", "Rising Sun", ["Event"], 3, ["Trash"], [], "https://wiki.dominionstrategy.com/images/a/a0/Kintsugi.jpg"],
          ["Practice", "Rising Sun", ["Event"], 3, [], [], "https://wiki.dominionstrategy.com/images/d/df/Practice.jpg"],
          ["Receive Tribute", "Rising Sun", ["Event"], 5, [], [], "https://wiki.dominionstrategy.com/images/c/ca/Receive_Tribute.jpg"],
          ["Sea Trade", "Rising Sun", ["Event"], 4, ["Trash"], [], "https://wiki.dominionstrategy.com/images/2/26/Sea_Trade.jpg"],
          ["Alliance", "Menagerie", ["Event"], 10, [], [], "https://wiki.dominionstrategy.com/images/7/79/Alliance.jpg"],
          ["Banish", "Menagerie", ["Event"], 4, ["Exile"], [], "https://wiki.dominionstrategy.com/images/9/91/Banish.jpg"],
          ["Bargain", "Menagerie", ["Event"], 4, ["Horse"], [], "https://wiki.dominionstrategy.com/images/f/fb/Bargain.jpg"],
          ["Commerce", "Menagerie", ["Event"], 5, [], [], "https://wiki.dominionstrategy.com/images/4/4d/Commerce.jpg"],
          ["Delay", "Menagerie", ["Event"], 0, [], [], "https://wiki.dominionstrategy.com/images/1/16/Delay.jpg"],
          ["Demand", "Menagerie", ["Event"], 5, ["Horse"], [], "https://wiki.dominionstrategy.com/images/b/b7/Demand.jpg"],
          ["Desperation", "Menagerie", ["Event"], 0, ["Curse"], [], "https://wiki.dominionstrategy.com/images/4/45/Desperation.jpg"],
          ["Enclave", "Menagerie", ["Event"], 8, ["Exile"], [], "https://wiki.dominionstrategy.com/images/c/c3/Enclave.jpg"],
          ["Enhance", "Menagerie", ["Event"], 3, ["Trash"], [], "https://wiki.dominionstrategy.com/images/7/7b/Enhance.jpg"],
          ["Gamble", "Menagerie", ["Event"], 2, [], [], "https://wiki.dominionstrategy.com/images/e/ec/Gamble.jpg"],
          ["Invest", "Menagerie", ["Event"], 4, ["Exile"], [], "https://wiki.dominionstrategy.com/images/e/e3/Invest.jpg"],
          ["March", "Menagerie", ["Event"], 3, [], [], "https://wiki.dominionstrategy.com/images/c/cf/March.jpg"],
          ["Populate", "Menagerie", ["Event"], 10, [], [], "https://wiki.dominionstrategy.com/images/6/6a/Populate.jpg"],
          ["Pursue", "Menagerie", ["Event"], 2, [], [], "https://wiki.dominionstrategy.com/images/9/9f/Pursue.jpg"],
          ["Reap", "Menagerie", ["Event"], 7, [], [], "https://wiki.dominionstrategy.com/images/9/9f/Reap.jpg"],
          ["Ride", "Menagerie", ["Event"], 2, ["Horse"], [], "https://wiki.dominionstrategy.com/images/b/bb/Ride.jpg"],
          ["Seize the Day", "Menagerie", ["Event"], 4, [], [], "https://wiki.dominionstrategy.com/images/c/cb/Seize_the_Day.jpg"],
          ["Stampede", "Menagerie", ["Event"], 5, ["Horse"], [], "https://wiki.dominionstrategy.com/images/d/d9/Stampede.jpg"],
          ["Toil", "Menagerie", ["Event"], 2, [], [], "https://wiki.dominionstrategy.com/images/e/e4/Toil.jpg"],
          ["Transport", "Menagerie", ["Event"], 3, ["Exile"], [], "https://wiki.dominionstrategy.com/images/7/76/Transport.jpg"],
          ["Summon", "Promo", ["Event"], 5, [], [], "https://wiki.dominionstrategy.com/images/e/ee/Summon.jpg"]
          ]

Landmarks = [["Aqueduct", "Empires", ["Landmark"], 0, ["Victory Tokens"], [], "https://wiki.dominionstrategy.com/images/3/3f/Aqueduct.jpg"],
             ["Arena", "Empires", ["Landmark"], 0, ["Victory Tokens"], [], "https://wiki.dominionstrategy.com/images/3/36/Arena.jpg"],
             ["Bandit Fort", "Empires", ["Landmark"], 0, [], [], "https://wiki.dominionstrategy.com/images/4/42/Bandit_Fort.jpg"],
             ["Basilica", "Empires", ["Landmark"], 0, ["Victory Tokens"], [], "https://wiki.dominionstrategy.com/images/5/54/Basilica.jpg"],
             ["Baths", "Empires", ["Landmark"], 0, ["Victory Tokens"], [], "https://wiki.dominionstrategy.com/images/a/a9/Baths.jpg"],
             ["Battlefield", "Empires", ["Landmark"], 0, ["Victory Tokens"], [], "https://wiki.dominionstrategy.com/images/b/b0/Battlefield.jpg"],
             ["Colonnade", "Empires", ["Landmark"], 0, ["Victory Tokens"], [], "https://wiki.dominionstrategy.com/images/e/e3/Colonnade.jpg"],
             ["Defiled Shrine", "Empires", ["Landmark"], 0, ["Victory Tokens", "Curse"], [], "https://wiki.dominionstrategy.com/images/d/dd/Defiled_Shrine.jpg"],
             ["Fountain", "Empires", ["Landmark"], 0, [], [], "https://wiki.dominionstrategy.com/images/e/ee/Fountain.jpg"],
             ["Keep", "Empires", ["Landmark"], 0, [], [], "https://wiki.dominionstrategy.com/images/4/4b/Keep.jpg"],
             ["Labyrinth", "Empires", ["Landmark"], 0, ["Victory Tokens"], [], "https://wiki.dominionstrategy.com/images/c/c0/Labyrinth.jpg"],
             ["Mountain Pass", "Empires", ["Landmark"], 0, ["Victory Tokens", "Debt"], [], "https://wiki.dominionstrategy.com/images/d/d5/Mountain_Pass.jpg"],
             ["Museum", "Empires", ["Landmark"], 0, [], [], "https://wiki.dominionstrategy.com/images/b/b2/Museum.jpg"],
             ["Obelisk", "Empires", ["Landmark"], 0, [], [], "https://wiki.dominionstrategy.com/images/c/c6/Obelisk.jpg"],
             ["Orchard", "Empires", ["Landmark"], 0, [], [], "https://wiki.dominionstrategy.com/images/8/80/Orchard.jpg"],
             ["Palace", "Empires", ["Landmark"], 0, [], [], "https://wiki.dominionstrategy.com/images/c/c4/Palace.jpg"],
             ["Tomb", "Empires", ["Landmark"], 0, ["Victory Tokens"], ["Trash"], "https://wiki.dominionstrategy.com/images/7/71/Tomb.jpg"],
             ["Tower", "Empires", ["Landmark"], 0, [], [], "https://wiki.dominionstrategy.com/images/2/29/Tower.jpg"],
             ["Triumphal Arch", "Empires", ["Landmark"], 0, [], [], "https://wiki.dominionstrategy.com/images/7/7a/Triumphal_Arch.jpg"],
             ["Wall", "Empires", ["Landmark"], 0, [], [], "https://wiki.dominionstrategy.com/images/6/67/Wall.jpg"],
             ["Wolf Den", "Empires", ["Landmark"], 0, [], [], "https://wiki.dominionstrategy.com/images/c/ca/Wolf_Den.jpg"]
             ]

Allies = [["Architects Guild", "Allies", ["Ally"], 0, ["Coin Token"], [], "https://wiki.dominionstrategy.com/images/0/05/Architects%27_Guild.jpg"],
          ["Band of Nomads", "Allies", ["Ally"], 0, ["Coin Token"], ["Buy"], "https://wiki.dominionstrategy.com/images/1/1b/Band_of_Nomads.jpg"],
          ["Cave Dwellers", "Allies", ["Ally"], 0, ["Coin Token"], [], "https://wiki.dominionstrategy.com/images/e/ec/Cave_Dwellers.jpg"],
          ["Circle of Witches", "Allies", ["Ally"], 0, ["Coin Token", "Curse"], [], "https://wiki.dominionstrategy.com/images/5/58/Circle_of_Witches.jpg"],
          ["City-State", "Allies", ["Ally"], 0, ["Coin Token"], [], "https://wiki.dominionstrategy.com/images/a/ab/City-state.jpg"],
          ["Coastal Haven", "Allies", ["Ally"], 0, ["Coin Token"], [], "https://wiki.dominionstrategy.com/images/0/04/Coastal_Haven.jpg"],
          ["Crafters Guild", "Allies", ["Ally"], 0, ["Coin Token"], [], "https://wiki.dominionstrategy.com/images/0/0d/Crafters%27_Guild.jpg"],
          ["Desert Guides", "Allies", ["Ally"], 0, ["Coin Token"], [], "https://wiki.dominionstrategy.com/images/f/f7/Desert_Guides.jpg"],
          ["Family of Inventors", "Allies", ["Ally"], 0, ["Coin Token"], [], "https://wiki.dominionstrategy.com/images/d/d2/Family_of_Inventors.jpg"],
          ["Fellowship of Scribe", "Allies", ["Ally"], 0, ["Coin Token"], [], "https://wiki.dominionstrategy.com/images/9/9c/Fellowship_of_Scribes.jpg"],
          ["Forest Dwellers", "Allies", ["Ally"], 0, ["Coin Token"], [], "https://wiki.dominionstrategy.com/images/7/7d/Forest_Dwellers.jpg"],
          ["Gang of Pickpockets", "Allies", ["Ally"], 0, ["Coin Token"], [], "https://wiki.dominionstrategy.com/images/7/79/Gang_of_Pickpockets.jpg"],
          ["Island Folk", "Allies", ["Ally"], 0, ["Coin Token"], [], "https://wiki.dominionstrategy.com/images/9/9d/Island_Folk.jpg"],
          ["League of Bankers", "Allies", ["Ally"], 0, ["Coin Token"], [], "https://wiki.dominionstrategy.com/images/0/03/League_of_Bankers.jpg"],
          ["League of Shopkeepers", "Allies", ["Ally"], 0, ["Coin Token"], ["Buy"], "https://wiki.dominionstrategy.com/images/5/50/League_of_Shopkeepers.jpg"],
          ["Market Towns", "Allies", ["Ally"], 0, ["Coin Token"], [], "https://wiki.dominionstrategy.com/images/f/f2/Market_Towns.jpg"],
          ["Mountain Folk", "Allies", ["Ally"], 0, ["Coin Token"], [], "https://wiki.dominionstrategy.com/images/b/b8/Mountain_Folk.jpg"],
          ["Order of Astrologers", "Allies", ["Ally"], 0, ["Coin Token"], [], "https://wiki.dominionstrategy.com/images/6/60/Order_of_Astrologers.jpg"],
          ["Order of Masons", "Allies", ["Ally"], 0, ["Coin Token"], [], "https://wiki.dominionstrategy.com/images/1/1b/Order_of_Masons.jpg"],
          ["Peaceful Cult", "Allies", ["Ally"], 0, ["Coin Token"], ["Trash"], "https://wiki.dominionstrategy.com/images/b/b9/Peaceful_Cult.jpg"],
          ["Plateau Shepherds", "Allies", ["Ally"], 0, ["Coin Token"], [], "https://wiki.dominionstrategy.com/images/a/a4/Plateau_Shepherds.jpg"],
          ["Trappers Lodge", "Allies", ["Ally"], 0, ["Coin Token"], [], "https://wiki.dominionstrategy.com/images/5/5b/Trappers%27_Lodge.jpg"],
          ["Woodworkers Guild", "Allies", ["Ally"], 0, ["Coin Token"], [], "https://wiki.dominionstrategy.com/images/e/e6/Woodworkers%27_Guild.jpg"]
          ]

Traits = [["Cheap", "Plunder", ["Trait"], 0, [], [], "https://wiki.dominionstrategy.com/images/3/3d/Cheap.jpg"],
          ["Cursed", "Plunder", ["Trait"], 0, ["Loot", "Curse"], [], "https://wiki.dominionstrategy.com/images/a/af/Cursed.jpg"],
          ["Fated", "Plunder", ["Trait"], 0, [], [], "https://wiki.dominionstrategy.com/images/e/e6/Fated.jpg"],
          ["Fawning", "Plunder", ["Trait"], 0, [], [], "https://wiki.dominionstrategy.com/images/6/63/Fawning.jpg"],
          ["Friendly", "Plunder", ["Trait"], 0, [], [], "https://wiki.dominionstrategy.com/images/8/81/Friendly.jpg"],
          ["Hasty", "Plunder", ["Trait"], 0, [], [], "https://wiki.dominionstrategy.com/images/1/1b/Hasty.jpg"],
          ["Inherited", "Plunder", ["Trait"], 0, [], [], "https://wiki.dominionstrategy.com/images/0/01/Inherited.jpg"],
          ["Inspiring", "Plunder", ["Trait"], 0, [], [], "https://wiki.dominionstrategy.com/images/b/b3/Inspiring.jpg"],
          ["Nearby", "Plunder", ["Trait"], 0, [], [], "https://wiki.dominionstrategy.com/images/6/67/Nearby.jpg"],
          ["Patient", "Plunder", ["Trait"], 0, [], [], "https://wiki.dominionstrategy.com/images/3/36/Patient.jpg"],
          ["Pious", "Plunder", ["Trait"], 0, ["Trash"], [], "https://wiki.dominionstrategy.com/images/f/ff/Pious.jpg"],
          ["Reckless", "Plunder", ["Trait"], 0, [], [], "https://wiki.dominionstrategy.com/images/0/0f/Reckless.jpg"],
          ["Rich", "Plunder", ["Trait"], 0, [], [], "https://wiki.dominionstrategy.com/images/a/a7/Rich.jpg"],
          ["Shy", "Plunder", ["Trait"], 0, [], [], "https://wiki.dominionstrategy.com/images/a/a5/Shy.jpg"],
          ["Tireless", "Plunder", ["Trait"], 0, [], [], "https://wiki.dominionstrategy.com/images/0/08/Tireless.jpg"]
          ]

Prophecies = [["Approaching Army", "Rising Sun", ["Prophecy"], 0, [], [], "https://wiki.dominionstrategy.com/images/2/22/Approaching_Army.jpg"],
              ["Biding Time", "Rising Sun", ["Prophecy"], 0, [], [], "https://wiki.dominionstrategy.com/images/1/1d/Biding_Time.jpg"],
              ["Bureaucracy", "Rising Sun", ["Prophecy"], 0, [], [], "https://wiki.dominionstrategy.com/images/6/60/Bureaucracy.jpg"],
              ["Divine Wind", "Rising Sun", ["Prophecy"], 0, [], [], "https://wiki.dominionstrategy.com/images/c/c7/Divine_Wind.jpg"],
              ["Enlightenment", "Rising Sun", ["Prophecy"], 0, [], [], "https://wiki.dominionstrategy.com/images/3/3b/Enlightenment.jpg"],
              ["Flourishing Trade", "Rising Sun", ["Prophecy"], 0, [], [], "https://wiki.dominionstrategy.com/images/c/cb/Flourishing_Trade.jpg"],
              ["Good Harvest", "Rising Sun", ["Prophecy"], 0, [], [], "https://wiki.dominionstrategy.com/images/f/fb/Good_Harvest.jpg"],
              ["Great Leader", "Rising Sun", ["Prophecy"], 0, [], [], "https://wiki.dominionstrategy.com/images/5/54/Great_Leader.jpg"],
              ["Growth", "Rising Sun", ["Prophecy"], 0, [], [], "https://wiki.dominionstrategy.com/images/0/0b/Growth.jpg"],
              ["Harsh Winter", "Rising Sun", ["Prophecy"], 0, ["Debt"], [], "https://wiki.dominionstrategy.com/images/4/4f/Harsh_Winter.jpg"],
              ["Kind Emperor", "Rising Sun", ["Prophecy"], 0, [], [], "https://wiki.dominionstrategy.com/images/5/5d/Kind_Emperor.jpg"],
              ["Panic", "Rising Sun", ["Prophecy"], 0, [], [], "https://wiki.dominionstrategy.com/images/f/f7/Panic.jpg"],
              ["Progress", "Rising Sun", ["Prophecy"], 0, [], [], "https://wiki.dominionstrategy.com/images/b/bb/Progress.jpg"],
              ["Rapid Expansion", "Rising Sun", ["Prophecy"], 0, [], [], "https://wiki.dominionstrategy.com/images/4/45/Rapid_Expansion.jpg"],
              ["Sickness", "Rising Sun", ["Prophecy"], 0, ["Curse"], [], "https://wiki.dominionstrategy.com/images/0/04/Sickness.jpg"]
              ]

Ways = [["Way of the Butterfly", "Menagerie", ["Way"], 0, [], [], "https://wiki.dominionstrategy.com/images/c/cb/Way_of_the_Butterfly.jpg"],
              ["Way of the Camel", "Menagerie", ["Way"], 0, ["Exile"], [], "https://wiki.dominionstrategy.com/images/8/8c/Way_of_the_Camel.jpg"],
              ["Way of the Chameleon", "Menagerie", ["Way"], 0, [], [], "https://wiki.dominionstrategy.com/images/3/3c/Way_of_the_Chameleon.jpg"],
              ["Way of the Frog", "Menagerie", ["Way"], 0, [], [], "https://wiki.dominionstrategy.com/images/4/4c/Way_of_the_Frog.jpg"],
              ["Way of the Goat", "Menagerie", ["Way"], 0, ["Trash"], [], "https://wiki.dominionstrategy.com/images/5/5a/Way_of_the_Goat.jpg"],
              ["Way of the Horse", "Menagerie", ["Way"], 0, [], [], "https://wiki.dominionstrategy.com/images/1/13/Way_of_the_Horse.jpg"],
              ["Way of the Mole", "Menagerie", ["Way"], 0, [], [], "https://wiki.dominionstrategy.com/images/d/d9/Way_of_the_Mole.jpg"],
              ["Way of the Monkey", "Menagerie", ["Way"], 0, [], [], "https://wiki.dominionstrategy.com/images/1/13/Way_of_the_Monkey.jpg"],
              ["Way of the Mouse", "Menagerie", ["Way"], 0, [], [], "https://wiki.dominionstrategy.com/images/2/29/Way_of_the_Mouse.jpg"],
              ["Way of the Mule", "Menagerie", ["Way"], 0, [], [], "https://wiki.dominionstrategy.com/images/b/bf/Way_of_the_Mule.jpg"],
              ["Way of the Otter", "Menagerie", ["Way"], 0, [], [], "https://wiki.dominionstrategy.com/images/8/86/Way_of_the_Otter.jpg"],
              ["Way of the Owl", "Menagerie", ["Way"], 0, [], [], "https://wiki.dominionstrategy.com/images/2/2f/Way_of_the_Owl.jpg"],
              ["Way of the Ox", "Menagerie", ["Way"], 0, [], [], "https://wiki.dominionstrategy.com/images/a/a4/Way_of_the_Ox.jpg"],
              ["Way of the Pig", "Menagerie", ["Way"], 0, [], [], "https://wiki.dominionstrategy.com/images/b/bf/Way_of_the_Pig.jpg"],
              ["Way of the Rat", "Menagerie", ["Way"], 0, [], [], "https://wiki.dominionstrategy.com/images/9/92/Way_of_the_Rat.jpg"],
              ["Way of the Seal", "Menagerie", ["Way"], 0, [], [], "https://wiki.dominionstrategy.com/images/b/b3/Way_of_the_Seal.jpg"],
              ["Way of the Sheep", "Menagerie", ["Way"], 0, [], [], "https://wiki.dominionstrategy.com/images/3/3c/Way_of_the_Sheep.jpg"],
              ["Way of the Squirrel", "Menagerie", ["Way"], 0, [], [], "https://wiki.dominionstrategy.com/images/8/82/Way_of_the_Squirrel.jpg"],
              ["Way of the Turtle", "Menagerie", ["Way"], 0, [], [], "https://wiki.dominionstrategy.com/images/d/d1/Way_of_the_Turtle.jpg"],
              ["Way of the Worm", "Menagerie", ["Way"], 0, ["Exile"], [], "https://wiki.dominionstrategy.com/images/e/ec/Way_of_the_Worm.jpg"]
              ]


Projects = [["Academy", "Renaissance", ["Project"], 5, ["Villager"], [], "https://wiki.dominionstrategy.com/images/d/d9/Academy.jpg"],
            ["Barracks", "Renaissance", ["Project"], 6, [], [], "https://wiki.dominionstrategy.com/images/8/8d/Barracks.jpg"],
            ["Canal", "Renaissance", ["Project"], 7, [], [], "https://wiki.dominionstrategy.com/images/0/09/Canal.jpg"],
            ["Capitalism", "Renaissance", ["Project"], 5, [], [], "https://wiki.dominionstrategy.com/images/3/3d/Capitalism.jpg"],
            ["Cathedral", "Renaissance", ["Project"], 3, ["Trash"], [], "https://wiki.dominionstrategy.com/images/c/c5/Cathedral.jpg"],
            ["Citadel", "Renaissance", ["Project"], 8, [], [], "https://wiki.dominionstrategy.com/images/a/a2/Citadel.jpg"],
            ["City Gate", "Renaissance", ["Project"], 3, [], [], "https://wiki.dominionstrategy.com/images/1/11/City_Gate.jpg"],
            ["Crop Rotation", "Renaissance", ["Project"], 6, [], [], "https://wiki.dominionstrategy.com/images/1/15/Crop_Rotation.jpg"],
            ["Exploration", "Renaissance", ["Project"], 4, ["Villager", "Coffers"], [], "https://wiki.dominionstrategy.com/images/8/8f/Exploration.jpg"],
            ["Fair", "Renaissance", ["Project"], 4, [], ["Plus Buy"], "https://wiki.dominionstrategy.com/images/7/77/Fair.jpg"],
            ["Fleet", "Renaissance", ["Project"], 5, [], [], "https://wiki.dominionstrategy.com/images/2/29/Fleet.jpg"],
            ["Guildhall", "Renaissance", ["Project"], 5, ["Coffers"], [], "https://wiki.dominionstrategy.com/images/7/71/Guildhall.jpg"],
            ["Innovation", "Renaissance", ["Project"], 6, [], [], "https://wiki.dominionstrategy.com/images/f/f3/Innovation.jpg"],
            ["Pageant", "Renaissance", ["Project"], 3, ["Coffers"], [], "https://wiki.dominionstrategy.com/images/b/bc/Pageant.jpg"],
            ["Piazza", "Renaissance", ["Project"], 5, [], [], "https://wiki.dominionstrategy.com/images/e/e3/Piazza.jpg"],
            ["Road Network", "Renaissance", ["Project"], 5, [], [], "https://wiki.dominionstrategy.com/images/f/f2/Road_Network.jpg"],
            ["Sewers", "Renaissance", ["Project"], 3, [], ["Trash"], "https://wiki.dominionstrategy.com/images/8/84/Sewers.jpg"],
            ["Silos", "Renaissance", ["Project"], 4, [], [], "https://wiki.dominionstrategy.com/images/a/a2/Silos.jpg"],
            ["Sinister Plot", "Renaissance", ["Project"], 4, [], [], "https://wiki.dominionstrategy.com/images/0/07/Sinister_Plot.jpg"],
            ["Star Chart", "Renaissance", ["Project"], 3, [], [], "https://wiki.dominionstrategy.com/images/0/07/Star_Chart.jpg"]
            ]


Extras = [["Trash", "Basic"],
          ["Curse", "Basic", "https://wiki.dominionstrategy.com/images/9/97/Curse.jpg"],
          ["Potion", "Basic", "https://wiki.dominionstrategy.com/images/c/c3/Potion.jpg"],
          ["Victory Token", "Basic"],
          ["Coin Token", "Basic"],
          ["Tavern Mat", "Basic"],
          ["Journey Token", "Alchemy"],
          ["Plus Card Token", "Alchemy"],
          ["Plus Coin Token", "Alchemy"],
          ["Plus Action Token", "Alchemy"],
          ["Plus Buy Token", "Alchemy"],
          ["Minus Card Token", "Alchemy"],
          ["Debt", "Basic"],
          ["Boon", "Nocturne", "https://wiki.dominionstrategy.com/images/5/5f/Boon-back.jpg"],
          ["Will-o-Wisp", "Nocturne", "https://wiki.dominionstrategy.com/images/4/4f/Will-o%27-Wisp.jpg"],
          ["Ghost", "Nocturne", "https://wiki.dominionstrategy.com/images/4/4d/Ghost.jpg"],
          ["Hex", "Nocturne", "https://wiki.dominionstrategy.com/images/d/d9/Hex-back.jpg"],
          ["Imp", "Nocturne", "https://wiki.dominionstrategy.com/images/3/33/Imp.jpg"],
          ["Wish", "Nocturne", "https://wiki.dominionstrategy.com/images/6/68/Wish.jpg"],
          ["Loot", "Plunder", "https://wiki.dominionstrategy.com/images/e/e5/Amphora.jpg"],
          ["Sun Tokens", "Alchemy"],
          ["Minus Coin Token", "Alchemy"],
          ["Minus Two Cost Token", "Alchemy"],
          ["Estate Token", "Alchemy"],
          ["Trash Token", "Alchemy"],
          ["Shelters", "Basic", "https://wiki.dominionstrategy.com/images/f/f0/Hovel.jpg"],
          ["Spoils", "Dark Ages", "https://wiki.dominionstrategy.com/images/9/9f/Spoils.jpg"],
          ["Ruins", "Dark Ages", "https://wiki.dominionstrategy.com/images/7/7a/Survivors.jpg"],
          ["Platnium", "Basic", "https://wiki.dominionstrategy.com/images/7/72/Platinum.jpg"],
          ["Colony", "Basic", "https://wiki.dominionstrategy.com/images/6/60/Colony.jpg"],
          ["Island Mat", "Seaside"],
          ["Native Village Mat", "Seaside"],
          ["Embargo Token", "Seaside"],
          ["Exile", "Menagerie"],
          ["Horse", "Menagerie", "https://wiki.dominionstrategy.com/images/3/39/Horse.jpg"],
          ["Coffers", "Renaissance"],
          ["Villager", "Renaissance"]
          ]

Expansions = ["Basic", "Base", "Intrigue", "Intrigue2", "Seaside", "Seaside2",
              "Alchemy", "Prosperity", "Prosperity2", "Cornucopia", "Guilds", "Cornucopia & Guilds2", "Hinterlands",
              "Hinterlands2", "Dark Ages", "Adventures", "Empires", "Nocturne",
              "Renaissance", "Menagerie", "Allies", "Plunder", "Rising Sun", "Promo"]


CustomKingdoms = [["Custom/"]]


Stamps = [["Custom/Chameleonized", "TempleGames", ["Stamp"], 0, [], [], ""],
          ["Custom/Discounted", "TempleGames", ["Stamp"], 0, [], [], ""],
          ["Custom/Durationified", "TempleGames", ["Stamp"], 0, [], [], ""],
            ]


CustomExpansions = ["TempleGames"]


Games = [[["Waite", 32], ["Josh", 31], ["Emma", 19]],
         [["Josh", 16], ["Emma", 4], ["Mich", 3], ["Waite", 1]],
         [["Waite", 69], ["Josh", 49], ["Emma", 35], ["Mich", 24]],
         [["Emma", 14], ["Thomas", 12], ["Jiun", 10], ["Josh", 9], ["Vincent", 7], ["Waite", 6]],
         [["Josh", 48], ["Emma", 39]],
         [["Emma", 37], ["Josh", 30], ["Waite", 29]],
         [["Josh", 42], ["Emma", 32]],
         [["Emma", 53], ["Justin", 34], ["Josh", 31], ["Waite", 22]],
         [["Josh", 33], ["Emma", 28], ["Mich", 21]],
         [["Waite", 48], ["Josh", 40], ["Mich", 34], ["Emma", 12]],
         [["Mich", 12], ["Justin", 12], ["Saketh", 8], ["Emma", 7], ["Josh", 5]],
         [["Emma", 34], ["Mich", 32], ["Josh", 31], ["Justin", 24]],
         [["Justin",45], ["Josh", 42], ["Emma", 24], ["Waite",24]],
         [["Josh", 66], ["Waite", 60], ["Emma", 53]],
         [["Josh", 30], ["Emma", 28], ["Waite", 13]],
         [["Waite", 32], ["Josh", 20], ["Emma", 18]],
         [["Emma", 24], ["Waite", 19], ["Josh", 14], ["Emily", 13]],
         [["Waite", 86], ["Josh", 54], ["Emma", 40], ["Emily", 29]],
         [["Josh", 28], ["Emma", 19], ["Waite", 15], ["Emily", -3]],
         [["Emily", 20], ["Josh", 17], ["Waite", 17], ["Emma", 13]],
         [["Josh", 30], ["Emma", 24], ["Waite", 18]],
         [["Emma", 83], ["Josh", 72]],
         [["Josh", 107], ["Waite", 61]],
         [["Waite", 94],["Josh", 89]],
         [["Waite", 36],["Emma",27],["Josh", 24]],
         [["Emma",37],["Josh",14],["Waite", 12]],
         [["Waite", -2],["Emma", -5],["Josh", -13]],
         [["Waite", 55],["Josh", 35],["Emma",20]],
         [["Josh", 66],["Emma", 48],["Waite", 33]],
         [["Josh", 21],["Mich", 18],["Emma", 15],["Waite", 12]],
         [["Josh", 32],["Emma", 21],["Waite", 21],["Mich", 19]],
         [["Josh", 52],["Waite", 40],["Emma", 39],["Justin", 36]],
         [["Justin", 85],["Waite", 33],["Josh", 29],["Emma", 26]],
         [["Justin", 24],["Emma", 20],["Josh", 18],["Waite", 16]],
         [["Josh", 43],["Emma", 37],["Justin", 25],["Quinn", 25]],
         [["Josh", 50],["Emma", 40]],
         [["Josh", 78],["Emma", 44]],
         [["Josh", 99],["Emma", 63]],
         [["Josh", 44],["Emma", 37]],
         [["Josh", 29],["Mich", 25],["Thomas", 11],["Emma", 6]],
         [["Emma", 40],["Josh", 38],["Thomas", 10]],
         [["Josh", 66],["Emma", 47]],
         [["Josh", 138],["Emma", 40]],
         [["Waite", 30],["Josh", 23],["Emma", 16]],
         [["Waite", 35],["Josh", 13],["Emma", 5]],
         [["Josh", 41],["Emma", 25],["Waite", 24]],
         [["Josh", 81],["Waite", 60]],
         [["Josh", 97],["Waite", 79]],
         [["Waite", 43],["Josh", 39]],
         [["Josh", 48],["Waite", 36]],
         [["Emma", 56],["Mich", 44],["Josh", 43],["Waite", 33]],
         [["Emma", 42],["Josh", 31],["Mich", 25],["Waite", 23]],
         [["Josh", 49],["Emma", 46],["Mich", 41],["Thomas", 24]],
         [["Mich", 36],["Josh", 32],["Emma", 21]],
         [["Josh", 66],["Waite", 44]],
         [["Josh", 42],["Waite", 41],["Emma", 28]],
         [["Waite", 38],["Emma", 35],["Josh", 27]],
         [["Josh", 72],["Waite", 45],["Emma", 36]],
         [["Josh", 46],["Emma", 42],["Waite", 42]],
         [["Josh", 72],["Coopman", 26],["Waite", 26]],
         [["Emma", 54],["Josh", 33],["Waite", 29],["Coopman", 21]],
         [["Coopman", 33],["Emma", 33],["Josh", 23],["Waite", 20]],
         [["Waite", 58],["Josh", 54],["Emma", 41],["Coopman", 20]],
         [["Waite", 49],["Emma", 48],["Josh", 46],["Coopman", 40]],
         [["Josh", 33],["Waite", 21],["Emma", 19],["Coopman", 19]],
         [["Waite", 11],["Emma", 9],["Coopman", 5],["Josh", -1]],
         [["Waite", 41],["Josh", 39],["Coopman", 34]],
         [["Coopman", 4],["Waite", 2],["Josh", 1]],
         [["Waite", 23],["Coopman", 13],["David",10],["Josh", 5],["Emma", -5]],
         [["Josh", 33],["Coopman", 26],["Emma", 21],["Waite", 13]],
         [["Josh", 68],["Coopman", 68],["Waite", 65],["Emma", 42]],
         [["Emma", 30],["Coopman", 17],["Waite", 14],["Josh", 14]],
         [["Josh", 42],["Waite", 30], ["Emma", 30],["Coopman", 22]],
         [["Josh", 28],["Coopman", 25],["Emma", 24],["Waite", 18]],
         [["Josh", 26],["Waite", 21],["Coopman", 20],["Emma", 16]],
         [["Josh", 67],["Coopman", 41],["Emma", 35],["Waite", 30]],
         [["Waite", 30],["Coopman", 24],["Josh", 15],["Emma", 14]],
         [["Coopman", 18],["Waite", 13],["Josh", 13],["Emma", 11]],
         [["Waite", 30],["Coopman", 26],["Emma", 21],["Josh", 18]],
         [["Coopman", 28],["Emma", 26],["Waite", 20],["Josh", 11]],
         [["Waite", 41],["Josh", 38],["Vincent", 35]],
         [["Waite", 45],["Vincent", 27],["Josh", 24]],
         [["Waite", 46],["Josh", 37]],
         [["Waite", 18],["Josh", 17]],
         [["Josh", 97],["Waite", 93]],
         [["Josh", 39],["Emma", 38],["Mich", 30],["Vincent", 26]],
         [["Josh", 44],["Emma", 39],["Mich", 27]],
         [["Josh", 28],["Mich", 26],["Emma", 21]],
         [["Josh", 76],["Emma", 59]],
         [["Josh", 45],["Emma", 43]],
         [["Josh", 127],["Emma", 67]],
         [["Vincent", 26],["Emma", 25],["Josh", 23],["Waite", 21],["Mich", 19]],
         [["Emma", 39],["Waite", 26],["Josh", 23],["Mich", 22],["Vincent", 20]],
         [["Emma", 33],["Josh", 28],["Waite", 21]],
         [["Waite", 56],["Emma", 42],["Josh", 30]],
         [["Josh", 21],["Vincent", 18],["Waite", 15],["Quinn", 14],["Mich", 5]],
         [["Josh", 15],["Mich", 13],["Vincent", 13],["Saketh", 7],["Emma", 7],["Waite", 3]],
         [["Saketh", 6],["Waite", 3],["Josh", 0],["Emma", 0],["Mich", -3],["Vincent", -3]],
         [["Emma", 33],["Waite", 26],["Vincent", 17],["Josh", 13]],
         [["Waite", 40],["Josh", 31],["Emma", 20]],
         [["Josh", 22],["Mich", 12],["Emma", 8],["Waite", -1]],
         [["Josh", 39],["Waite", 38],["Emma", 22]],
         [["Emma", 35],["Waite", 26],["Josh", 21]],
         [["Josh", 33],["Emma", 24],["Waite", 22]],
         [["Vincent", 22],["Waite", 14],["Josh", 13],["Saketh", 0]],
         [["Vincent", 48],["Josh", 47]],
         [["Vincent", 25],["Josh", 18],["Mich", 17],["Emma", 14],["Thomas", 8]],
         [["Josh", 46],["Vincent", 41],["Emma", 37],["Waite", 29],["Thomas", 29]],
         [["Emma", 30],["Josh", 28],["Waite", 24]],
         [["Emma", 31],["Waite", 30],["Josh", 19]],
         [["Emma", 65],["Josh", 63],["Waite", 52]],
         [["Waite", 34],["Josh", 32],["Emma", 27]],
         [["Waite", 59],["Josh", 35],["Emma", 32]],
         [["Josh", 5],["Vincent", 3],["Waite", 3]],
         [["Josh", 30],["Waite", 9],["Vincent", 2]],
         [["Vincent", 49],["Waite", 45],["Josh", 32]],
         [["Waite", 9],["Josh", 8],["Vincent", 4]],
         [["Waite", 29],["Vincent", 21],["Josh", 15]],
         [["Josh", 19],["Waite", 14],["Emma", 10],["Mich", 9]],
         [["Josh", 47],["Mich", 43],["Waite", 42],["Emma", 41]],
         [["Mich", 59],["Josh", 50],["Emma", 48],["Waite", 35]],
         [["Josh", 32],["Waite", 30],["Emma", 27],["Mich", 25]],
         [["Waite", 32],["Josh", 27],["Mich", 16],["Emma", 7]],
         [["Waite", 37],["Josh", 32],["Mich", 26],["Emma", 9]],
         [["Emma", 46],["Waite", 40],["Saketh", 36],["Vincent", 26],["Josh", 26]],
         [["Emma", 25],["Vincent", 25],["Josh", 18],["Waite", 9]],
         [["Waite", 53],["Josh", 48],["Vincent", 46],["Mich", 34]],
         [["Waite", 32],["Josh", 32],["Mich", 29]]
         ]

FirstConditions = ["Ask AI",
                   "Ask Coopman",
                   "Ate Last",
                   "Auction Minus VP",
                   "Best Animal Picture",
                   "Best Cat Picture",
                   "Best Handwriting",
                   "Best One-Liner",
                   "Black Market Subgame",
                   "Breath Holding Contest",
                   "Call Somebody and Say 'I love you'",
                   "Categories",
                   "Dance Competition",
                   "Draw Sticks",
                   "Eenie Meenie Minie Mo",
                   "Flip Coin",
                   "Furthest Hometown",
                   "Got Most Sleep",
                   "Got Out of Bed Latest",
                   "Guess 2/3 of Average",
                   "Guess a Number",
                   "Guess Amount of Beans in Jar",
                   "Helped Most Setting Up",
                   "Highest ELO",
                   "Karaoke Contest",
                   "Last Loser",
                   "Last Posted to arXiv",
                   "Last Rode a Bus",
                   "Last Saw Glenn",
                   "Last Talked to Advisor",
                   "Last to Laugh",
                   "Last Went to a Conference",
                   "Last Went to Grocery Store",
                   "Last Went to Little",
                   "Last Went to Publix",
                   "Last Went to the Beach",
                   "Last Went to the Gym",
                   "Last Winner",
                   "Latest",
                   "Limbo",
                   "Lives Closest to Little",
                   "Lives Furthest from Little",
                   "Longest arXiv Paper",
                   "Longest at UF",
                   "Longest Road",
                   "Longest Sock",
                   "Lowest ELO",
                   "Lowest Phone Battery",
                   "Mario Party Minigame",
                   "Mental Math",
                   "Midest ELO",
                   "Most Cousins",
                   "Most Embarassing Secret",
                   "Most Grading Left to do",
                   "Most Prime Factors in Age",
                   "Most Published Papers",
                   "Most Pull Ups",
                   "Most Pushups",
                   "Most Recent Ice Cream Enjoyer",
                   "Most Recent Silly Mention",
                   "Newest to UF",
                   "Next Birthday",
                   "Never Have I Ever",
                   "Oldest",
                   "Oldest Phone",
                   "Pictionary",
                   "Pin the Tail on the Donkey",
                   "Puyo Puyo",
                   "Pyoro",
                   "Rhyming",
                   "Roll Dice",
                   "Shortest",
                   "Shouting Match",
                   "Silent Game",
                   "Smallest Erdos Number",
                   "Smash Bros",
                   "Sorest Loser",
                   "Spelling Bee",
                   "Staring Contest",
                   "Take Initiative",
                   "Tallest",
                   "Towerfall",
                   "Traveled Furthest for a Conference",
                   "Vote",
                   "Vote (Rigged)",
                   "WarioWare",
                   "Wikispeedia",
                   "Wildest Story from the Past Week",
                   "Worst Eyesight",
                   "Youngest"
                   ]

##Daily Set-Up: [Name, [Kingdoms], [Landscapes], [Extras(Plat/Shelters)]]
##To get Daily type in Daily:DAILY_NAME
Dailies = [["Passing Silvers", ["Noble Brigand","Fool","Feodum","Merchant","Governor","Skulk","Leprechaun","Counting House","Settlers and Bustling Village","Pixie"],["Delve","Conquest"],[]],
           ["Overlording", ["Overlord", "Lost City", "Barbarian", "Ghost Ship", "First Mate", "Kiln", "Junk Dealer", "Imperial Envoy", "Swashbuckler", "Groundskeeper"],[],[]],
           ["Potion Master", ["Alchemist", "Apothecary", "Familiar", "Golem", "Philosopher's Stone", "Possession", "Scrying Pool", "Transmute", "Univeristy", "Vineyard"],["Credit"],[]],
           ["Cat Blockade", ["Blockade", "Black Cat", "Mill", "Nobles", "Harem", "Great Hall", "Shepherd", "Castles"],["Salt the Earth"],[]],
           ["10 Expansion Good Stuff", ["Litter", "Snowy Village", "Flag Bearer", "Fool", "Gladiator and Fortune", "Duplicate", "Forager", "Border Village", "Grand Market", "Smugglers"],[],["Platnium"]]
           ]


##Riverboat set up DONE
##Obelisk set up DONE
##Approaching Army set up DONE
##Divine Wind set up
##Way of the Mouse

#must is list of lists makes sure every picked Kingdom card has at least one thing from each list
#For each element in ensure there will be a card satifising that
def NewGame(kingdoms=10,maxlandscapes=4, banned=[], must=[], ensure=[],
            banned2=[],must2=[],ensure2=[], clickable=False):
    
    extras = []
    
    daily = False
    if len(ensure) > 0:
        if len(ensure[0]) > 4:
            if ensure[0][:5] == "Daily":
                daily = True
                if len(ensure[0]) > 5:
                    for d in Dailies:
                        if d[0] == ensure[0][6:]:
                            ensure2 = d[2]
                            maxlandscapes = len(ensure2)
                            if "Platnium" in d[3]:
                                extras.append("Platnium")
                                extras.append("Colony")
                            if "Shelters" in d[3]:
                                extras.append("Shelters")
                            ensure = d[1]
                            break
                else:
                    r = random.choice(Dailies)
                    print(r)
                    ensure = r[1]
                    ensure2 = r[2]
                    maxlandscapes = len(ensure2)
                    if "Platnium" in r[3]:
                        extras.append("Platnium")
                        extras.append("Colony")
                    if "Shelters" in r[3]:
                        extras.append("Shelters")
    
    tempKingdom = Kingdom.copy()
    for ban in banned:
        for k in range(len(tempKingdom)-1,-1,-1):
            if tempKingdom[k][0] == ban:
                del tempKingdom[k]
            elif tempKingdom[k][1] == ban:
                del tempKingdom[k]
            elif ban in tempKingdom[k][2]:
                del tempKingdom[k]
            elif tempKingdom[k][3] == ban:
                del tempKingdom[k]
            elif ban in tempKingdom[k][4]:
                del tempKingdom[k]
            elif ban in tempKingdom[k][5]:
                del tempKingdom[k]
                
    for k in range(len(tempKingdom)-1,-1,-1):
        sureFlag = True
        for sure in must:
            missFlag = True
            for s in sure:
                if tempKingdom[k][0] == s:
                    missFlag = False
                    break
                elif tempKingdom[k][1] == s:
                    missFlag = False
                    break
                elif s in tempKingdom[k][2]:
                    missFlag = False
                    break
                elif tempKingdom[k][3] == s:
                    missFlag = False
                    break
                elif s in tempKingdom[k][4]:
                    missFlag = False
                    break
                elif s in tempKingdom[k][5]:
                    missFlag = False
                    break
            if missFlag:
                sureFlag = False
                break
            
        if not sureFlag:
            del tempKingdom[k]
            
    picked = []
    
    ensured = len(ensure)
    
    if ensured > 0:
        random.shuffle(tempKingdom)
        for k in range(len(tempKingdom)-1,-1,-1):
            for e in range(len(ensure)-1,-1,-1):
                if tempKingdom[k][0] == ensure[e]:
                    picked.append(tempKingdom[k])
                    del tempKingdom[k]
                    del ensure[e]
                    break
                elif tempKingdom[k][1] == ensure[e]:
                    picked.append(tempKingdom[k])
                    del tempKingdom[k]
                    del ensure[e]
                    break
                elif ensure[e] in tempKingdom[k][2]:
                    picked.append(tempKingdom[k])
                    del tempKingdom[k]
                    del ensure[e]
                    break
                elif tempKingdom[k][3] == ensure[e]:
                    picked.append(tempKingdom[k])
                    del tempKingdom[k]
                    del ensure[e]
                    break
                elif ensure[e] in tempKingdom[k][4]:
                    picked.append(tempKingdom[k])
                    del tempKingdom[k]
                    del ensure[e]
                    break
                elif ensure[e] in tempKingdom[k][5]:
                    picked.append(tempKingdom[k])
                    del tempKingdom[k]
                    del ensure[e]
                    break
                
            if len(ensure) == 0:
                break
            
    picked = picked + random.sample(tempKingdom, kingdoms-ensured)
    bonus = []
    bonusTracker = []
    landscapes = PickExtras(maxlandscapes+1,banned=banned2,must=must2,ensure=ensure2)
    
    
    Allyflag = False
    Omenflag = False
    for p in picked:
        if p[0] == "Riverboat":
            riverPick = random.choice(Kingdom)
            while riverPick in picked or "Duration" in riverPick[2] or "Action" not in riverPick[2] or riverPick[3] != 5:
                riverPick = random.choice(Kingdom)
            picked.append(riverPick)
            bonus.append(riverPick)
            bonusTracker.append("Riverboat")
        if p[0] == "Ferryman":
            ferryPick = random.choice(Kingdom)
            while ferryPick in picked or (ferryPick[3] != 3 and ferryPick[3] != 4):
                ferryPick = random.choice(Kingdom)
            picked.append(ferryPick)
            bonus.append(ferryPick)
            bonusTracker.append("Ferryman")
        if p[0] == "Young Witch":
            banePick = random.choice(Kingdom)
            while banePick in picked or (banePick[3] != 2 and banePick[3] != 3):
                banePick = random.choice(Kingdom)
            picked.append(banePick)
            bonus.append(banePick)
            bonusTracker.append("Young Witch")
        for e in p[4]:
            if e not in extras:
                extras.append(e)
        if not Allyflag and "Liaison" in p[2]:
            landscapes.append(random.choice(Allies))
            Allyflag = True
        if not Omenflag and "Omen" in p[2]:
            newProph = random.choice(Prophecies)
            landscapes.append(newProph)
            Omenflag = True
            if newProph[0] == "Approaching Army":
                armyPick = random.choice(Kingdom)
                while armyPick in picked or "Attack" not in armyPick[2]:
                    armyPick = random.choice(Kingdom)
                picked.append(armyPick)
                bonus.append(armyPick)
                bonusTracker.append("Approaching Army")
                
    for l in landscapes:
        if l[0] == "Way of the Mouse":
            mousePick = random.choice(Kingdom)
            while mousePick in picked or "Duration" in mousePick[2] or "Action" not in mousePick[2] or (mousePick[3] != 2 and mousePick[3] != 3):
                mousePick = random.choice(Kingdom)
            picked.append(mousePick)
            bonus.append(mousePick)
            bonusTracker.append("Mouse")
            
    if not daily:
        r1 = random.randint(0, kingdoms-1)
        r2 = random.randint(0, kingdoms-1)
        
        if r1 > kingdoms-1:
            extras.append("Shelters")
        else:
            if "Trash" in picked[r1][4] or "Trash" in picked[r1][5]:
                extras.append("Shelters")
                
        if r2 > kingdoms-1:
            extras.append("Platnium")
            extras.append("Colony")
        else:
            if picked[r2][3] >= 5:
                extras.append("Platnium")
                extras.append("Colony")
                
    for l in landscapes:
        for e in l[4]:
            if e not in extras:
                extras.append(e)
                
    for e in Extras:
        if e[0] in extras:
            extras[extras.index(e[0])] = e
            
    picked.sort()
    landscapes.sort()
    
    kingdomUrls = []
    landscapeUrls = []
    extraUrls = []
            
    for expand in Expansions:
        flag = False
        for p in picked:
            if p[1] == expand:
                if not flag:
                    print(expand+":")
                    flag = True
                if p[0] != "Riverboat" and p[0] != "Ferryman" and p[0] != "Young Witch":
                    print(p[0])
                    kingdomUrls.append(["images/"+p[0]+".jpg"])
                elif p[0] == "Riverboat":
                    riverIndex = bonusTracker.index("Riverboat")
                    print(p[0]+" ("+bonus[riverIndex][0]+")")
                    kingdomUrls.append(["images/"+p[0]+".jpg", "images/"+bonus[riverIndex][0]+".jpg"])
                elif p[0] == "Ferryman":
                    ferryIndex = bonusTracker.index("Ferryman")
                    print(p[0]+" ("+bonus[ferryIndex][0]+")")
                    kingdomUrls.append(["images/"+p[0]+".jpg", "images/"+bonus[ferryIndex][0]+".jpg"])
                elif p[0] == "Young Witch":
                    baneIndex = bonusTracker.index("Young Witch")
                    print(p[0]+" ("+bonus[baneIndex][0]+")")
                    kingdomUrls.append(["images/"+p[0]+".jpg", "images/"+bonus[baneIndex][0]+".jpg"])
                
        for l in landscapes:
            traitors = []
            for b in bonus:
                traitors.append(b)
            if l[1] == expand:
                if not flag:
                    print(expand+":")
                    flag = True
                if l[2][0] == "Trait":
                    traitFlag = True
                    while traitFlag:
                        traited = random.choice(picked)
                        if "Action" in traited[2] or "Treasure" in traited[2]:
                            if traited not in traitors:
                                traitors.append(traited)
                                print(l[0] + " (Trait, "+traited[0]+")")
                                traitFlag = False
                                landscapeUrls.append(["images/"+l[0]+".jpg", "images/"+traited[0]+".jpg"])
                    
                elif l[0] == "Obelisk":
                    ObeliskFlag = True
                    options = picked.copy()
                    if ["Ruins", "Dark Ages", "https://wiki.dominionstrategy.com/images/7/7a/Survivors.jpg"] in extras:
                        options.append(["Ruins", "Dark Ages", "https://wiki.dominionstrategy.com/images/7/7a/Survivors.jpg"])
                            
                    while ObeliskFlag:
                        obelisked = random.choice(options)
                        if "Action" in obelisked[2] or obelisked[0] == "Ruins":
                            if obelisked not in traitors:
                                print(l[0]+" (Landmark, "+obelisked[0]+")")
                                ObeliskFlag = False
                                landscapeUrls.append(["images/"+l[0]+".jpg", "images/"+obelisked[0]+".jpg"])
                elif l[0] == "Way of the Mouse":
                    mouseIndex = bonusTracker.index("Mouse")
                    print(l[0]+"(Way, "+bonus[mouseIndex][0]+")")
                    landscapeUrls.append(["images/"+l[0]+".jpg", "images/"+bonus[mouseIndex][0]+".jpg"])
                else:
                    print(l[0] + " ("+l[2][0]+")")
                    landscapeUrls.append(["images/"+l[0]+".jpg"])
                    
        for e in extras:
            if e[1] == expand:
                if not flag:
                    print(expand+":")
                    flag = True
                print(e[0] + " (Extra)")
                if len(e) > 2:
                    extraUrls.append(["images/"+e[0]+".jpg"])
                
        if flag:    
            print()
            
    #kingdomImages = [Image.open(path) for path in kingdomUrls]
    #landscapeImages = [Image.open(path) for path in landscapeUrls]
    #extraImages = [Image.open(path) for path in extraUrls]
    kingdomImages = setupImages(kingdomUrls)
    landscapeImages = setupImages(landscapeUrls)
    extraImages = setupImages(extraUrls)
    
    global Market
    Market = Kingdom.copy()
    
    for p in picked:
        if p in Market:
            Market.remove(p)
    random.shuffle(Market)
    
    if not clickable:
        if len(extraImages) > 0:
            extraTemp = imageGrid([extraImages[:len(extraImages)//2], extraImages[len(extraImages)//2:]])
            
        finalImage = imageGrid([kingdomImages[:len(kingdomImages)//2], kingdomImages[len(kingdomImages)//2:]])
        if len(extraImages) > 0:
            finalImage = imageGrid([[finalImage, extraTemp], landscapeImages])
        else:
            finalImage = imageGrid([[finalImage], landscapeImages])
        finalImage.show()
    else:
        if len(landscapeImages) > 4:
            main([kingdomImages[:len(kingdomImages)//2]+extraImages[:len(extraImages)//2], kingdomImages[len(kingdomImages)//2:]+extraImages[len(extraImages)//2:], landscapeImages[:4], landscapeImages[4:]])
        else:
            main([kingdomImages[:len(kingdomImages)//2]+extraImages[:len(extraImages)//2], kingdomImages[len(kingdomImages)//2:]+extraImages[len(extraImages)//2:], landscapeImages])
    
    
    
    
        
def PickExtras(expected=5,banned=[],must=[],ensure=[]): #Currently has equal odds to get 0 to expected-1 event-like things
    extras = []
    options = []
    
    options += Events
    options += Landmarks
    options += Traits
    options += Ways
    options += Projects
    
    for ban in banned:
        for o in range(len(options)-1,-1,-1):
            if options[o][0] == ban:
                del options[o]
            elif options[o][1] == ban:
                del options[o]
            elif ban in options[o][2]:
                del options[o]
            elif options[o][3] == ban:
                del options[o]
            elif ban in options[o][4]:
                del options[o]
            elif ban in options[o][5]:
                del options[o]
                
    for o in range(len(options)-1,-1,-1):
        sureFlag = True
        for sure in must:
            missFlag = True
            for s in sure:
                if options[o][0] == s:
                    missFlag = False
                    break
                elif options[o][1] == s:
                    missFlag = False
                    break
                elif s in options[o][2]:
                    missFlag = False
                    break
                elif options[o][3] == s:
                    missFlag = False
                    break
                elif s in options[o][4]:
                    missFlag = False
                    break
                elif s in options[o][5]:
                    missFlag = False
                    break
            if missFlag:
                sureFlag = False
                break
            
        if not sureFlag:
            del options[o]

    count = 0
    
    if len(ensure) > 0:
        random.shuffle(options)
        for o in range(len(options)-1,-1,-1):
            for e in range(len(ensure)-1,-1,-1):
                if options[o][0] == ensure[e]:
                    extras.append(options[o])
                    count += 1
                    del options[o]
                    del ensure[e]
                    break
                elif options[o][1] == ensure[e]:
                    extras.append(options[o])
                    count += 1
                    del options[o]
                    del ensure[e]
                    break
                elif ensure[e] in options[o][2]:
                    extras.append(options[o])
                    count += 1
                    del options[o]
                    del ensure[e]
                    break
                elif options[o][3] == ensure[e]:
                    extras.append(options[o])
                    count += 1
                    del options[o]
                    del ensure[e]
                    break
                elif ensure[e] in options[o][4]:
                    extras.append(options[o])
                    count += 1
                    del options[o]
                    del ensure[e]
                    break
                elif ensure[e] in options[o][5]:
                    extras.append(options[o])
                    count += 1
                    del options[o]
                    del ensure[e]
                    break
                
            if len(ensure) == 0:
                break
    
    
    
    
    r = random.random()
    while r > float(1/(expected-count)):
        count += 1
        toAdd = random.choice(options)
        extras.append(toAdd)
        options.remove(toAdd)
        r = random.random()
        
    return extras

def Ranking(n=1):
    
    players = []
    games = []
    ranking = []
    
    for g in Games:
        if g[0][1] > 0:
            for p in g:
                if p[0] not in players:
                    players.append(p[0])
                    games.append([p[1]/g[0][1]])
                else:
                    games[players.index(p[0])].append(p[1]/g[0][1])
                
    for i in range(len(players)):
        if len(games[i]) >= n: 
            ranking.append([statistics.mean(games[i]), players[i]])
    ranking.sort()
    ranking.reverse()
    
    for r in ranking:
        print(str(r[1])+" "+str(round(r[0]*100)))
        
        
def BlackMarket():
    
    market = []
    for i in range(3):
        market.append(Market.pop())
    
    imgs = [Image.open("images/"+m[0]+".jpg") for m in market]
    
    fullImage = hImage(imgs)
    fullImage.show()


def hImage(images):
    width = 0
    for img in images:
        width += img.width
    height = max([img.height for img in images])
    combinedImage = Image.new('RGB', (width, height))
    tempWidth = 0
    for img in images:
        combinedImage.paste(img, (tempWidth,0))
        tempWidth += img.width
    return combinedImage

def wImage(images):
    height = 0
    for img in images:
        height += img.height
    width = max([img.width for img in images])
    combinedImage = Image.new('RGB', (width, height))
    tempHeight = 0
    for img in images:
        combinedImage.paste(img, (0,tempHeight))
        tempHeight += img.height
    return combinedImage

def overlayImage(img1, img2):
    if img1.height == img2.height:
        scale = 1/2
    else:
        scale = 1
    img2 = img2.convert("RGBA")
    img2 = img2.resize((int(scale*img2.width*img1.height/img2.height), int(scale*img1.height)))
    img1.paste(img2, (img1.width-img2.width,img1.height-img2.height), mask=img2)
    return img1

def imageGrid(grid):
    rows = []
    for row in grid:
        if row != []:
            rows.append(hImage(row))
    return wImage(rows)

def downloadImages(cards):
    for card in cards:
        if str(card[-1]).startswith("https"):
            if not Path("originals/"+card[0]+".jpg").exists():
                img = Image.open(urllib.request.urlopen(card[-1]))
                if img.width > img.height:
                    img = img.resize((2016, 1260))
                else:
                    img = img.resize((1260, 2016))
                img.save("originals/"+card[0]+".jpg")
                

def iconImages(cards):
    for card in cards:
        if str(card[-1]).startswith("https"):
            if Path("originals/"+card[0]+".jpg").exists():
                img = Image.open("originals/"+card[0]+".jpg")
                if Path("icons/"+card[1]+".png").exists():
                    icn = Image.open("icons/"+card[1]+".png")
                    icn = icn.convert("RGBA")
                    if img.width > img.height:
                        img.paste(icn, (int(img.width/2-icn.width/2),200), icn)
                    else:
                        img.paste(icn, (int(630-icn.width/2),300), icn)
                img.save("images/"+card[0]+".jpg")
                
                
def setupImages(paths):
    imgs = []
    for p in paths:
        if len(p) == 1:
            imgs.append(Image.open(p[0]))
        else:
            img1 = Image.open(p[0])
            img2 = Image.open(p[1])
            imgs.append(overlayImage(img1, img2))
            
    return imgs
           
#Calculates probablity of winning for ELO purposes
def prob(rating1, rating2):
    return 1.0 / (1+math.pow(10, (rating1-rating2) / 400))

#Determines elo rating
#outcome is 1 for A wins, 0.5 for tie, 0 for B wins
def elo_rating(Ra, Rb, outcome, K=30):
    
    Pb = prob(Ra, Rb)
    Pa = prob(Rb, Ra)
    
    Ra += K*(outcome - Pa)
    Rb += K*((1-outcome) - Pb)
    
    return Ra, Rb

def Elo():
    
    base = 1200
    txt = ""
    players = []
    elo = []
    ranking = []
    

    for game in Games:
        for p1 in range(len(game)):
            for p2 in range(p1+1,len(game)):
                if game[p1][0] not in players:
                    players.append(game[p1][0])
                    elo.append(base)
                if game[p2][0] not in players:
                    players.append(game[p2][0])
                    elo.append(base)
                
                eloA = elo[players.index(game[p1][0])]
                eloB = elo[players.index(game[p2][0])]
                
                if game[p1][1] > game[p2][1]:
                    elo[players.index(game[p1][0])], elo[players.index(game[p2][0])] = elo_rating(eloA, eloB, 1)
                elif game[p1][1] < game[p2][1]:
                    elo[players.index(game[p1][0])], elo[players.index(game[p2][0])] = elo_rating(eloA, eloB, 0)
                elif game[p1][1] == game[p2][1]:
                    elo[players.index(game[p1][0])], elo[players.index(game[p2][0])] = elo_rating(eloA, eloB, 0.5)
                
    ranking = []
    for i in range(len(players)):
        ranking.append([elo[i], players[i]])
    ranking.sort()
    ranking.reverse()

    maxName = max(len(p) for p in players)

    for r in ranking:
        txt += str(r[1])
        for j in range(maxName - len(r[1])):
            txt += " "
        txt += " "+str(round(r[0]))+"\n"
        print(str(r[1])+" "+str(round(r[0])))
        
    return txt

def WinRate():
    
    txt = ""
    players = []
    wins = []
    loses = []
    
    for game in Games:
        for p1 in range(len(game)):
            for p2 in range(p1+1,len(game)):
                if game[p1][0] not in players:
                    players.append(game[p1][0])
                    wins.append(0)
                    loses.append(0)
                if game[p2][0] not in players:
                    players.append(game[p2][0])
                    wins.append(0)
                    loses.append(0)
                    
                if game[p1][1] > game[p2][1]:
                    wins[players.index(game[p1][0])] += 1
                    loses[players.index(game[p2][0])] += 1
                elif game[p1][1] < game[p2][1]:
                    loses[players.index(game[p1][0])] += 1
                    wins[players.index(game[p2][0])] += 1
                    
    ranking = []
    for i in range(len(players)):
        ranking.append([round(wins[i]/(wins[i]+loses[i])*100), players[i]])
    ranking.sort()
    ranking.reverse()

    maxName = max(len(p) for p in players)

    for r in ranking:
        txt += str(r[1])
        for j in range(maxName - len(r[1])):
            txt += " "
        txt += " "+str(round(r[0]))+"\n"
        print(str(r[1])+" "+str(round(r[0])))
        
    return txt

def TrueWinRate():
    
    txt = ""
    players = []
    wins = []
    loses = []
    
    for game in Games:
        p1 = 0
        if game[p1][0] not in players:
            players.append(game[p1][0])
            wins.append(0)
            loses.append(0)
        wins[players.index(game[p1][0])] += 1
        
        TieFlag = False
        for p2 in range(p1+1,len(game)):
            
            if game[p2][0] not in players:
                players.append(game[p2][0])
                wins.append(0)
                loses.append(0)
                
            if game[p1][1] > game[p2][1]:
                loses[players.index(game[p2][0])] += 1
            elif game[p1][1] == game[p2][1] and not TieFlag:
                wins[players.index(game[p1][0])] -= 1
                TieFlag = True
                    
    ranking = []
    
    for i in range(len(players)):
        ranking.append([round(wins[i]/(wins[i]+loses[i])*100), players[i]])
    ranking.sort()
    ranking.reverse()

    maxName = max(len(p) for p in players)

    for r in ranking:
        txt += str(r[1])
        for j in range(maxName - len(r[1])):
            txt += " "
        txt += " "+str(round(r[0]))+"\n"
        print(str(r[1])+" "+str(round(r[0])))
        
    return txt


def AdjustedWinRate():
    
    txt = ""
    players = []
    wins = []
    loses = []
    expected = []
    
    for game in Games:
        p1 = 0
        if game[p1][0] not in players:
            players.append(game[p1][0])
            wins.append(0)
            loses.append(0)
            expected.append(0)
        wins[players.index(game[p1][0])] += 1
        expected[players.index(game[p1][0])] += 1/len(game)
        
        TieFlag = False
        for p2 in range(p1+1,len(game)):
            
            if game[p2][0] not in players:
                players.append(game[p2][0])
                wins.append(0)
                loses.append(0)
                expected.append(0)
                
            expected[players.index(game[p2][0])] += 1/len(game)
            if game[p1][1] > game[p2][1]:
                loses[players.index(game[p2][0])] += 1
            elif game[p1][1] == game[p2][1] and not TieFlag:
                wins[players.index(game[p1][0])] -= 1
                TieFlag = True
                    
    ranking = []
    
    for i in range(len(players)):
        ranking.append([wins[i]/expected[i], wins[i], expected[i], players[i]])
    ranking.sort()
    ranking.reverse()

    maxName = max(len(p) for p in players)

    for r in ranking:
        txt += str(r[3])
        for j in range(maxName - len(r[3])):
            txt += " "
        txt += " "+str(round(r[0]*100))+"\n"
        print(str(r[3])+" "+str(round(r[0]*100))+" "+str(r[1])+" "+str(round(r[2])))
        
    return txt
        

class ImageButton(tk.Button):
    def __init__(self, master, img, *args, **kwargs):
        self.Image = img
        self.Photo = ImageTk.PhotoImage(img)
        
        super().__init__(master, *args, image = self.Photo, **kwargs)
        self.bind("<Button-1>", self.clickFunction)
        self.bind("<Button-3>", self.rightclickFunction)
        
    def rightclickFunction(self, event = None):
        if self.cget("state") != "disabled": #Ignore click if button is disabled
            if self.Photo.width() > self.Photo.height():
               rand = random.choice(Events+Landmarks+Ways+Traits)
            else:
                global Market
                rand = Market.pop()
            
            newImg = Image.open("images/"+rand[0]+".jpg")
            newImg = newImg.reduce(7)
            self.Image = newImg
            newP = ImageTk.PhotoImage(newImg)
            self.Photo = newP
            self.config(image = newP)
            
    def clickFunction(self, event = None):
        
        newImg = self.Image.transpose(method=Image.ROTATE_180)
        self.Image = newImg
        newP = ImageTk.PhotoImage(newImg)
        self.Photo = newP
        self.config(image = newP)
        
    
    
def main(images):
    
    # init
    root = tk.Tk()
    root.attributes("-fullscreen", True)
    root.title("Dominion Kingdoms")
    
    ensure_var = tk.StringVar()
    ensure2_var = tk.StringVar()
    
    def GameCustom():
        ev = ensure_var.get()
        ensure_list = ev.split(",")
        
        ev2 = ensure2_var.get()
        ensure2_list = ev2.split(",")
        
        for i in range(len(ensure_list)):
            if len(ensure_list[i]) == 1:
                ensure_list[i] = int(ensure_list[i])
            
        for i in range(len(ensure2_list)):
            if len(ensure2_list[i]) == 1:
                ensure2_list[i] = int(ensure2_list[i])
            
        
        GameRestart(root,ensure=ensure_list,ensure2=ensure2_list)
    
    # load image
    r = 7
    
    for i in range(len(images)):
        for j in range(len(images[i])):
            img = images[i][j]
            if img.width > img.height:
                img = img.reduce(r)
            else:
                img = img.reduce(r)
            
            # button with image binded to the same function
            b = ImageButton(root, img)
            if img.width > img.height:
                b.grid(row=i, column=2*j, columnspan=2)
            else:
                b.grid(row=i, column=j)
    
    # label with image
    #l = tk.Label(root, image=photo)
    #l.pack()
    
    # bind click event to image
    #l.bind('<Button-1>', on_click)
    
    # button with image binded to the same function 
    #b = tk.Button(root, image=photo, command=on_click)
    #b.pack()
    
    # button with text closing window
    b = tk.Button(root, text="New Game", command=lambda: GameRestart(root))
    b.grid(row=3,column=3)
    b = tk.Button(root, text="Close", command=root.destroy)
    b.grid(row=3,column=4)
    b = tk.Button(root, text="Black Market", command=BlackMarket)
    b.grid(row=3, column=5)
    #b.pack()
    
    txtBox = tk.Text(root, height=10, width=20)
    txtBox.grid(row=3, column=6)
    txt = Elo()
    txtBox.insert(tk.END, txt)
    
    txtBox = tk.Text(root, height=4, width=20)
    txtBox.grid(row=3, column=7)
    txt = "First:\n"
    random.shuffle(FirstConditions)
    for r in FirstConditions:
        txt += r + "\n"
    txtBox.insert(tk.END, txt)
    
    customGameEntry = tk.Entry(root, textvariable=ensure_var)
    customGameEntry.grid(row=4, column=4)
    customGameEntry = tk.Entry(root, textvariable=ensure2_var)
    customGameEntry.grid(row=4, column=5)
    customGameButton = tk.Button(root, text="Custom Game", command=lambda: GameCustom())
    customGameButton.grid(row=4, column=3)
    
    twistCheck = tk.BooleanVar()
    twistBox = tk.Checkbutton(root, text="Twists", variable=twistCheck, onvalue= True, offvalue= False)
    twistBox.grid(row=4, column=2)
    
    customCardsCheck = tk.BooleanVar()
    customCardsBox = tk.Checkbutton(root, text="Custom Cards", variable=customCardsCheck, onvalue= True, offvalue= False)
    customCardsBox.grid(row=3, column=2)
    
        
    # "start the engine"
    root.mainloop()
    
def GameRestart(root,ensure=[],ensure2=[]):
    root.destroy()
    NewGame(clickable=True,ensure=ensure,ensure2=ensure2)
    
        
NewGame(clickable=True)
    

        