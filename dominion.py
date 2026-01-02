# -*- coding: utf-8 -*-
"""
Created on Wed Oct 29 14:23:34 2025

@author: Joshua
"""


import random
import statistics
import math
from PIL import Image
import urllib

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
           ["Amulet", "Adventures", ["Action", "Duration"], 3, ["Trash"], []],
           ["Artificer", "Adventures", ["Action"], 5, [], []],
           ["Bridge Troll", "Adventures", ["Action", "Duration", "Attack"], 5, ["Minus Coin Token"], ["Buy"]],
           ["Caravan Guard", "Adventures", ["Action", "Duration", "Reaction"], 3, [], ["Defense"]],
           ["Coin of the Realm", "Adventures", ["Treasure", "Reserve"], 2, ["Tavern Mat"], ["Plus Action"]],
           ["Distant Lands", "Adventures", ["Action", "Reserve", "Victory"], 5, ["Tavern Mat"], []],
           ["Dungeon", "Adventures", ["Action", "Duration"], 3, [], []],
           ["Duplicate", "Adventures", ["Action", "Reserve"], 4, ["Tavern Mat"], []],
           ["Gear", "Adventures", ["Action", "Duration"], 3, [], []],
           ["Giant", "Adventures", ["Action", "Attack"], 5, ["Journey Token", "Trash", "Curse"], []],
           ["Guide", "Adventures", ["Action", "Reserve"], 3, ["Tavern Mat"], []],
           ["Haunted Woods", "Adventures", ["Action", "Duration", "Attack"], 5, [], []],
           ["Hireling", "Adventures", ["Action", "Duration"], 6, [], []],
           ["Lost City", "Adventures", ["Action"], 5, [], ["Plus Action"]],
           ["Magpie", "Adventures", ["Action"], 4, [], []],
           ["Messenger", "Adventures", ["Action"], 4, [], ["Buy"]],
           ["Miser", "Adventures", ["Action"], 4, ["Tavern Mat"], []],
           ["Page", "Adventures", ["Action", "Traveller"], 2, [], []],
           ["Peasant", "Adventures", ["Action", "Traveller"], 2, ["Plus Card Token", "Plus Action Token", "Plus Buy Token", "Plus Coin Token", "Tavern Mat"], []],
           ["Port", "Adventures", ["Action"], 4, [], ["Plus Action"]],
           ["Ranger", "Adventures", ["Action"], 4, ["Journey Token"], ["Buy"]],
           ["Ratcatcher", "Adventures", ["Action", "Reserve"], 2, ["Tavern Mat", "Trash"], []],
           ["Raze", "Adventures", ["Action"], 2, ["Trash"], []],
           ["Relic", "Adventures", ["Treasure", "Attack"], 5, ["Minus Card Token"], []],
           ["Royal Carriage", "Adventures", ["Action", "Reserve"], 5, ["Tavern Mat"], []],
           ["Storyteller", "Adventures", ["Action"], 5, [], []],
           ["Swamp Hag", "Adventures", ["Action", "Duration", "Attack"], 5, ["Curse"], []],
           ["Transmogrify", "Adventures", ["Action", "Reserve"], 4, ["Tavern Mat", "Trash"], []],
           ["Treasure Trove", "Adventures", ["Treasure"], 5, [], []],
           ["Wine Merchant", "Adventures", ["Action", "Reserve"], 5, ["Tavern Mat"], ["Buy"]],
           ["Archive", "Empires", ["Action", "Duration"], 5, [], []],
           ["Capital", "Empires", ["Treasure"], 5, ["Debt"], ["Buy"]],
           ["Castles", "Empires", ["Victory", "Castle", "Treasure", "Action"], 3, ["Victory Token", "Trash"], ["Trash", "Split"]],
           ["Catapult/Rocks", "Empires", ["Action", "Attack", "Treasure"], 3, ["Trash", "Curse"], ["Trash", "Split"]],
           ["Chariot Race", "Empires", ["Action"], 3, ["Victory Token"], []],
           ["Charm", "Empires", ["Treasure"], 5, [], ["Buy"]],
           ["City Quarter", "Empires", ["Action"], -8, ["Debt"], ["Plus Action"]],
           ["Crown", "Empires", ["Action", "Treasure"], 5, [], []],
           ["Encampment/Plunder", "Empires", ["Action", "Treasure"], 2, ["Victory Token"], ["Split"]],
           ["Enchantress", "Empires", ["Action", "Attack", "Duration"], 3, [], []],
           ["Engineer", "Empires", ["Action"], -4, ["Trash", "Debt"], []],
           ["Farmers Market", "Empires", ["Action", "Gathering"], 3, ["Victory Token"], ["Buy"]],
           ["Forum", "Empires", ["Action"], 5, [], ["Buy"]],
           ["Gladiator/Fortune", "Empires", ["Action", "Treasure"], 3, ["Debt"], ["Buy", "Split"]],
           ["Groundskeeper", "Empires", ["Action"], 5, ["Victory Token"], []],
           ["Legionary", "Empires", ["Action", "Attack"], 5, [], []],
           ["Overlord", "Empires", ["Action", "Command"], -8, ["Debt"], []],
           ["Patrician/Emporium", "Empires", ["Action"], 2, ["Victory Token"], ["Split"]],
           ["Royal Blacksmith", "Empires", ["Action"], -8, ["Debt"], []],
           ["Sacrifice", "Empires", ["Action"], 4, ["Trash", "Victory Token"], []],
           ["Settlers/Bustling Village", "Empires", ["Action"], 2, [], ["Split", "Plus Action"]],
           ["Temple", "Empires", ["Action", "Gathering"], 4, ["Victory Token", "Trash"], []],
           ["Villa", "Empires", ["Action"], 4, [], ["Plus Action"]],
           ["Wild Hunt", "Empires", ["Action", "Gathering"], 5, ["Victory Token"], []],
           ["Bard", "Nocturne", ["Action", "Fate"], 4, ["Boon", "Trash", "Will-o-Wisp"], []],
           ["Blessed Village", "Nocturne", ["Action", "Fate"], 4, ["Boon", "Trash", "Will-o-Wisp"], ["Plus Action"]],
           ["Cemetery", "Nocturne", ["Victory"], 4, ["Trash", "Ghost"], ["Heirloom"]],
           ["Changeling", "Nocturne", ["Night"], 3, ["Trash"], []],
           ["Cobbler", "Nocturne", ["Night", "Duration"], 5, [], []],
           ["Conclave", "Nocturne", ["Action"], 4, [], []],
           ["Crypt", "Nocturne", ["Night", "Duration"], 5, [], []],
           ["Cursed Village", "Nocturne", ["Action", "Doom"], 5, ["Hex", "Trash", "Curse"], ["Plus Action"]],
           ["Den of Sin", "Nocturne", ["Night", "Duration"], 5, [], []],
           ["Devils Workshop", "Nocturne", ["Night"], 4, ["Imp"], []],
           ["Druid", "Nocturne", ["Action", "Fate"], 2, ["Boon", "Trash", "Will-o-Wisp"], []],
           ["Exorcist", "Nocturne", ["Night"], 4, ["Ghost", "Imp", "Will-o-Wisp", "Trash"], []],
           ["Faithful Hound", "Nocturne", ["Action", "Reaction"], 2, [], []],
           ["Fool", "Nocturne", ["Action", "Fate"], 3, ["Lost in the Woods", "Boon", "Trash", "Will-o-Wisp"], []],
           ["Ghost Town", "Nocturne", ["Night", "Duration"], 3, [], ["Heirloom"]],
           ["Guardian", "Nocturne", ["Night", "Duration"], 2, [], ["Defense"]],
           ["Idol", "Nocturne", ["Treasure", "Attack", "Fate"], 5, ["Boon", "Trash", "Will-o-Wisp", "Curse"], []],
           ["Leprechaun", "Nocturne", ["Action", "Doom"], 3, ["Hex", "Trash", "Curse", "Wish"], []],
           ["Monastery", "Nocturne", ["Night"], 2, ["Trash"], []],
           ["Necromancer", "Nocturne", ["Action"], 4, [], ["Trash"]],
           ["Night Watchman", "Nocturne", ["Night"], 3, [], []],
           ["Pixie", "Nocturne", ["Action", "Fate"], 2, ["Boon", "Trash", "Will-o-Wisp"], ["Heirloom"]],
           ["Pooka", "Nocturne", ["Action"], 5, ["Curse", "Trash"], ["Heirloom"]],
           ["Raider", "Nocturne", ["Night", "Duration", "Attack"], 6, [], []],
           ["Sacred Grove", "Nocturne", ["Action", "Fate"], 5, ["Boon", "Trash", "Will-o-Wisp"], []],
           ["Secret Cave", "Nocturne", ["Action", "Duration"], 3, ["Trash", "Wish"], ["Heirloom"]],
           ["Shepherd", "Nocturne", ["Action"], 4, [], ["Heirloom"]],
           ["Skulk", "Nocturne", ["Action", "Attack", "Doom"], 4, ["Hex", "Trash", "Curse"], ["Buy"]],
           ["Tormentor", "Nocturne", ["Action", "Attack", "Doom"], 5, ["Hex", "Trash", "Curse", "Imp"], []],
           ["Tracker", "Nocturne", ["Action", "Fate"], 2, ["Boon", "Trash", "Will-o-Wisp"], ["Heirloom"]],
           ["Tragic Hero", "Nocturne", ["Action"], 5, ["Trash"], ["Buy"]],
           ["Vampire", "Nocturne", ["Night", "Attack", "Doom"], 5, ["Hex", "Trash", "Curse"], []],
           ["Werewolf", "Nocturne", ["Night", "Attack", "Doom", "Action"], 5, ["Hex", "Trash", "Curse"], []],
           ["Augurs", "Allies", ["Action", "Augur", "Attack"], 3, ["Trash", "Curse"], ["Split", "Buy"]],
           ["Barbarian", "Allies", ["Action", "Attack"], 5, ["Curse", "Trash"], []],
           ["Bauble", "Allies", ["Treasure", "Liaison"], 2, [], ["Buy"]],
           ["Broker", "Allies", ["Action", "Liaison"], 4, ["Trash"], []],
           ["Captial City", "Allies", ["Action"], 5, [], ["Plus Action"]],
           ["Carpenter", "Allies", ["Action"], 4, ["Trash"], []],
           ["Clashes", "Allies", ["Action", "Clash", "Attack", "Duration", "Victory"], 3, [], ["Split"]],
           ["Contract", "Allies", ["Treasure", "Duration", "Liaison"], 5, [], []],
           ["Courier", "Allies", ["Action"], 4, [], []],
           ["Emissary", "Allies", ["Action", "Liaison"], 5, [], []],
           ["Forts", "Allies", ["Action", "Fort", "Duration", "Victory"], 3, ["Coin Token"], ["Split"]],
           ["Galleria", "Allies", ["Action"], 5, [], ["Buy"]],
           ["Guildmaster", "Allies", ["Action", "Liaison"], 5, [], []],
           ["Highwayman", "Allies", ["Action", "Duration", "Attack"], 5, [], []],
           ["Hunter", "Allies", ["Action"], 5, [], []],
           ["Importer", "Allies", ["Action", "Duration", "Liaison"], 5, [], []],
           ["Innkeeper", "Allies", ["Action"], 4, [], []],
           ["Marquis", "Allies", ["Action"], 6, [], ["Buy"]],
           ["Merchant Camp", "Allies", ["Action"], 3, [], ["Plus Action"]],
           ["Modify", "Allies", ["Action"], 5, ["Trash"], []],
           ["Odysseys", "Allies", ["Action", "Odyssey", "Duration", "Treasure", "Victory"], 3, [], ["Split"]],
           ["Royal Galley", "Allies", ["Action", "Duration"], 4, [], []],
           ["Sentinel", "Allies", ["Action"], 3, [], []],
           ["Skirmisher", "Allies", ["Action", "Attack"], 5, [], []],
           ["Specialist", "Allies", ["Action"], 5, [], []],
           ["Swap", "Allies", ["Action"], 5, [], []],
           ["Sycophant", "Allies", ["Action", "Liaison"], 2, [], ["Trash"]],
           ["Town", "Allies", ["Action"], 4, [], ["Plus Action", "Buy"]],
           ["Townsfolk", "Allies", ["Action"], 2, [], ["Split"]],
           ["Underling", "Allies", ["Action", "Liaison"], 3, [], []],
           ["Wizards", "Allies", ["Action", "Wizard", "Liaison", "Duration", "Attack"], 3, ["Trash", "Curse"], ["Trash"]],
           ["Abundance", "Plunder", ["Treasure", "Duration"], 4, [], ["Buy"]],
           ["Buried Treasure", "Plunder", ["Treasure", "Duration"], 5, [], ["Buy"]],
           ["Cabin Boy", "Plunder", ["Action", "Duration"], 4, ["Trash"], []],
           ["Cage", "Plunder", ["Treasure", "Duration"], 2, ["Trash"], []],
           ["Crew", "Plunder", ["Action", "Duration"], 5, [], []],
           ["Crucible", "Plunder", ["Treasure"], 4, ["Trash"], []],
           ["Cutthroat", "Plunder", ["Action", "Duration", "Attack"], 5, ["Loot", "Trash"], []],
           ["Enlarge", "Plunder", ["Action", "Duration"], 5, [], []],
           ["Figurine", "Plunder", ["Treasure"], 5, [], ["Buy"]],
           ["First Mate", "Plunder", ["Action"], 5, [], []],
           ["Flagship", "Plunder", ["Action", "Duration", "Command"], 4, [], []],
           ["Fortune Hunter", "Plunder", ["Action"], 4, [], []],
           ["Frigate", "Plunder", ["Action", "Duration", "Attack"], 5, [], []],
           ["Gondola", "Plunder", ["Treasure", "Duration"], 4, [], []],
           ["Grotto", "Plunder", ["Action", "Duration"], 2, [], []],
           ["Harbor Village", "Plunder", ["Action"], 4, [], ["Plus Action"]],
           ["Jewelled Egg", "Plunder", ["Treasure"], 2, ["Loot", "Trash"], ["Trash", "Buy"]],
           ["Kings Cache", "Plunder", ["Treasure"], 7, [], []],
           ["Landing Party", "Plunder", ["Action", "Duration"], 4, [], ["Plus Action"]],
           ["Longship", "Plunder", ["Action", "Duration"], 5, [], ["Plus Action"]],
           ["Mapmaker", "Plunder", ["Action", "Reaction"], 4, [], []],
           ["Maroon", "Plunder", ["Action"], 4, ["Trash"], []],
           ["Mining Road", "Plunder", ["Action"], 5, [], ["Buy"]],
           ["Pendant", "Plunder", ["Treasure"], 5, [], []],
           ["Pickaxe", "Plunder", ["Treasure"], 5, ["Loot", "Trash"], []],
           ["Pilgrim", "Plunder", ["Action"], 5, [], []],
           ["Quartermaster", "Plunder", ["Action", "Duration"], 5, [], []],
           ["Rope", "Plunder", ["Treasure", "Duration"], 4, ["Trash"], ["Buy"]],
           ["Sack of Loot", "Plunder", ["Treasure"], 6, ["Loot", "Trash"], ["Buy"]],
           ["Search", "Plunder", ["Action", "Duration"], 2, ["Loot", "Trash"], []],
           ["Secluded Shrine", "Plunder", ["Action", "Duration"], 3, ["Trash"], []],
           ["Shaman", "Plunder", ["Action"], 2, ["Trash"], []],
           ["Silver Mine", "Plunder", ["Treasure"], 5, [], []],
           ["Siren", "Plunder", ["Action", "Duration", "Attack"], 3, ["Trash", "Curse"], []],
           ["Stowaway", "Plunder", ["Action", "Duration", "Reaction"], 3, [], []],
           ["Swamp Shacks", "Plunder", ["Action"], 4, [], ["Plus Action"]],
           ["Taskmaster", "Plunder", ["Action", "Duration"], 3, [], []],
           ["Tools", "Plunder", ["Treasure"], 4, [], []],
           ["Trickster", "Plunder", ["Action", "Attack"], 5, ["Curse"], []],
           ["Wealthy Village", "Plunder", ["Action"], 5, ["Loot", "Trash"], ["Plus Action"]],
           ["Alley", "Rising Sun", ["Action", "Shadow"], 4, [], []],
           ["Aristocrat", "Rising Sun", ["Action"], 3, [], ["Buy", "Plus Action"]],
           ["Arist", "Rising Sun", ["Action"], -8, ["Debt"], []],
           ["Change", "Rising Sun", ["Action"], 4, ["Debt", "Trash"], []],
           ["Craftsman", "Rising Sun", ["Action"], 3, ["Debt"], []],
           ["Daimyo", "Rising Sun", ["Action", "Command"], -6, ["Debt"], []],
           ["Fishmonger", "Rising Sun", ["Action", "Shadow"], 2, [], ["Buy"]],
           ["Gold Mine", "Rising Sun", ["Action"], 5, ["Debt"], ["Buy"]],
           ["Imperial Envoy", "Rising Sun", ["Action"], 5, ["Debt"], ["Buy"]],
           ["Kitsune", "Rising Sun", ["Action", "Attack", "Omen"], 5, ["Curse"], ["Plus Action"]],
           ["Litter", "Rising Sun", ["Action"], 5, ["Debt"], ["Plus Action"]],
           ["Mountain Shrine", "Rising Sun", ["Action", "Omen"], -5, ["Debt", "Trash"], ["Trash"]],
           ["Ninja", "Rising Sun", ["Action", "Attack", "Shadow"], 4, [], []],
           ["Poet", "Rising Sun", ["Action", "Omen"], 4, [], []],
           ["Rice", "Rising Sun", ["Treasure"], 7, [], ["Buy"]],
           ["Rice Broker", "Rising Sun", ["Action"], 5, ["Trash"], []],
           ["River Shrine", "Rising Sun", ["Action", "Omen"], 4, ["Trash"], []],
           ["Riverboat", "Rising Sun", ["Action", "Duration"], 3, [], []],
           ["Ronin", "Rising Sun", ["Action", "Shadow"], 5, [], []],
           ["Root Cellar", "Rising Sun", ["Action"], 3, ["Debt"], []],
           ["Rustic Village", "Rising Sun", ["Action", "Omen"], 4, [], ["Plus Action"]],
           ["Samurai", "Rising Sun", ["Action", "Duration", "Attack"], 6, [], []],
           ["Snake Witch", "Rising Sun", ["Action", "Attack"], 2, ["Curse"], []],
           ["Tanuki", "Rising Sun", ["Action", "Shadow"], 5, ["Trash"], []],
           ["Tea House", "Rising Sun", ["Action", "Omen"], 5, [], []],
           ["Ambassador", "Seaside", ["Action", "Attack"], 3, [], []],
           ["Bazaar", "Seaside", ["Action"], 5, [], ["Plus Action"]],
           ["Caravan", "Seaside", ["Action", "Duration"], 4, [], []],
           ["Cutpurse", "Seaside", ["Action", "Attack"], 4, [], []],
           ["Embargo", "Seaside", ["Action"], 2, ["Trash", "Embargo Token", "Curse"], []],
           ["Explorer", "Seaside", ["Action"], 5, [], []],
           ["Fishing Village", "Seaside", ["Action", "Duration"], 3, [], ["Plus Action"]],
           ["Ghost Ship", "Seaside", ["Action", "Attack"], 5, [], []],
           ["Haven", "Seaside", ["Action", "Duration"], 2, [], []],
           ["Island", "Seaside", ["Action", "Victory"], 4, ["Island Mat"], []],
           ["Lighthouse", "Seaside", ["Action", "Duration"], 2, [], ["Defense"]],
           ["Lookout", "Seaside", ["Action"], 3, ["Trash"], []],
           ["Merchant Ship", "Seaside", ["Action", "Duration"], 5, [], []],
           ["Native Village", "Seaside", ["Action"], 2, ["Native Village Mat"], ["Plus Action"]],
           ["Navigator", "Seaside", ["Action"], 4, [], []],
           ["Outpost", "Seaside", ["Action", "Duration"], 5, [], []],
           ["Pearl Diver", "Seaside", ["Action"], 2, [], []],
           ["Pirate Ship", "Seaside", ["Action", "Attack"], 4, ["Coin Token", "Pirate Ship Mat", "Trash"], []],
           ["Salvager", "Seaside", ["Action"], 4, ["Trash"], ["Buy"]],
           ["Sea Hag", "Seaside", ["Action", "Attack"], 4, ["Curse"], []],
           ["Smugglers", "Seaside", ["Action"], 3, [], []],
           ["Tactician", "Seaside", ["Action", "Duration"], 5, [], ["Buy"]],
           ["Treasure Map", "Seaside", ["Action"], 4, ["Trash"], []],
           ["Treasury", "Seaside", ["Action"], 5, [], []],
           ["Warehouse", "Seaside", ["Action"], 3, [], []],
           ["Wharf", "Seaside", ["Action", "Duration"], 5, [], ["Buy"]],
           ["Astrolabe", "Seaside2", ["Treasure", "Duration"], 3, [], ["Buy"]],
           ["Blockade", "Seaside2", ["Action", "Duration", "Attack"], 4, ["Curse"], []],
           ["Corsair", "Seaside2", ["Action", "Duration", "Attack"], 5, ["Trash"], []],
           ["Monkey", "Seaside2", ["Action", "Duration"], 3, [], []],
           ["Pirate", "Seaside2", ["Action", "Duration", "Reaction"], 6, [], []],
           ["Sailor", "Seaside2", ["Action"], 4, ["Trash"], []],
           ["Sea Chart", "Seaside2", ["Action"], 3, [], []],
           ["Sea Witch", "Seaside2", ["Action", "Duration", "Attack"], 5, ["Curse"], []],
           ["Tide Pools", "Seaside2", ["Action", "Duration"], 4, [], []],
           ["Animal Fair", "Menagerie", ["Action"], 7, ["Trash"], ["Buy"]],
           ["Barge", "Menagerie", ["Action", "Duration"], 5, [], ["Buy"]],
           ["Black Cat", "Menagerie", ["Action", "Attack", "Reaction"], 2, ["Curse"], []],
           ["Bounty Hunter", "Menagerie", ["Action"], 4, ["Exile"], []],
           ["Camel Train", "Menagerie", ["Action"], 3, ["Exile"], []],
           ["Cardinal", "Menagerie", ["Action", "Attack"], 4, ["Exile"], []],
           ["Cavalry", "Menagerie", ["Action"], 4, ["Horse"], []],
           ["Coven", "Menagerie", ["Action", "Attack"], 5, ["Exile", "Curse"], []],
           ["Destrier", "Menagerie", ["Action"], 6, [], []],
           ["Displace", "Menagerie", ["Action"], 5, ["Exile"], []],
           ["Falconer", "Menagerie", ["Action", "Reaction"], 5, [], []],
           ["Fisherman", "Menagerie", ["Action"], 5, [], []],
           ["Gatekeeper", "Menagerie", ["Action", "Duration", "Attack"], 5, ["Exile"], []],
           ["Goatherder", "Menagerie", ["Action"], 3, ["Trash"], ["Trash"]],
           ["Groom", "Menagerie", ["Action"], 4, ["Horse"], []],
           ["Hostelry", "Menagerie", ["Action"], 4, ["Horse"], ["Plus Action"]],
           ["Hunting Lodge", "Menagerie", ["Action"], 5, [], ["Plus Action"]],
           ["Kiln", "Menagerie", ["Action"], 5, [], []],
           ["Livery", "Menagerie", ["Action"], 5, ["Horse"], []],
           ["Mastermind", "Menagerie", ["Action", "Duration"], 5, [], []],
           ["Paddock", "Menagerie", ["Action"], 5, ["Horse"], []],
           ["Sanctuary", "Menagerie", ["Action"], 5, ["Exile"], ["Buy"]],
           ["Scrap", "Menagerie", ["Action"], 3, ["Trash", "Horse"], []],
           ["Sheepdog", "Menagerie", ["Action", "Reaction"], 3, [], []],
           ["Sleigh", "Menagerie", ["Action", "Reaction"], 2, ["Horse"], []],
           ["Snowy Village", "Menagerie", ["Action"], 3, [], ["Plus Action", "Buy"]],
           ["Stockpile", "Menagerie", ["Treasure"], 3, ["Exile"], ["Buy"]],
           ["Supplies", "Menagerie", ["Treasure"], 2, ["Horse"], []],
           ["Village Green", "Menagerie", ["Action", "Duration", "Reaction"], 4, [], ["Plus Action"]],
           ["Wayfarer", "Menagerie", ["Action"], 6, [], []]
           ]

