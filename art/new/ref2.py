import en,os,soundfile as sf
V={'kni':("A posh middle-aged knight, deep warm voice, very clear slow diction, proud and grand British accent","Out of my way, beast. My horse has no brakes. I am Sir Kalpakis, and I have never, ever fallen off."),
'thf':('A sly young thief, quick low whispery male voice, cheeky London accent, amused',"Don't mind me. The door was unlocked. It is now. Thank you very much, no receipt needed."),
'bar':('A theatrical showman bard, bright warm tenor, big stage presenter voice, joyful',"Ladies and gentlemen, good evening! All together now, clap your hands! And this one goes out to the living."),
'hun':('A gruff old hunter, very low gravelly voice, calm and dry, rural accent',"Quiet. Fresh tracks. Huge ones. Thirty years I have been hunting, and I have never seen one like that."),
'kam':('A crazy cheerful young man, high manic voice, giggling, breathless with excitement',"Who wants fireworks? The fuse is a bit short! Make room, everyone, lots of room! It's my first time! And my last!")}
for k,(d,t) in V.items():
    if k in('kni','thf','bar')or os.path.exists(f'ref_{k}.wav'):continue
    w=en.m.generate(text=f'({d}){t}',cfg_value=2.0,inference_timesteps=10);sf.write(f'ref_{k}.wav',w,en.m.tts_model.sample_rate);print(k,len(w)/en.m.tts_model.sample_rate,flush=True)
