import en,soundfile as sf,os
V={'bas':("A fat pompous old king, wheezy loud high-pitched indignant voice, spoiled and offended","I am the King! Who left the gate open? In my castle we knock before we come in! Guards! Whoever is left!"),
'dig':("A mighty Greek border warrior, very deep warm rough heroic voice, folk singer, proud","I am Digenis. I guard the border. I wrestled Death on the marble floor for three days, and you are only the warm-up."),
'zet':("A light airy young man, breezy fast playful high tenor voice","I am Zetes, son of the North Wind. Hold on to your hats. I chase anything that flies, from above!"),
'mdi':("A dangerous elegant woman, low silky cold voice, slow, ironic, sinister smile","I am Medea. Do not drink anything I give you. I remember everything. A little more, for flavour."),
'vid':("A huge silent Norse man, extremely deep slow flat monotone voice, few words","Vidar. I do not talk much. Look at the shoe. Done. That hurt. Slightly."),
'bru':("A cheerful Czech knight, round jolly baritone voice, friendly, Slavic accent","I am the knight of Prague. The lion is parking. I have a magic sword. Let us get a beer, Prague is buying!"),
'mom':("An energetic adult Japanese folk hero in his thirties, bright loud shouting voice, earnest","I was born in a peach. Do not laugh! I have a dog, a monkey and a pheasant. For grandma and grandpa!"),
'rai':("A refined samurai lord, calm quiet precise low voice, dry humour, Japanese accent","I once cut down a spider as tall as a house. Lovely lady. How many legs was it again? I am already behind you."),
'zho':("A thundering Chinese opera demon hunter, rough theatrical growling bass voice","Demon hunter! Do not let the beard scare you. I am painted on a thousand doors. Out, demon! Mind the hat!"),
'ros':("A giant Persian champion, grand rolling epic storyteller bass voice, boastful","I have done seven labours. You are the eighth. My horse killed a lion while I slept. Write it in letters of gold!"),
'stn':("A soft-spoken bookish Egyptian prince, precise whispery middle voice, pedantic librarian","Prince and librarian. Quiet, please. I stole the book. It was overdue. Do not crease the pages. Page forty-two."),
'iva':("A naive good-hearted Russian fairy tale prince, warm clear tenor voice, slight Russian accent","They told me not to turn right. I turned right. The wolf warned me. I did not listen. And we lived happily ever after!"),
'hei':("An old African trickster hero, warm raspy laughing storyteller voice, relaxed","I have died many times. You get used to it. I have a grave on every road. Take your pick. See you around."),
'unp':("A young athletic Central American ball player, quick cocky street voice, laughing","I played ball with the lords of the underworld. I won. My twin is coming. He is probably late. Foul! Referee!"),
'beo':("A loud hearty Viking-like warrior, booming gravelly voice, drunk at a feast, laughing","They say you eat people. I eat a lot too. I left the last one without an arm. Tonight we sing!"),
'tel':("A calm Swiss mountain archer, dry measured middle-aged voice, very serious","Put this apple on your head. I never miss. Ask my son. He still has his head. Who wants an apple?"),
'gsr':("A Tibetan epic king, chanting resonant nasal baritone voice, majestic and slow","My song lasts a hundred days. Have a seat. I have cleared the demons from every mountain. Yours is left.")}
for k,(d,t) in V.items():
    if os.path.exists(f'ref_{k}.wav'):continue
    w=en.m.generate(text=f'({d}){t}',cfg_value=2.0,inference_timesteps=10);sf.write(f'ref_{k}.wav',w,en.m.tts_model.sample_rate);print(k,len(w)/en.m.tts_model.sample_rate,flush=True)