Events = [["Alms", "Adventures", ["Event"], 0, [], []],
          ["Ball", "Adventures", ["Event"], 5, ["Minus Coin Token"], []],
          ["Bonfire", "Adventures", ["Event"], 3, ["Trash"], []],
          ["Borrow", "Adventures", ["Event"], 0, ["Minus Card Token"], []],
          ["Expedition", "Adventures", ["Event"], 3, [], []],
          ["Ferry", "Adventures", ["Event"], 3, ["Minus 2 Cost Token"], []],
          ["Inheritance", "Adventures", ["Event"], 7, ["Estate Token"], []],
          ["Lost Arts", "Adventures", ["Event"], 6, ["Plus Action Token"], []],
          ["Mission", "Adventures", ["Event"], 4, [], []],
          ["Pathfinding", "Adventures", ["Event"], 8, ["Plus Card Token"], []],
          ["Pilgrimage", "Adventures", ["Event"], 4, ["Journey Token"], []],
          ["Plan", "Adventures", ["Event"], 3, ["Trash", "Trash Token"], []],
          ["Quest", "Adventures", ["Event"], 0, ["Curse"], []],
          ["Raid", "Adventures", ["Event"], 5, ["Minus Card Token"], []],
          ["Save", "Adventures", ["Event"], 1, [], []],
          ["Scouting Party", "Adventures", ["Event"], 2, [], []],
          ["Seaway", "Adventures", ["Event"], 5, ["Plus Buy Token"], []],
          ["Trade", "Adventures", ["Event"], 5, ["Trash"], []],
          ["Training", "Adventures", ["Event"], 6, ["Plus Coin Token"], []],
          ["Travelling Fair", "Adventures", ["Event"], 2, [], []],
          ["Advance", "Adventures", ["Event"], 0, ["Trash"], []],
          ["Annex", "Adventures", ["Event"], -8, [], []],
          ["Banquet", "Adventures", ["Event"], 3, [], []],
          ["Conquest", "Adventures", ["Event"], 6, ["Victory Token"], []],
          ["Delve", "Adventures", ["Event"], 2, [], []],
          ["Dominate", "Adventures", ["Event"], 14, ["Victory Token"], []],
          ["Donate", "Adventures", ["Event"], -8, ["Trash"], []],
          ["Ritual", "Adventures", ["Event"], 4, ["Trash", "Curse", "Victory Token"], []],
          ["Salt the Earth", "Adventures", ["Event"], 4, ["Victory Token", "Trash"], []],
          ["Tax", "Adventures", ["Event"], 2, ["Debt"], []],
          ["Triumph", "Adventures", ["Event"], -5, ["Victory Token"], []],
          ["Wedding", "Adventures", ["Event"], 4.3, ["Victory Token"], []],
          ["Windfall", "Adventures", ["Event"], 5, [], []],
          ["Avoid", "Adventures", ["Event"], 2, [], []],
          ["Bury", "Adventures", ["Event"], 1, [], []],
          ["Deliver", "Adventures", ["Event"], 2, [], []],
          ["Foray", "Adventures", ["Event"], 3, ["Loot"], []],
          ["Invasion", "Adventures", ["Event"], 10, ["Loot"], []],
          ["Journey", "Adventures", ["Event"], 4, [], []],
          ["Launch", "Adventures", ["Event"], 3, [], []],
          ["Looting", "Adventures", ["Event"], 6, ["Loot"], []],
          ["Maelstorm", "Adventures", ["Event"], 4, ["Trash"], []],
          ["Mirror", "Adventures", ["Event"], 3, [], []],
          ["Peril", "Adventures", ["Event"], 2, ["Trash", "Loot"], []],
          ["Prepare", "Adventures", ["Event"], 3, [], []],
          ["Prosper", "Adventures", ["Event"], 10, ["Loot"], []],
          ["Rush", "Adventures", ["Event"], 2, [], []],
          ["Scrounge", "Adventures", ["Event"], 3, ["Trash"], []],
          ["Amass", "Adventures", ["Event"], 2, [], []],
          ["Ascetism", "Adventures", ["Event"], 2, [], []],
          ["Continue", "Adventures", ["Event"], -8, [], []],
          ["Credit", "Adventures", ["Event"], 2, ["Debt"], []],
          ["Foresight", "Adventures", ["Event"], 2, [], []],
          ["Gather", "Adventures", ["Event"], 7, [], []],
          ["Kintsugi", "Adventures", ["Event"], 3, ["Trash"], []],
          ["Practice", "Adventures", ["Event"], 3, [], []],
          ["Receive Tribute", "Adventures", ["Event"], 5, [], []],
          ["Sea Trade", "Adventures", ["Event"], 4, ["Trash"], []],
          ["Alliance", "Adventures", ["Event"], 10, [], []],
          ["Banish", "Adventures", ["Event"], 4, ["Exile"], []],
          ["Bargain", "Adventures", ["Event"], 4, ["Horse"], []],
          ["Commerce", "Adventures", ["Event"], 5, [], []],
          ["Delay", "Adventures", ["Event"], 0, [], []],
          ["Demand", "Adventures", ["Event"], 5, ["Horse"], []],
          ["Desperation", "Adventures", ["Event"], 0, ["Curse"], []],
          ["Enclave", "Adventures", ["Event"], 8, ["Exile"], []],
          ["Enhance", "Adventures", ["Event"], 3, ["Trash"], []],
          ["Gamble", "Adventures", ["Event"], 2, [], []],
          ["Invest", "Adventures", ["Event"], 4, ["Exile"], []],
          ["March", "Adventures", ["Event"], 3, [], []],
          ["Populate", "Adventures", ["Event"], 10, [], []],
          ["Pursue", "Adventures", ["Event"], 2, [], []],
          ["Reap", "Adventures", ["Event"], 7, [], []],
          ["Ride", "Adventures", ["Event"], 2, ["Horse"], []],
          ["Seize the Day", "Adventures", ["Event"], 4, [], []],
          ["Stampede", "Adventures", ["Event"], 5, ["Horse"], []],
          ["Toil", "Adventures", ["Event"], 2, [], []],
          ["Transport", "Adventures", ["Event"], 3, ["Exile"], []]
          ]

