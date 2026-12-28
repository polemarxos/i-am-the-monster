import en,soundfile as sf,os
V={'the':("A proud young Greek hero, clear ringing baritone, heroic theatre actor, slightly vain, British accent","I am Theseus. I know my way around a maze. Hold the end of the thread, and please, do not ask questions."),
'per':("A cocky flying young hero, light bright quick male voice, playful and arrogant, British accent","I am Perseus. I only want your head. Do not look at me. Look at the shield. There. Beautiful, isn't it?"),
'her':("A giant strongman, extremely deep booming rough bass voice, loud, simple, good humoured","I am Heracles! Twelve labours! You are number thirteen! Who wants his ribs broken? Ha! Good!"),
'vil':("A panicking middle-aged farmer, nasal high worried voice, country accent, out of breath","Run! Leave the chickens! It is coming, it is coming! My house, I painted it yesterday! Take the neighbour!"),
'vig':("A very old village grandmother, thin creaky shaky warm female voice, scolding and loving","I know you! I know your mother too! You stepped on my flowers. And I had just mopped. Sit down, I will make you a pie."),
'ody':("A clever middle-aged sailor king, smooth low sly storyteller voice, warm and ironic, British accent","My name is Nobody. I am just passing through, on my way home. I have been on my way home for ten years.")}
for k,(d,t) in V.items():
    if os.path.exists(f'ref_{k}.wav'):continue
    w=en.m.generate(text=f'({d}){t}',cfg_value=2.0,inference_timesteps=10);sf.write(f'ref_{k}.wav',w,en.m.tts_model.sample_rate);print(k,len(w)/en.m.tts_model.sample_rate,flush=True)
