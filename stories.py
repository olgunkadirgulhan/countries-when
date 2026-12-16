"""Countryball Chaos hikâyeleri: gerçek, zararsız, komik tarih olayları (2026-12-16). Kural: güncel siyaset, savaş suçu, din YOK;
her cümle doğrulanabilir bilgi. who: (ülke, ruh hali, balon, hareket)."""
import balls as ENGINE

STYLE = dict(voice='bm_george', speed=1.1, band=(20, 18, 35, 185), accent=(255, 230, 60), big=(255, 90, 70))


def B(say, bg, who=(), **k): return dict(say=say, bg=bg, who=list(who), **k)


STORIES = [
 dict(id='whisky_war', q='WHY DID THESE TWO FIGHT WITH WHISKY?', title='Canada and Denmark Fought a War With Whisky 🥃', tags=['whisky war', 'hans island', 'canada', 'denmark'], beats=[
  B("Two countries fought over this tiny rock for decades. Their weapon? Alcohol.", 'snow', [('CA', 'angry', ''), ('DK', 'angry', '')], prop='🪨'),
  B("In 1984, Canada put a flag on Hans Island, and left a bottle of whisky.", 'snow', [('CA', 'cool', 'MINE NOW!')], big='1984', prop='🥃'),
  B("Denmark removed the flag, and left its own bottle, with a note: welcome to the Danish island.", 'snow', [('DK', 'happy', 'WELCOME!', 'jump')], prop='🍾'),
  B("They kept swapping flags and bottles for years. Nobody got hurt.", 'night', [('CA', 'happy', ''), ('DK', 'love', 'CHEERS!')], prop='🍻', sfx='gulp'),
  B("In 2022, they finally split the rock in half. Now Canada and Denmark share a land border.", 'sun', [('CA', 'happy', 'DEAL!'), ('DK', 'happy', '')], big='2022', prop='🤝'),
  B("Was this the politest war ever?", 'sun', [('CA', 'love', ''), ('DK', 'love', '')], cta='YES OR NO?')]),
 dict(id='dagen_h', q='WHY DID ALL OF SWEDEN SWITCH SIDES OVERNIGHT?', title='The Night Sweden Switched Sides of the Road 🚗', tags=['sweden', 'dagen h', 'driving'], beats=[
  B("One morning, every driver in Sweden had to switch to the other side of the road.", 'city', [('SE', 'shock', 'WAIT, WHAT?!', 'shake')], prop='🚗'),
  B("Swedes drove on the left. But their neighbours Norway and Finland drove on the right.", 'city', [('NO', 'cool', ''), ('SE', 'normal', ''), ('FI', 'cool', '')]),
  B("So on September third, 1967, at five in the morning, all traffic stopped.", 'night', [('SE', 'shock', 'FREEZE!')], big='5 AM', prop='🛑'),
  B("Everyone slowly rolled to the right side. Then they waited, and drove on.", 'city', [('SE', 'shiver', 'VERY... SLOWLY', 'run')], prop='🚙'),
  B("Around 360,000 road signs had to be changed, most of them in a single day.", 'city', [('SE', 'sleepy', '')], big='360,000', prop='🚧'),
  B("Could your country do this without chaos?", 'sun', [('SE', 'happy', 'WE DID IT!', 'jump')], cta='WHICH COUNTRY?')]),
 dict(id='syrup_heist', q='HOW DO YOU STEAL 3,000 TONS OF SYRUP?', title='The $18 Million Maple Syrup Heist 🍁', tags=['canada', 'maple syrup', 'heist'], beats=[
  B("Someone stole eighteen million dollars from Canada. In maple syrup.", 'market', [('CA', 'cry', 'MY SYRUP!')], big='$18M', prop='🍁'),
  B("Quebec keeps a giant emergency reserve of syrup, in thousands of barrels.", 'market', [('CA', 'cool', 'JUST IN CASE')], prop='🛢️'),
  B("Thieves rented space in the same warehouse. They emptied the barrels, and filled some with water.", 'night', [('CA', 'sleepy', '')], prop=['🚚', '💧']),
  B("In 2012, an inspector climbed the stack, and a barrel wobbled. It was empty.", 'market', [('CA', 'shock', 'EMPTY?!', 'shake')], big='2012', sfx='bonk'),
  B("About three thousand tons were gone. Police arrested the gang, and the leader went to prison.", 'city', [('CA', 'angry', 'GOT YOU!')], big='3,000 TONS', prop='🚔'),
  B("What would thieves steal from your country?", 'park', [('CA', 'love', '')], prop='🥞', cta='TELL ME!')]),
 dict(id='mountain_gift', q='WHY DID NORWAY WANT TO GIVE AWAY A MOUNTAIN?', title='Norway Tried to Gift Finland a Mountain 🎁', tags=['norway', 'finland', 'halti'], beats=[
  B("What do you give a country that turns one hundred? Norwegians had an idea: a mountain.", 'snow', [('FI', 'happy', ''), ('NO', 'happy', 'A MOUNTAIN!')], prop='🎁'),
  B("Finland's highest point is on the side of Mount Halti. The real top is in Norway.", 'snow', [('FI', 'cry', 'SO CLOSE...')], prop='🏔️'),
  B("Moving the border by about forty meters would give Finland its own summit.", 'snow', [('NO', 'cool', 'TAKE IT!'), ('FI', 'shock', '')], big='40 METERS'),
  B("Thousands of people loved the idea, on both sides.", 'party', [('NO', 'love', ''), ('FI', 'love', '', 'jump')], prop='👍'),
  B("But in 2016 Norway's prime minister said no. The constitution does not allow giving land away.", 'office', [('NO', 'cry', 'SORRY, FINLAND')], big='2016', prop='📜'),
  B("Best birthday gift that never happened?", 'snow', [('FI', 'happy', ''), ('NO', 'happy', '')], prop='🎂', cta='WHAT WOULD YOU GIFT?')]),
 dict(id='penguin', q='WHY DID NORWAY MAKE A PENGUIN A GENERAL?', title='This Penguin Is a General in Norway\'s Guard 🐧', tags=['norway', 'nils olav', 'penguin', 'scotland'], beats=[
  B("This penguin outranks most soldiers in Norway.", 'snow', [('NO', 'cool', 'SALUTE!')], prop='🐧'),
  B("He lives at Edinburgh Zoo, and his name is Sir Nils Olav.", 'park', [('GB', 'happy', 'OUR PENGUIN!')], prop='🐧'),
  B("In 1972 the Norwegian King's Guard visited the zoo, and adopted a penguin as their mascot.", 'park', [('NO', 'love', ''), ('GB', 'happy', '')], big='1972', prop='🐧'),
  B("The name passes from penguin to penguin, and so does the rank. In 2008 he was knighted.", 'stadium', [('NO', 'happy', 'ARISE, SIR NILS!')], big='2008', prop=['🐧', '⚔️']),
  B("In 2023 he became a major general.", 'stadium', [('GB', 'shock', 'GENERAL?!', 'jump'), ('NO', 'cool', '')], big='2023', prop='🎖️'),
  B("Which animal should lead your army?", 'park', [('NO', 'happy', ''), ('GB', 'happy', '')], prop='🐧', cta='COMMENT IT!')]),
 dict(id='farmer_border', q='HOW DID A FARMER MAKE BELGIUM BIGGER?', title='A Belgian Farmer Moved the Border With France 🚜', tags=['belgium', 'france', 'border'], beats=[
  B("In 2021, Belgium got bigger. By accident.", 'park', [('BE', 'shock', '', 'grow'), ('FR', 'angry', 'EXCUSE ME?')], big='2021'),
  B("A two hundred year old stone marked the border with France. It was in the way of a farmer's tractor.", 'park', [('BE', 'angry', 'MOVE, ROCK!')], prop='🚜'),
  B("So the farmer just moved the stone, more than seven feet into France.", 'park', [('BE', 'cool', 'MUCH BETTER')], big='7.5 FEET', prop='🪨'),
  B("A local history fan noticed, and both countries had to deal with it.", 'office', [('FR', 'shock', 'MY LAND!', 'shake'), ('BE', 'shiver', '')], prop='🗺️'),
  B("Nobody got angry. The Belgian mayor joked that his town was bigger now, and the stone had to go back.", 'sun', [('BE', 'happy', ''), ('FR', 'happy', 'MERCI!')], prop='🤝'),
  B("Would you have noticed?", 'park', [('BE', 'cool', ''), ('FR', 'cool', '')], cta='YES OR NO?')]),
 dict(id='wrong_turn', q='HOW DO YOU INVADE A COUNTRY BY ACCIDENT?', title='Switzerland Invaded a Country by Accident 🇨🇭', tags=['switzerland', 'liechtenstein'], beats=[
  B("In 2007, the Swiss army marched into another country. By mistake.", 'night', [('CH', 'cool', 'LEFT, RIGHT...', 'run')], big='2007'),
  B("About 170 soldiers were training at night, in terrible weather.", 'rain', [('CH', 'shiver', '')], big='170', prop='🥾'),
  B("They took a wrong turn, and walked more than a mile into Liechtenstein.", 'rain', [('CH', 'normal', 'WHERE ARE WE?')], prop='🧭'),
  B("There was no fence, and nobody stopped them. When they noticed, they quietly went home.", 'rain', [('CH', 'shock', 'OOPS.', 'leave')], prop='🤫'),
  B("Switzerland said sorry. Liechtenstein had not even noticed.", 'sun', [('CH', 'cry', 'WE ARE SO SORRY!')], prop='💐'),
  B("Most polite invasion ever?", 'sun', [('CH', 'love', '')], cta='YES OR NO?')]),
 dict(id='early_train', q='WHY DID JAPAN APOLOGIZE FOR 20 SECONDS?', title='Japan Apologized Because a Train Left 20 Seconds Early 🚄', tags=['japan', 'train', 'tsukuba express'], beats=[
  B("A train company in Japan said sorry to the whole country. For twenty seconds.", 'city', [('JP', 'cry', 'SO SORRY!')], big='20 SEC', prop='🚄'),
  B("In November 2017, a train near Tokyo should leave at 9:44 and forty seconds.", 'city', [('JP', 'calm', 'ON TIME.')], big='9:44:40', prop='⏱️'),
  B("It left at 9:44 and twenty seconds. The crew had not checked the timetable.", 'city', [('JP', 'shock', 'TOO EARLY!', 'shake')], big='9:44:20'),
  B("No passenger complained. The next train came four minutes later.", 'city', [('JP', 'cry', ''), ('US', 'shock', "THAT'S IT?!")], prop='🚉'),
  B("The company still published an official apology, and it went around the world.", 'night', [('GB', 'cry', "MINE'S 2 HOURS LATE"), ('JP', 'normal', '')], prop='📰'),
  B("How late are the trains in your country?", 'city', [('JP', 'happy', '')], prop='🚄', cta='BE HONEST!')]),
 dict(id='eiffel_sale', q='WHO SOLD THE EIFFEL TOWER?', title='The Man Who Sold the Eiffel Tower 🗼', tags=['france', 'eiffel tower', 'victor lustig'], beats=[
  B("In 1925, a man sold the Eiffel Tower. He did not own it.", 'city', [('FR', 'shock', 'MY TOWER?!', 'shake')], big='1925'),
  B("Victor Lustig read in a newspaper that the tower was expensive to repair.", 'office', [('FR', 'cry', 'SO MUCH RUST')], prop='📰'),
  B("He pretended to be a government official, and invited scrap metal dealers to a fancy hotel.", 'party', [('FR', 'cool', 'TOP SECRET!')], prop='🎩'),
  B("One dealer paid him. Lustig took the money, and escaped to Austria.", 'airport', [('AT', 'shock', 'WHO ARE YOU?')], prop='💰'),
  B("The victim was too embarrassed to call the police. So Lustig came back, and tried it again.", 'city', [('FR', 'angry', 'AGAIN?!', 'jump')], prop='🚓'),
  B("What would you pay for the Eiffel Tower?", 'city', [('FR', 'happy', '')], prop='💶', cta='MAKE AN OFFER!')]),
 dict(id='spaghetti', q='WHY DID BRITAIN THINK SPAGHETTI GROWS ON TREES?', title='When Britain Believed Spaghetti Grows on Trees 🍝', tags=['uk', 'april fools', 'spaghetti harvest', 'bbc'], beats=[
  B("In 1957, many people in Britain believed that spaghetti grows on trees.", 'living', [('GB', 'happy', 'FASCINATING!')], big='1957', prop='🍝'),
  B("The BBC showed a Swiss family picking long spaghetti from the branches.", 'park', [('CH', 'cool', 'GOOD HARVEST!')], prop=['🌳', '🍝']),
  B("Back then, spaghetti was still exotic in Britain. Few people knew how it was made.", 'kitchen', [('GB', 'normal', 'IS IT A FRUIT?'), ('IT', 'shock', '')]),
  B("Viewers called to ask how to grow their own spaghetti tree.", 'living', [('GB', 'happy', 'I WANT ONE!', 'jump')], prop='☎️', sfx='ring'),
  B("It was April first. One of the greatest TV pranks ever.", 'party', [('IT', 'angry', 'MAMMA MIA!', 'shake'), ('GB', 'cry', '')], big='APRIL 1'),
  B("Would you have believed it?", 'kitchen', [('IT', 'happy', ''), ('GB', 'love', '')], prop='🍝', cta='BE HONEST!')]),
 dict(id='tulip_thanks', q='WHY DOES CANADA GET TULIPS EVERY YEAR?', title='Why the Netherlands Sends Canada Tulips Every Year 🌷', tags=['netherlands', 'canada', 'tulips', 'ottawa'], beats=[
  B("Every single year, the Netherlands sends thousands of tulips to Canada. Here is why.", 'park', [('NL', 'happy', 'FOR YOU!'), ('CA', 'love', '')], prop='🌷'),
  B("During the second world war, the Dutch princess Juliana lived safely in Ottawa.", 'snow', [('CA', 'calm', "YOU'RE SAFE HERE")], prop='👑'),
  B("In 1943 she had a baby. To be a Dutch princess, the baby could not be born as a Canadian.", 'night', [('NL', 'shock', 'UH OH...')], big='1943', prop='👶'),
  B("So Canada declared that her hospital rooms were not part of Canada for that time.", 'night', [('CA', 'cool', 'PROBLEM SOLVED')], prop='🏥'),
  B("After the war, the Netherlands said thank you with one hundred thousand tulips. And never stopped.", 'sun', [('NL', 'love', 'DANK JE!', 'jump'), ('CA', 'cry', '')], big='100,000', prop='🌷'),
  B("Is this the sweetest friendship on Earth?", 'park', [('NL', 'love', ''), ('CA', 'love', '')], prop='🌷', cta='YES OR NO?')]),
 dict(id='pisa', q='WHY DID ITALY STOP FIXING ITS TOWER?', title='Why Italy Kept the Tower of Pisa Crooked 🏛️', tags=['italy', 'pisa', 'leaning tower'], beats=[
  B("Italy could have made the Tower of Pisa straight. It chose not to.", 'sun', [('IT', 'cool', 'I LIKE IT LIKE THIS', 'shake')]),
  B("By 1990 the tower leaned so far that it had to close. Experts feared it would fall.", 'rain', [('IT', 'shock', 'NO NO NO!', 'shake')], big='1990', prop='🚫'),
  B("Engineers slowly removed soil from under the high side, so the tower sank back a little.", 'park', [('IT', 'calm', 'GENTLY...')], prop='🚜'),
  B("It moved back by about one and a half feet.", 'park', [('IT', 'happy', 'STOP! PERFECT!')], big='1.5 FEET'),
  B("In 2001 it opened again. Safe, but still crooked, because that is why everyone comes.", 'sun', [('US', 'love', 'PHOTO TIME!'), ('IT', 'cool', '')], big='2001', prop='📸'),
  B("Straight or crooked?", 'sun', [('IT', 'happy', '')], prop='📐', cta='VOTE NOW!')]),
 dict(id='tulip_mania', q='HOW COULD ONE FLOWER COST AS MUCH AS A HOUSE?', title='When One Tulip Cost as Much as a House 🌷', tags=['netherlands', 'tulip mania', 'economics'], beats=[
  B("In 1637, one flower bulb in the Netherlands could cost as much as a house.", 'market', [('NL', 'shock', 'ONE FLOWER?!')], big='1637', prop='🌷'),
  B("Tulips were new, rare, and fashionable. Everybody wanted the striped ones.", 'park', [('NL', 'love', 'SO PRETTY!')], prop='🌷'),
  B("People traded bulbs in taverns, while the flowers were still in the ground.", 'night', [('NL', 'happy', 'SOLD!', 'jump'), ('DE', 'shock', '')], prop='💰'),
  B("Then, in February, buyers stopped showing up. Prices collapsed within days.", 'rain', [('NL', 'cry', 'ANYONE? PLEASE?', 'shrink')], prop='📉'),
  B("It is remembered as one of the first price bubbles in history.", 'office', [('NL', 'calm', 'LESSON LEARNED')], prop='🫧'),
  B("What is the new tulip today?", 'market', [('NL', 'cool', ''), ('US', 'shiver', '')], cta='COMMENT IT!')]),
 dict(id='tree_day', q='HOW DO YOU PLANT 50 MILLION TREES IN A DAY?', title='India Planted Almost 50 Million Trees in One Day 🌳', tags=['india', 'trees', 'world record'], beats=[
  B("In 2016, one state in India planted almost fifty million trees. In one day.", 'park', [('IN', 'cool', 'WATCH THIS')], big='50 MILLION', prop='🌳'),
  B("Around eight hundred thousand volunteers joined in. Students, farmers, office workers, everybody.", 'park', [('IN', 'happy', 'GRAB A SHOVEL!', 'run')], big='800,000', prop='🌱'),
  B("They planted along roads, railways, and on public land.", 'sun', [('IN', 'happy', '', 'jump')], prop=['🌱', '🌳']),
  B("It beat the old record by a lot.", 'stadium', [('IN', 'love', 'RECORD!'), ('GB', 'shock', '')], prop='🏆'),
  B("Not every little tree survives. But the idea spread, and bigger planting days followed.", 'rain', [('IN', 'calm', 'GROW, LITTLE ONE')], prop='🌱'),
  B("How many trees could your country plant?", 'park', [('IN', 'happy', '')], prop='🌳', cta='TAKE A GUESS!')]),
]