Landmarks = [["Aqueduct", "Empires", ["Landmark"], 0, ["Victory Tokens"], []],
             ["Arena", "Empires", ["Landmark"], 0, ["Victory Tokens"], []],
             ["Bandit Fort", "Empires", ["Landmark"], 0, [], []],
             ["Basilica", "Empires", ["Landmark"], 0, ["Victory Tokens"], []],
             ["Baths", "Empires", ["Landmark"], 0, ["Victory Tokens"], []],
             ["Battlefield", "Empires", ["Landmark"], 0, ["Victory Tokens"], []],
             ["Colonnade", "Empires", ["Landmark"], 0, ["Victory Tokens"], []],
             ["Defiled Shrine", "Empires", ["Landmark"], 0, ["Victory Tokens", "Curse"], []],
             ["Fountain", "Empires", ["Landmark"], 0, [], []],
             ["Keep", "Empires", ["Landmark"], 0, [], []],
             ["Labyrinth", "Empires", ["Landmark"], 0, ["Victory Tokens"], []],
             ["Mountain Pass", "Empires", ["Landmark"], 0, ["Victory Tokens", "Debt"], []],
             ["Museum", "Empires", ["Landmark"], 0, [], []],
             ["Obelisk", "Empires", ["Landmark"], 0, [], []],
             ["Orchard", "Empires", ["Landmark"], 0, [], []],
             ["Palace", "Empires", ["Landmark"], 0, [], []],
             ["Tomb", "Empires", ["Landmark"], 0, ["Victory Tokens"], ["Trash"]],
             ["Tower", "Empires", ["Landmark"], 0, [], []],
             ["Triumphal Arch", "Empires", ["Landmark"], 0, [], []],
             ["Wall", "Empires", ["Landmark"], 0, [], []],
             ["Wolf Den", "Empires", ["Landmark"], 0, [], []]
             ]

