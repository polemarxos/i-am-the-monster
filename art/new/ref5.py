import en,soundfile as sf,os
V={'zeus':("A gigantic old king of the gods, thunderous booming deep bass voice, slow, majestic, angry","I am Zeus. You looked smaller from up here. You ate my heroes. Lightning! And another! Burn what is left."),
'pose':("A giant sea god, very deep gurgling roaring rough bass voice, wild and furious","I am Poseidon! I smelled blood from the sea floor. What was born of the sea goes back to the sea!"),
'hade':("The god of the dead, extremely deep cold calm whispering bass voice, dry and bored","I am Hades. Usually they come to me. You have been sending me a lot of work lately. Interesting."),
'odin':("An ancient one-eyed Norse god, deep gravelly weary wise old voice, slow storyteller","I am Odin. I gave an eye to see the end. It was not you. My ravens told me what you did."),
'ra':("An Egyptian sun god, resonant noble deep echoing voice, solemn and proud","I am Ra. Do not look straight at me. Every night I beat a monster. Tonight it is you. Sunrise!"),
'peru':("A huge Slavic thunder god, loud shouting rough bear-like voice, thick Slavic accent, jolly rage","I am Perun! I brought my axe and no patience. Thunder! My beard! I braided it for three days!"),
'athe':("A powerful goddess of war, low firm clear female voice, cold, intelligent, commanding","I am Athena. I thought about you carefully before I came. Strategy, not strength. It was obvious from the start."),
'hera':("A furious queen goddess, mature regal deep female voice, icy, jealous and theatrical","I am Hera. I raised the monsters, and I will put them away. The dress! Look what you did to the dress!"),
'kuku':("A giant feathered serpent god, hissing deep raspy slithering voice, slow and menacing","Kukulkan. Feathers, scales, and a lot of teeth. Twice a year I come down the stairs. Today I came for you."),
'typh':("A colossal ancient monster, the deepest possible rumbling growling demonic bass voice, very slow, volcanic, fatherly and terrifying","You came, my child. You have grown. I could smell their blood through the mountain. I taught them fire. Now you are the father of them all."),
'xar':("Death himself, an extremely deep hollow calm dry whispering bass voice, very slow, polite, bored and terrifying, long pauses","You came on your own two feet. That is rare. Everybody comes down here. Nobody ever knocks. One coin, please. Do not take it personally.")}
for k,(d,t) in V.items():
    if os.path.exists(f'ref_{k}.wav'):continue
    w=en.m.generate(text=f'({d}){t}',cfg_value=2.0,inference_timesteps=10);sf.write(f'ref_{k}.wav',w,en.m.tts_model.sample_rate);print(k,len(w)/en.m.tts_model.sample_rate,flush=True)