Allies = [["Architects Guild", "Allies", ["Ally"], 0, ["Coin Token"], []],
          ["Band of Nomads", "Allies", ["Ally"], 0, ["Coin Token"], ["Buy"]],
          ["Cave Dwellers", "Allies", ["Ally"], 0, ["Coin Token"], []],
          ["Circle of Witches", "Allies", ["Ally"], 0, ["Coin Token", "Curse"], []],
          ["City-State", "Allies", ["Ally"], 0, ["Coin Token"], []],
          ["Coastal Haven", "Allies", ["Ally"], 0, ["Coin Token"], []],
          ["Crafters Guild", "Allies", ["Ally"], 0, ["Coin Token"], []],
          ["Desert Guides", "Allies", ["Ally"], 0, ["Coin Token"], []],
          ["Family of Inventors", "Allies", ["Ally"], 0, ["Coin Token"], []],
          ["Fellowship of Scribe", "Allies", ["Ally"], 0, ["Coin Token"], []],
          ["Forest Dwellers", "Allies", ["Ally"], 0, ["Coin Token"], []],
          ["Gang of Pickpockets", "Allies", ["Ally"], 0, ["Coin Token"], []],
          ["Island Folk", "Allies", ["Ally"], 0, ["Coin Token"], []],
          ["League of Bankers", "Allies", ["Ally"], 0, ["Coin Token"], []],
          ["League of Shopkeepers", "Allies", ["Ally"], 0, ["Coin Token"], ["Buy"]],
          ["Market Towns", "Allies", ["Ally"], 0, ["Coin Token"], []],
          ["Mountain Folk", "Allies", ["Ally"], 0, ["Coin Token"], []],
          ["Order of Astrologers", "Allies", ["Ally"], 0, ["Coin Token"], []],
          ["Order of Masons", "Allies", ["Ally"], 0, ["Coin Token"], []],
          ["Peaceful Cult", "Allies", ["Ally"], 0, ["Coin Token"], ["Trash"]],
          ["Plateau Shepherds", "Allies", ["Ally"], 0, ["Coin Token"], []],
          ["Trappers Lodge", "Allies", ["Ally"], 0, ["Coin Token"], []],
          ["Woodworkers Guild", "Allies", ["Ally"], 0, ["Coin Token"], []]
          ]

Traits = [["Cheap", "Plunder", ["Trait"], 0, [], []],
          ["Cursed", "Plunder", ["Trait"], 0, ["Loot", "Curse"], []],
          ["Fated", "Plunder", ["Trait"], 0, [], []],
          ["Fawning", "Plunder", ["Trait"], 0, [], []],
          ["Friendly", "Plunder", ["Trait"], 0, [], []],
          ["Hasty", "Plunder", ["Trait"], 0, [], []],
          ["Inherited", "Plunder", ["Trait"], 0, [], []],
          ["Inspiring", "Plunder", ["Trait"], 0, [], []],
          ["Nearby", "Plunder", ["Trait"], 0, [], []],
          ["Patient", "Plunder", ["Trait"], 0, [], []],
          ["Pious", "Plunder", ["Trait"], 0, ["Trash"], []],
          ["Reckless", "Plunder", ["Trait"], 0, [], []],
          ["Rich", "Plunder", ["Trait"], 0, [], []],
          ["Shy", "Plunder", ["Trait"], 0, [], []],
          ["Tireless", "Plunder", ["Trait"], 0, [], []]
          ]

Prophecies = [["Approaching Army", "Rising Sun", ["Prophecy"], 0, [], []],
              ["Biding Time", "Rising Sun", ["Prophecy"], 0, [], []],
              ["Bureaucracy", "Rising Sun", ["Prophecy"], 0, [], []],
              ["Divine Wind", "Rising Sun", ["Prophecy"], 0, [], []],
              ["Enlightenment", "Rising Sun", ["Prophecy"], 0, [], []],
              ["Flourishing Trade", "Rising Sun", ["Prophecy"], 0, [], []],
              ["Good Harvest", "Rising Sun", ["Prophecy"], 0, [], []],
              ["Great Leader", "Rising Sun", ["Prophecy"], 0, [], []],
              ["Growth", "Rising Sun", ["Prophecy"], 0, [], []],
              ["Harsh Winter", "Rising Sun", ["Prophecy"], 0, ["Debt"], []],
              ["Kind Emperor", "Rising Sun", ["Prophecy"], 0, [], []],
              ["Panic", "Rising Sun", ["Prophecy"], 0, [], []],
              ["Progress", "Rising Sun", ["Prophecy"], 0, [], []],
              ["Rapid Expansion", "Rising Sun", ["Prophecy"], 0, [], []],
              ["Sickness", "Rising Sun", ["Prophecy"], 0, ["Curse"], []]
              ]

Ways = [["Way of the Butterfly", "Menagerie", ["Way"], 0, [], []],
              ["Way of the Camel", "Menagerie", ["Way"], 0, ["Exile"], []],
              ["Way of the Chameleon", "Menagerie", ["Way"], 0, [], []],
              ["Way of the Frog", "Menagerie", ["Way"], 0, [], []],
              ["Way of the Goat", "Menagerie", ["Way"], 0, ["Trash"], []],
              ["Way of the Horse", "Menagerie", ["Way"], 0, [], []],
              ["Way of the Mole", "Menagerie", ["Way"], 0, [], []],
              ["Way of the Monkey", "Menagerie", ["Way"], 0, [], []],
              ["Way of the Mouse", "Menagerie", ["Way"], 0, [], []],
              ["Way of the Mule", "Menagerie", ["Way"], 0, [], []],
              ["Way of the Otter", "Menagerie", ["Way"], 0, [], []],
              ["Way of the Owl", "Menagerie", ["Way"], 0, [], []],
              ["Way of the Ox", "Menagerie", ["Way"], 0, [], []],
              ["Way of the Pig", "Menagerie", ["Way"], 0, [], []],
              ["Way of the Rat", "Menagerie", ["Way"], 0, [], []],
              ["Way of the Seal", "Menagerie", ["Way"], 0, [], []],
              ["Way of the Sheep", "Menagerie", ["Way"], 0, [], []],
              ["Way of the Squirrel", "Menagerie", ["Way"], 0, [], []],
              ["Way of the Turtle", "Menagerie", ["Way"], 0, [], []],
              ["Way of the Worm", "Menagerie", ["Way"], 0, ["Exile"], []]
              ]


Extras = [["Trash", "Basic"],
          ["Curse", "Basic"],
          ["Potion", "Basic"],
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
          ["Boon", "Nocturne"],
          ["Will-o-Wisp", "Nocturne"],
          ["Ghost", "Nocturne"],
          ["Hex", "Nocturne"],
          ["Imp", "Nocturne"],
          ["Lost in the Woods", "Nocturne"],
          ["Wish", "Nocturne"],
          ["Loot", "Plunder"],
          ["Sun Tokens", "Alchemy"],
          ["Minus Coin Token", "Alchemy"],
          ["Minus Two Cost Token", "Alchemy"],
          ["Estate Token", "Alchemy"],
          ["Trash Token", "Alchemy"],
          ["Shelters", "Basic"],
          ["Spoils", "Dark Ages"],
          ["Ruins", "Dark Ages"],
          ["Platnium", "Basic"],
          ["Colony", "Basic"],
          ["Island Mat", "Seaside"],
          ["Native Village Mat", "Seaside"],
          ["Embargo Token", "Seaside"],
          ["Exile", "Menagerie"],
          ["Horse", "Menagerie"]
          ]

Expansions = ["Basic", "Base", "Seaside", "Seaside2", "Alchemy", "Prosperity",
              "Prosperity2", "Dark Ages", "Adventures",  "Empires", "Nocturne",
              "Menagerie", "Allies", "Plunder", "Rising Sun"]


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
         [["Emma", 83], ["Josh", 72]]
         ]


##Riverboat set up DONE
##Obelisk set up DONE
##Approaching Army set up DONE
##Divine Wind set up
##Way of the Mouse

def NewGame(kingdoms=10,maxlandscapes=4,includeEvents=True,includeLandmarks=True,includeTraits=True,includeWays=True):
    
    picked = random.sample(Kingdom, kingdoms)
    bonus = []
    bonusTracker = []
    landscapes = PickExtras(maxlandscapes+1,e=includeEvents,l=includeLandmarks,t=includeTraits)
    extras = []
    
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
            
    r1 = random.randint(0, kingdoms+1)
    r2 = random.randint(0, kingdoms+1)
    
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
            
    for expand in Expansions:
        flag = False
        for p in picked:
            if p[1] == expand:
                if not flag:
                    print(expand+":")
                    flag = True
                if p[0] != "Riverboat":
                    print(p[0])
                else:
                    riverIndex = bonusTracker.index("Riverboat")
                    print(p[0]+" ("+bonus[riverIndex][0]+")")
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
                    
                elif l[0] == "Obelisk":
                    ObeliskFlag = True
                    while ObeliskFlag:
                        obelisked = random.choice(picked)
                        if "Action" in obelisked[2]:
                            if obelisked not in traitors:
                                print(l[0]+" (Landmark, "+obelisked[0]+")")
                                ObeliskFlag = False
                elif l[0] == "Way of the Mouse":
                    mouseIndex = bonusTracker.index("Mouse")
                    print(l[0]+"(Way, "+bonus[mouseIndex][0]+")")
                else:
                    print(l[0] + " ("+l[2][0]+")")
        for e in extras:
            if e[1] == expand:
                if not flag:
                    print(expand+":")
                    flag = True
                print(e[0] + " (Extra)")
        if flag:
            print()
        
def PickExtras(expected=5,e=True,l=True,t=True,w=True): #Currently has equal odds to get 0 to expected-1 event-like things
    extras = []
    options = []
    if e:
        options += Events
    if l:
        options += Landmarks
    if t:
        options += Traits
    if w:
        options += Ways

    count = 0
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

def imageGrid(grid):
    rows = []
    for row in grid:
        rows.append(hImage(row))
    return wImage(rows)

tests = []

while len(tests) < 10:
    ranTest = random.choice(Kingdom)
    while len(ranTest) < 7:
        ranTest = random.choice(Kingdom)
    tests.append(ranTest[-1])
    
#print(tests)

imgs = [Image.open(urllib.request.urlopen(url)) for url in tests]
imgs = [imgs[:len(imgs)//2],imgs[len(imgs)//2:]]

full = imageGrid(imgs)
full.show()










