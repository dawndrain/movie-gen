# SKYLIGHT — animatic spec (single source of truth).
# Sci-fi exploration of bipolar, from Dawn's scriptment in script.md.
# The color-grade roadmap (phases A-G) is the film's regulator and is
# applied PROGRAMMATICALLY at assembly (ffmpeg eq/saturation per shot),
# not baked into frames: frames generate in one neutral cinematic look so
# the drift stays continuous and scene 14's replay is literally the same
# frame regraded. The compound hum / silence-at-the-line sound map lives
# in the ambience marks. Dialogue verbatim from the scriptment; connective
# lines written to match its register.

# speaker -> voice_id. PROVISIONAL — filled by make_voices.py adoption;
# see auditions.html for the director to recast (re-TTS is cheap).
CAST = {
    "g":    "MSyYEdiadnWytjVBujoF",   # skylight_gf_sunlit (preview 2 — DIRECTOR PICK 2026-08-06)
    "ray":  "BcJMy2AClTYRAgDaPpgz",   # Cooper — REAL voice (ElevenLabs Voice Library professional clone), DIRECTOR PICK 2026-09-05 over Stokes; old designed ray_easy = mIi1X3rFVv9mjpl1zBbm
    "m201": "Ywx73KsvnkUGJ617j7jQ",   # skylight_m201_level (preview 2, 172 Hz)
    "oper": "H5094FyH2BhX5ZHkI5HB",   # skylight_oper_gentle (preview 0, 103 Hz)
    "h22":  "RvAXXkoYRxLdxhM2OX45",   # skylight_h22_flat (preview 1, 94 Hz)
    "g07":  "z3fmaJteGIL2W9Qth6jc",   # skylight_g07_thin (preview 2, 205 Hz)
}

# Grade phases, applied at assembly. (sat, bright, contrast, gamma)
# Phase A neutral-institutional (0.35 -> 0.50 on the director's 2026-09-05
# note: 'still all gray'; B1/F moved with it to keep the drift monotonic);
# C oversaturated/hot; D crushed+contrasty; F below A; G warm settled. See make_animatic.py grade_vf().
PHASES = {
    "A": dict(sat=0.50, con=0.92, bri=0.00, gam=1.00, warm=0.0),
    "B1": dict(sat=0.65, con=0.96, bri=0.00, gam=1.00, warm=0.02),
    "B2": dict(sat=0.80, con=1.00, bri=0.01, gam=1.02, warm=0.04),
    "C1": dict(sat=1.15, con=1.05, bri=0.03, gam=1.05, warm=0.06),
    "C2": dict(sat=1.35, con=1.08, bri=0.06, gam=1.08, warm=0.08),
    "D": dict(sat=0.30, con=1.25, bri=-0.06, gam=0.92, warm=-0.04),
    "E": dict(sat=0.35, con=1.15, bri=-0.04, gam=0.95, warm=-0.05),
    "F": dict(sat=0.25, con=0.85, bri=-0.02, gam=0.98, warm=-0.02),
    "G": dict(sat=1.00, con=1.00, bri=0.01, gam=1.02, warm=0.05),  # raw + warm (director 2026-09-05)
    "FULL": dict(sat=1.00, con=1.00, bri=0.00, gam=1.00, warm=0.0),
}

# shot -> phase. "FULL" = ungraded (the skylight/flower leak shots, where
# the saturated element is IN the frame against a gray-prompted world).
ORDER = [
    # ACT ONE — the compound (phase A)
    "a01_lockstep",      # god-shot corridor column
    "a02_blade",         # the light blade crosses; hits his eye
    "a03_skylight",      # KEY SHOT: up the shaft, blue — FULL leak
    "a04_stream",        # the stream routes around him (motif #1)
    "a04b_macro",        # Severance nod: she walks past MACRODATA REFINEMENT
    "a04c_micro",        # ...and MICRODATA REFINEMENT
    "a04d_meso",         # ...and turns in at MESODATA REFINEMENT (hers)
    "a05_drawer",        # eeee-onk discovery
    "a06_drawer_wide",   # forty workers, one man conducting a drawer
    "a07_weed",          # the yellow flower — FULL leak
    "a08_breakroom",     # evangelizing; "log that, maintenance will grease it"
    "a09_office",        # M-201: 38 minutes; "come here first"
    "a10_radiant",       # he agrees radiantly; her flicker
    "a11_bunk",          # skin crawling at regulation angle
    "a12a_sneak",        # sneaking out through the dim wing
    "a12_perimeter",     # KEY SHOT: boots at the line; heart pounding
    "a13_crossing",      # steps over; hum AND music cut dead; the "oh"
    "a13b_run",          # giddy lightness; runs beaming toward the trees
    # ACT TWO — the city (phases B->C)
    "b01_citynight",     # montage: window colors, sign, steam, cat
    "b02_dawnwalk",      # sky gray->gold->rose; uphill
    "b03_iris",          # she turns; backlit copper hair
    "b04_beautiful",     # "the most beautiful thing I have ever seen"
    "b05_seemore",       # "say more" — he complies literally
    "b06_lookedup",      # "I looked up." / her beat: being seen lands
    "b07_tree",          # the tree can't decide; first ping back
    "b08_hand",          # she takes his hand; "come on, unit"
    "b09_oranges",       # market; the name escalation begins
    "b09b_taste",        # street food; her concept of food dies and is reborn
    "b09c_silk",         # the fabric stall; "FEEL this" — the scarf's origin
    "b10_plaza",         # PLANT: pigeon speech; father rotates daughter away
    "b10b_couch",        # night one: the couch; "I'm not going back there"
    "b11_streetlamp",    # 3 AM: talking to the light
    "b12_pages",         # "I started writing it down."
    "b13_more",          # day two: vendors, cop, souring in background
    "b13b_air",          # tasting the fresh air itself; breeze on skin
    "b13c_song",         # singing while walking — crystalline (or so it sounds)
    "b14_fivelight",     # 7 AM: "the light does a thing at five"
    "b15_notgoing",      # "I'm not going back." — the plan pours out
    "b16_reading",       # evening: he reads the pages; hand over mouth
    "b16b_names",        # INSERT: three names atop the title page
    "b17_sitdown",       # the bender speech
    "b18_promise",       # "will you do it for me?" — yes
    # THE CLICK (phase C -> D in one location)
    "c01_sleepless",     # matching her breathing and failing
    "c02_click",         # the room, without changing, changes
    "c03_replay",        # the plaza REGRADED — b10's frame, cold
    "c04_cascade",       # the faces: market woman, cop, Iris laughing less
    "c04b_songreplay",   # the song again — her real voice, dry, centered
    # ACT THREE — the return (phase E)
    "d01_floor",         # dawn; on the floor beneath the window
    "d01b_uniform",      # the uniform goes back on; sundress folded
    "d02_goback",        # "I need to go back to work."
    "d03_walkback",      # she walks him; stops at the grass edge
    "d04_threshold2",    # boots at the line, reversed; looks back once
    "d05_stepover",      # steps over; the hum returns
    "d06_flower2",       # passes the flower; keeps walking
    "d07_missed",        # M-201: "four days, seven hours, twelve minutes"
    "d07b_tag",          # INSERT: the LUMINARA nametag; M-201 softens
    "d08_regulator",     # the fault explained
    "d09_notmonsters",   # "we are not monsters" / the walking away
    "d10_pressed",       # PAYOFF: the pressed flower under the glass
    "d11_seventeen",     # "...and seventeen minutes."
    # ROOM 12 (phases E -> F -> black -> G)
    "e01_room12",        # the chair; straps; "a settling"
    "e02_drain",         # color drains below phase A
    "e03_black",         # POV black; the sobbing
    "e04_dialback",      # "that's too much, isn't it. Let's dial that back."
    "e05_settled",       # the world comes back up; the operator is a person
    # CODA (phase G)
    "f01_drawer2",       # eeee-onk; small complete smile
    "f02_breakroom2",    # the sign-error story; friends laugh
    "f02b_lucy",         # "call me Lucy" — taken perfectly in stride
    "f02c_call",         # videocall: seven to nine... p.m.
    "f03_stream2",       # the stream routes around him easily now
    "f04_skylight2",     # up the shaft, blue as ever — the world kept it
    # EPILOGUE — the date (phase G)
    "g01_karaoke",       # same voice, loved; "the right amount of notes"
    "g02_goodnight",     # his car at the line; she steps over EASILY
    "g03_bed",           # sleep comes back; the poster is just a sun
    "f05_title",         # black; eeee-onk; TITLE
]

PHASE_OF = {}
for _s in ["a01_lockstep", "a02_blade", "a04_stream", "a05_drawer",
           "a06_drawer_wide", "a08_breakroom", "a09_office", "a10_radiant",
           "a11_bunk", "a12_perimeter"]:
    PHASE_OF[_s] = "A"
PHASE_OF.update({
    "a04b_macro": "A", "a04c_micro": "A", "a04d_meso": "A",
    "a12a_sneak": "A", "a13b_run": "B1",
    "b09b_taste": "C1", "b09c_silk": "C1", "b10b_couch": "C1",
    "b13b_air": "C2", "b13c_song": "C2", "c04b_songreplay": "D",
    "d01b_uniform": "E", "g01_karaoke": "G", "g02_goodnight": "G",
    "g03_bed": "G",
    'b16b_names': 'C1',
    'd07b_tag': 'E',
    'f02b_lucy': 'G',
    'f02c_call': 'G',
    'a03_skylight': 'FULL',
    'a07_weed': 'FULL',
    'a13_crossing': 'B1',
    'b01_citynight': 'B1',
    'b02_dawnwalk': 'B2',
    'b03_iris': 'B2',
    'b04_beautiful': 'B2',
    'b05_seemore': 'B2',
    'b06_lookedup': 'B2',
    'b07_tree': 'C1',
    'b08_hand': 'C1',
    'b09_oranges': 'C1',
    'b10_plaza': 'C1',
    'b11_streetlamp': 'C1',
    'b12_pages': 'C2',
    'b13_more': 'C2',
    'b14_fivelight': 'C2',
    'b15_notgoing': 'C2',
    'b16_reading': 'C1',
    'b17_sitdown': 'C1',
    'b18_promise': 'C1',
    'c01_sleepless': 'C1',
    'c02_click': 'D',
    'c03_replay': 'D',
    'c04_cascade': 'D',
    'd01_floor': 'E',
    'd02_goback': 'E',
    'd03_walkback': 'E',
    'd04_threshold2': 'E',
    'd05_stepover': 'E',
    'd06_flower2': 'E',
    'd07_missed': 'E',
    'd08_regulator': 'E',
    'd09_notmonsters': 'E',
    'd10_pressed': 'E',
    'd11_seventeen': 'E',
    'e01_room12': 'E',
    'e02_drain': 'F',
    'e03_black': 'FULL',
    'e04_dialback': 'F',
    'e05_settled': 'G',
    'f01_drawer2': 'G',
    'f02_breakroom2': 'G',
    'f03_stream2': 'G',
    'f04_skylight2': 'FULL',
    'f05_title': 'FULL',
})

# ---- NOTE 2026-09-05: everything from here to the a04c_micro frame was
# reconstructed from the cached bytecode after a bad edit truncated the
# file; the VALUES are exact, the original comments for these sections are
# lost (see PROJECT_LOG 2026-09-05).

FRAME_ALIAS = {'c03_replay': 'b10_plaza', 'c04b_songreplay': 'b13c_song'}

NO_FRAME = {'e03_black', 'f05_title'}

LINES = {'a01_lockstep': [],
 'a02_blade': [],
 'a03_skylight': [],
 'a04_stream': [],
 'a05_drawer': [],
 'a06_drawer_wide': [],
 'a07_weed': [],
 'a04b_macro': [],
 'a04c_micro': [],
 'a04d_meso': [],
 'a12a_sneak': [],
 'a13b_run': [],
 'b16b_names': [],
 'd07b_tag': [],
 'f02b_lucy': [('g',
                "Hey — um. Before you go. I've been trying out Lucy. Instead "
                "of the number. Only if it's — you don't have to."),
               ('h22', 'Okay.'),
               ('g07', 'Sure. See you later, Lucy.')],
 'f02c_call': [('ray',
                "Saturday, then. I'll come get you — I have a car, it mostly "
                'starts. Dinner, someplace with chairs, and we hang out. '
                'Seven to nine... p.m.'),
               ('g', "Seven to nine p.m. I'll pencil you in.")],
 'a08_breakroom': [('g',
                    'Through the CONCRETE. Do you understand the pressure '
                    "that requires? And here's the part nobody is hearing: "
                    "it didn't just break through. It TURNED. It's facing "
                    'the light. It found the sun from under a slab of '
                    'concrete and nobody told it where the sun was. You have '
                    'to come see. Stand in Corridor C at nine hundred and '
                    'look UP.'),
                   ('h22',
                    "You shouldn't look at the sun. It will hurt your eyes."),
                   ('g07',
                    "We've seen the sun. There's one right over there."),
                   ('g',
                    "That's a POSTER. Also my drawer sings now. Listen: "
                    'eeee... onk.'),
                   ('h22',
                    'You should log that. Maintenance will grease it.')],
 'a09_office': [('m201',
                 'G-1483. In the past nine days you have accumulated '
                 'thirty-eight minutes of unexplained absence from station. '
                 'Is something wrong?'),
                ('g',
                 'Wrong? Things are finally going RIGHT. The skylight — '
                 "there's a sky up there, it's been there the whole time and "
                 "no one told me. There's a flower by Block Two that came up "
                 'through the concrete. My supply drawer sings. It was all '
                 'here the whole time and no one told me.')],
 'a10_radiant': [('m201',
                  'If anything starts to feel wrong — anything — you come '
                  'here. To me. Before anywhere else. That is not a '
                  'reprimand. That is the thing I need you to remember.'),
                 ('g', 'Yes. Of course. Nothing is going to feel wrong.')],
 'a11_bunk': [],
 'a12_perimeter': [],
 'a13_crossing': [],
 'b01_citynight': [],
 'b02_dawnwalk': [],
 'b03_iris': [('ray',
               "Can I help you? ... Hey. What's your deal? Why are you "
               'looking at me like that?')],
 'b04_beautiful': [('g',
                    "You're the most beautiful thing I have ever seen.")],
 'b05_seemore': [('ray', "Okay. That's — okay. Say more."),
                 ('g',
                  'Your hair is doing something in this light. There is blue '
                  'in the black of it, actual blue, and the sun is putting '
                  'copper on its edges. And there are colors in your skin — '
                  "there's rose, and something like sand, and the shadows "
                  "are almost blue. I'm sorry. I've only been able to see "
                  'for four days.')],
 'b06_lookedup': [('ray', 'Four days. What happens four days ago?'),
                  ('g', 'I looked up.'),
                  ('ray',
                   "And then you walked here. From the COMPOUND? That's ten "
                   "miles of dark. On foot. That's — honestly, that's "
                   'impressive.'),
                  ('g', "I didn't notice.")],
 'b07_tree': [('g',
               "That tree — look what it's doing at the top. It can't "
               'decide.'),
              ('ray', "They're really pretty."),
              ('g', 'Yes. You SEE it.')],
 'b08_hand': [('ray',
               "Come on, unit. If trees are doing it for you, you're going "
               'to lose your mind downtown.')],
 'b09_oranges': [('g',
                  "The number isn't a name. I've decided I get a real one. "
                  'As of this morning I am LUMINARA.'),
                 ('ray', 'Yesterday it was Solara.'),
                 ('g', 'Solara was a first draft.')],
 'b09b_taste': [],
 'b13b_air': [],
 'b13c_song': [],
 'c04b_songreplay': [('g', 'Laa — la la laa. Hm, hmmm. La-la laaa.')],
 'd01b_uniform': [],
 'g01_karaoke': [('g', 'Laa la la laa! Hm hmmm! La-la laaa!'),
                 ('ray',
                  'Yes! Lucy! That is exactly the right amount of notes!')],
 'g02_goodnight': [('ray', 'See you tomorrow.')],
 'g03_bed': [('g', 'See you tomorrow.')],
 'b09c_silk': [('g', 'Feel this. FEEL this.'),
               ('ray', "It's a scarf."),
               ('g',
                "It's a CLOUD they taught to hold still. I'm wearing it "
                'forever.')],
 'b10b_couch': [('ray',
                 "Couch is yours. Blanket's clean, mostly. Unless — "
                 "shouldn't you get back? The compound. Don't they notice?"),
                ('g',
                 "I'm not going back there. Not tonight. Possibly not ever. "
                 'Did you know your couch is VELVET?'),
                ('ray', 'Couch it is.')],
 'b10_plaza': [('g',
                "It's not pigment, it's structure — the feather is gray, the "
                "feather is actually gray, the color isn't in the feather at "
                'all—')],
 'b11_streetlamp': [],
 'b12_pages': [('g', 'I started writing it down.')],
 'b13_more': [],
 'b14_fivelight': [('g',
                    "The light does a thing at five that it doesn't do at "
                    'any other time. I have it. I got it down.'),
                   ('ray',
                    'Were you up all night? What do you actually do? For '
                    'work. Do you have to go in?')],
 'b15_notgoing': [('g',
                   "I'm not going back. Nobody sees. You're the only other "
                   "one. I'm writing all of it down, and when it's finished "
                   "it will unlock them, like a key — they'll all look up at "
                   'once. Can you imagine the sound that will make?'),
                  ('ray',
                   "Cool. Big day, then. There's coffee. Don't talk to any "
                   'cops.')],
 'b16_reading': [('g',
                  'The light is a language and I am its first reader. It '
                  'waited eleven thousand walks. It selected me. Before the '
                  'gray burns off the world like fog it has to be finished '
                  'before—')],
 'b17_sitdown': [('ray',
                  'Hey. Unit. Look at me. I read your pages. I see you going '
                  "about two hundred miles an hour and I don't see any "
                  'brakes. The first pages are beautiful. They really are. '
                  'But somewhere in the middle it stops being about the '
                  "light and starts being about — it's too much. All of it. "
                  "You haven't slept since I met you. This is a bender. It's "
                  "the most beautiful bender I've ever seen, but that's what "
                  "it is, and benders don't land anywhere good. They just "
                  'find the wall.'),
                 ('g',
                  "The wall is exactly what I stepped over. There wasn't "
                  'even a wall. There was just a line—')],
 'b18_promise': [('ray',
                  'PLEASE. Slow down. Sleep tonight. Eat the food. No '
                  "writing until morning. You don't have to believe me that "
                  "anything's wrong. You just have to do it because I asked. "
                  'Will you do it for me?'),
                 ('g', 'Yes.')],
 'c01_sleepless': [],
 'c02_click': [],
 'c03_replay': [('g', "—the color isn't in the feather at all—")],
 'c04_cascade': [],
 'd01_floor': [('ray',
                'Hey — okay — up we get. Do you want tea, or do you want to '
                "come to the shop, or — shouldn't you—")],
 'd02_goback': [('g', 'I need to go back to work. Back to the compound.')],
 'd03_walkback': [],
 'd04_threshold2': [],
 'd05_stepover': [],
 'd06_flower2': [],
 'd07_missed': [('m201',
                 'G-1483. You have missed four days, seven hours, and twelve '
                 'minutes of work. Sit down.')],
 'd08_regulator': [('m201',
                    "I'm going to tell you what happened to you, because I "
                    "suspect no one has, and it's worse not knowing. What "
                    'you have experienced is a known fault in G-class '
                    'workers. The appreciation intake regulator — the '
                    'component that lets you notice your work, your '
                    'surroundings, enough and not more — fails open. '
                    'Everything floods in at once. It feels like waking up. '
                    "I'm told it feels like the truth. And then, one day — I "
                    'suspect from looking at you that this is no longer news '
                    '— it closes.'),
                   ('g',
                    "There's a procedure. It takes it away. That's what it — "
                    'everything I saw was REAL. The fault let me see it but '
                    'it was real, and if you—')],
 'd09_notmonsters': [('m201',
                      'G-1483. We are not monsters. Look at me. We are not. '
                      "What you had these four days wasn't more seeing. It "
                      'was a fire in the seeing. Nobody lives in a fire. The '
                      'regulator is there so the world arrives at a rate you '
                      'can survive. You will still find the flower by Block '
                      "Two. You'll stop, you'll look, and it will be a good "
                      "minute of your morning. And then you'll walk away. "
                      "That's all the procedure is. It gives you back the "
                      'walking away.')],
 'd10_pressed': [('g', 'Okay. Thank you.'),
                 ('m201', "Room 12. They're expecting you.")],
 'd11_seventeen': [('m201', '...and seventeen minutes.')],
 'e01_room12': [('oper',
                 "Up here. Arms on the rests — straps are just so you don't "
                 "jump; some people jump. Not painful. You'll feel — a "
                 'settling. Beginning now. Small steps.')],
 'e02_drain': [],
 'e03_black': [],
 'e04_dialback': [('oper',
                   "Oh — that's too much, isn't it. Hang on. Let's dial that "
                   'back.')],
 'e05_settled': [('oper', 'There she is.')],
 'f01_drawer2': [],
 'f02_breakroom2': [('g07',
                     'Section eight has been feeding us garbage all week. '
                     'Negative throughput. NEGATIVE. You cannot refine data '
                     'by unrefining it.'),
                    ('g',
                     'Fixed it this morning. Somebody — and I am not saying '
                     'it was me — flipped one sign in the intake column '
                     'three weeks ago. This wing has technically been '
                     'UN-refining data since the fourth. Every number we '
                     'shipped was perfectly, beautifully backwards.'),
                    ('h22', '...Backwards.')],
 'f03_stream2': [],
 'f04_skylight2': [],
 'f05_title': []}

SILENT_HOLD = {'a01_lockstep': 5.0,
 'a02_blade': 4.5,
 'a03_skylight': 7.0,
 'a04_stream': 5.0,
 'a05_drawer': 5.5,
 'a06_drawer_wide': 4.5,
 'a07_weed': 6.0,
 'a04b_macro': 2.5,
 'a04c_micro': 2.0,
 'a04d_meso': 3.5,
 'a11_bunk': 4.5,
 'a12a_sneak': 5.0,
 'a12_perimeter': 8.0,
 'a13_crossing': 5.0,
 'a13b_run': 6.0,
 'b01_citynight': 6.5,
 'b02_dawnwalk': 5.5,
 'b09_oranges': 4.5,
 'b11_streetlamp': 5.0,
 'b13_more': 5.5,
 'b09b_taste': 4.5,
 'b13b_air': 5.0,
 'b13c_song': 9.5,
 'd01b_uniform': 5.5,
 'b16b_names': 4.0,
 'd07b_tag': 4.0,
 'c01_sleepless': 7.0,
 'c02_click': 7.0,
 'c04_cascade': 6.5,
 'd03_walkback': 5.5,
 'd04_threshold2': 6.5,
 'd05_stepover': 5.5,
 'd06_flower2': 4.5,
 'e02_drain': 6.0,
 'e03_black': 5.0,
 'f01_drawer2': 5.0,
 'f03_stream2': 5.0,
 'f04_skylight2': 7.0,
 'f05_title': 6.0}

KB_LOCK = {'a03_skylight',
 'a04d_meso',
 'b16b_names',
 'c01_sleepless',
 'c02_click',
 'c03_replay',
 'c04_cascade',
 'c04b_songreplay',
 'd01_floor',
 'd07b_tag',
 'e03_black',
 'f04_skylight2',
 'f05_title'}

MUSIC_MARKS = {'a03_skylight': 'wonder',
 'a04b_macro': 'silence',
 'a12_perimeter': 'threshold',
 'a13_crossing': 'silence',
 'a13b_run': 'wonder',
 'b03_iris': 'silence',
 'b08_hand': 'bloom',
 'b11_streetlamp': 'silence',
 'b12_pages': 'mania',
 'b16_reading': 'silence',
 'd03_walkback': 'grief',
 'd06_flower2': 'silence',
 'e05_settled': 'settled',
 'f02_breakroom2': 'silence',
 'f04_skylight2': 'settled',
 'g01_karaoke': 'karaoke',
 'g02_goodnight': 'silence',
 'g03_bed': 'settled'}

AMB_MARKS = {'a01_lockstep': 'hum',
 'a13_crossing': 'night',
 'b01_citynight': 'citynight',
 'b03_iris': 'park',
 'b09_oranges': 'market',
 'b11_streetlamp': 'citynight',
 'b13_more': 'market',
 'b14_fivelight': 'apartment',
 'c01_sleepless': 'roomtone',
 'd03_walkback': 'night',
 'd05_stepover': 'humdark',
 'd07_missed': 'humdark',
 'e01_room12': 'humdark',
 'e05_settled': 'humwarm',
 'g01_karaoke': 'bar',
 'g02_goodnight': 'night',
 'g03_bed': 'hum',
 'f05_title': 'none'}

MUSIC_DB = -16.0

MUSIC_BOOST = {'threshold': 7.0}

MUSIC_BOOST_AT = {'a03_skylight': 7.0}

AMB_DB = -15.0

AUDITION_LINE = {'g': 'Your hair is doing something in this light. There is blue in the '
      'black of it, actual blue, and the sun is putting copper on its edges. '
      "It was here the whole time and no one told me. I'm sorry. I've only "
      'been able to see for four days.',
 'ray': "Okay. That's — okay. Say more. Come on, unit. If trees are doing it "
        "for you, you're going to lose your mind downtown. The first pages "
        'are beautiful. They really are.',
 'm201': 'In the past nine days you have accumulated thirty-eight minutes of '
         'unexplained absence from station. We are not monsters. Look at me. '
         'We are not.',
 'oper': "Up here. Arms on the rests. Not painful. You'll feel a settling. "
         "Oh — that's too much, isn't it. Hang on. Let's dial that back. "
         'There she is.',
 'h22': 'You should log that. Maintenance will grease it. That is what the '
        'log is for. You log it, they grease it, and then the drawer stops '
        'doing the thing. Do it again.',
 'g07': "It's thermal cycling. The drift tracks the temperature, anyone can "
        'read the chart. The section-eight tolerances wander every time the '
        'mornings turn. It has to be thermal.'}

STYLE = ('Photorealistic live-action cinematic film still from a quiet '
 'science-fiction drama, shot on a digital cinema camera with sharp '
 'spherical lenses, naturalistic motivated lighting, neutral true-to-life '
 'color, deep focus. Real photography, not a painting, not an illustration, '
 'no text, no words, no lettering, no watermark, no borders.')

STYLE_TXT = ('Photorealistic live-action cinematic film still from a quiet '
 'science-fiction drama, shot on a digital cinema camera with sharp '
 'spherical lenses, naturalistic motivated lighting, neutral true-to-life '
 'color, deep focus. Real photography, not a painting, not an illustration, '
 'no watermark, no borders, no text other than specified.')

G = ('a woman in her early thirties with an open unguarded face, pale gray eyes, '
 'short wavy dark-brown hair, and a slight build')

RAY = ('a man in his mid-twenties with warm dark eyes, unruly black hair, a short dark beard, an easy '
 'slouch, and a quick crooked smile')

M201 = ('a pale white woman in her late fifties with a weathered composed face, '
 'soft laugh lines, gray-green eyes, and silver-streaked ash-brown hair in a '
 'practical bun, wearing reading glasses')

OPER = 'a middle-aged man with thinning gray hair, tired kind eyes, and a soft build'

WORKER_M = 'a heavyset man in his forties with a shaved head'

WORKER_W = 'a thin woman in her fifties with cropped gray hair'

UNIFORM = ('the compound uniform — a pale dusty grey-blue button-up shirt tucked into '
 'gray slacks, a white lanyard with a plastic ID card clipped at the chest')

G_UNI = ('wearing the compound uniform — a pale dusty grey-blue button-up shirt '
 'tucked into gray slacks, a white lanyard with a plastic ID card clipped at '
 'the chest, neat and regulation')

G_CITY = ('wearing her compound uniform shirt untucked and open at the collar over '
 'the gray slacks, sleeves rolled, the white lanyard still around her neck, '
 'forgotten')

G_MANIC = ('wearing her compound uniform shirt untucked, badly rumpled and '
 'misbuttoned, sleeves rolled unevenly, a mustard-yellow knitted scarf '
 'knotted loose at her throat, a gray pigeon feather tucked above one ear, '
 'several colorful woven thread bracelets on one wrist, ink stains up her '
 'fingers, her hair riotous and unwashed, eyes ringed with sleeplessness but '
 'blazing bright, and a small hand-lettered white paper nametag taped over '
 'her chest badge')

G_DRESS = ('wearing a pale sky-blue cotton sundress, the mustard-yellow knitted scarf '
 'loose around her neck, colorful thread bracelets, a small glass pendant on '
 'a thin cord, a hand-lettered white paper nametag taped to the chest of the '
 'dress, ink-stained fingers, her hair riotous, eyes ringed with '
 'sleeplessness but blazing bright')

G_CIV = ('wearing a soft rust-red sweater, dark jeans, and a small glass pendant on '
 'a thin cord')

G_RET = ('back in her compound uniform, the grey-blue shirt buttoned to the collar '
 'and deeply rumpled, tucked into the gray slacks, the white lanyard on, no '
 'color on her anywhere, her hair flattened, hollow-eyed, a small '
 "hand-lettered white paper nametag taped over the lanyard's ID card")

RAY_W = 'wearing a faded teal print-shop work shirt over a white tee and dark jeans'

M201_W = 'wearing a slate-gray tailored uniform jacket with a thin silver collar bar'

OPER_W = ('wearing a pale-green medical smock with a coffee stain shaped like a comma '
 'on one cuff')

CORRIDOR = ('a vast institutional corridor with polished pale-gray resin floors, smooth '
 'concrete walls, recessed strip lighting, and a nine-story light shaft '
 'rising to a distant skylight')

ASSEMBLY = ('a wide open-plan office hall with long rows of identical gray desks, each '
 'with an ordinary beige desktop computer and monitor showing dense columns '
 'of numbers, a metal supply drawer under each desk, and flat even light — '
 'plain present-day office equipment, nothing futuristic')

BREAKROOM = ('a small institutional break room with three round metal tables, a '
 'nutrient-bar dispenser, and one high frosted window')

OFFICE = ('a small mezzanine office with one glass wall overlooking an assembly '
 'floor, a metal desk with a glass desk protector, and a single desk lamp')

APT = ('a small lived-in city apartment with plants on the windowsill, mismatched '
 'furniture, books in stacks, and one large window over a kitchen table')

ANCHORS = [('g',
  '2:3',
  'Character portrait of G-1483, a woman in her early thirties with an open '
  'unguarded face, pale gray eyes, short wavy dark-brown hair, and a slight '
  'build, wearing the compound uniform — a pale dusty grey-blue button-up '
  'shirt tucked into gray slacks, a white lanyard with a plastic ID card '
  'clipped at the chest, neat and regulation, standing in an institutional '
  'corridor of smooth pale concrete, even flat light, looking just past the '
  'camera, completely alone — no other people anywhere in frame. '
  'Photorealistic live-action cinematic film still from a quiet '
  'science-fiction drama, shot on a digital cinema camera with sharp '
  'spherical lenses, naturalistic motivated lighting, neutral true-to-life '
  'color, deep focus. Real photography, not a painting, not an illustration, '
  'no text, no words, no lettering, no watermark, no borders.',
  []),
 ('ray',
  '2:3',
  'Character portrait of RAY, a man in his mid-twenties with warm dark eyes, '
  'unruly black hair, an easy slouch, and a quick crooked smile, wearing a '
  'faded teal print-shop work shirt over a white tee and dark jeans, sitting '
  'on the back of a park bench at dawn, golden backlight in her hair, '
  'holding a paper coffee cup, completely alone — no other people anywhere '
  'in frame. Photorealistic live-action cinematic film still from a quiet '
  'science-fiction drama, shot on a digital cinema camera with sharp '
  'spherical lenses, naturalistic motivated lighting, neutral true-to-life '
  'color, deep focus. Real photography, not a painting, not an illustration, '
  'no text, no words, no lettering, no watermark, no borders.',
  []),
 ('m201',
  '2:3',
  'Character portrait of M-201, a pale white woman in her late fifties with '
  'a weathered composed face, soft laugh lines, gray-green eyes, and '
  'silver-streaked ash-brown hair in a practical bun, wearing reading '
  'glasses, wearing a slate-gray tailored uniform jacket with a thin silver '
  'collar bar, seated at a metal desk before a glass wall, desk lamp on, '
  'holding her reading glasses in one hand, completely alone — no other '
  'people anywhere in frame. Photorealistic live-action cinematic film still '
  'from a quiet science-fiction drama, shot on a digital cinema camera with '
  'sharp spherical lenses, naturalistic motivated lighting, neutral '
  'true-to-life color, deep focus. Real photography, not a painting, not an '
  'illustration, no text, no words, no lettering, no watermark, no borders.',
  []),
 ('oper',
  '2:3',
  'Character portrait of an OPERATOR, a middle-aged man with thinning gray '
  'hair, tired kind eyes, and a soft build, wearing a pale-green medical '
  'smock with a coffee stain shaped like a comma on one cuff, standing '
  'beside a reclining medical chair in a small warm-lit room, completely '
  'alone — no other people anywhere in frame. Photorealistic live-action '
  'cinematic film still from a quiet science-fiction drama, shot on a '
  'digital cinema camera with sharp spherical lenses, naturalistic motivated '
  'lighting, neutral true-to-life color, deep focus. Real photography, not a '
  'painting, not an illustration, no text, no words, no lettering, no '
  'watermark, no borders.',
  []),
 ('corridor_plate',
  '16:9',
  'Wide interior of a vast institutional corridor with polished pale-gray '
  'resin floors, smooth concrete walls, recessed strip lighting, and a '
  'nine-story light shaft rising to a distant skylight, seen from floor '
  'level down its length, one blade of warm sunlight crossing the floor from '
  'high above; the corridor is completely empty — no people anywhere in '
  'frame. Photorealistic live-action cinematic film still from a quiet '
  'science-fiction drama, shot on a digital cinema camera with sharp '
  'spherical lenses, naturalistic motivated lighting, neutral true-to-life '
  'color, deep focus. Real photography, not a painting, not an illustration, '
  'no text, no words, no lettering, no watermark, no borders.',
  []),
 ('skylight_plate',
  '16:9',
  'Extreme low angle looking straight up a nine-story concrete light shaft, '
  'its smooth walls converging on a large square skylight of saturated blue '
  'sky with small drifting white clouds, golden light streaming partway down '
  'the shaft. Photorealistic live-action cinematic film still from a quiet '
  'science-fiction drama, shot on a digital cinema camera with sharp '
  'spherical lenses, naturalistic motivated lighting, neutral true-to-life '
  'color, deep focus. Real photography, not a painting, not an illustration, '
  'no text, no words, no lettering, no watermark, no borders.',
  []),
 ('apartment_plate',
  '16:9',
  'Wide interior of a small lived-in city apartment with plants on the '
  'windowsill, mismatched furniture, books in stacks, and one large window '
  'over a kitchen table at night, warm practical lamps, the city soft '
  'through the window; the room is completely empty — no people anywhere in '
  'frame. Photorealistic live-action cinematic film still from a quiet '
  'science-fiction drama, shot on a digital cinema camera with sharp '
  'spherical lenses, naturalistic motivated lighting, neutral true-to-life '
  'color, deep focus. Real photography, not a painting, not an illustration, '
  'no text, no words, no lettering, no watermark, no borders.',
  [])]

REFS = {'a02_blade': ['g', 'corridor_plate'],
 'a04_stream': ['g', 'corridor_plate'],
 'a05_drawer': ['g'],
 'a06_drawer_wide': ['g'],
 'a07_weed': ['g'],
 'a08_breakroom': ['g'],
 'a09_office': ['g', 'm201'],
 'a10_radiant': ['g', 'm201'],
 'a11_bunk': ['g'],
 'a12_perimeter': ['g'],
 'a13_crossing': ['g'],
 'b01_citynight': ['g'],
 'b02_dawnwalk': ['g'],
 'b04_beautiful': ['g', 'ray'],
 'b05_seemore': ['g', 'ray'],
 'b06_lookedup': ['g', 'ray'],
 'b07_tree': ['g', 'ray'],
 'b08_hand': ['g', 'ray'],
 'b09_oranges': ['g', 'ray'],
 'b10_plaza': ['g', 'ray'],
 'b11_streetlamp': ['g', 'apartment_plate'],
 'b12_pages': ['g', 'apartment_plate'],
 'b13_more': ['g', 'ray'],
 'b14_fivelight': ['g', 'ray', 'apartment_plate'],
 'b15_notgoing': ['g', 'ray', 'apartment_plate'],
 'b17_sitdown': ['g', 'ray', 'apartment_plate'],
 'b18_promise': ['g', 'ray', 'apartment_plate'],
 'c01_sleepless': ['g', 'ray', 'apartment_plate'],
 'd01_floor': ['g', 'ray', 'apartment_plate'],
 'd02_goback': ['g', 'ray'],
 'd03_walkback': ['g', 'ray'],
 'd04_threshold2': ['g'],
 'd05_stepover': ['g'],
 'd06_flower2': ['g'],
 'd07_missed': ['g', 'm201'],
 'd08_regulator': ['g', 'm201'],
 'd09_notmonsters': ['g', 'm201'],
 'e01_room12': ['g', 'oper'],
 'e02_drain': ['g', 'oper'],
 'e04_dialback': ['g', 'oper'],
 'e05_settled': ['g', 'oper'],
 'f01_drawer2': ['g'],
 'f02_breakroom2': ['g'],
 'f03_stream2': ['g', 'corridor_plate'],
 'b03_iris': ['ray'],
 'b16_reading': ['ray', 'apartment_plate'],
 'c04_cascade': ['ray'],
 'd10_pressed': ['m201'],
 'd11_seventeen': ['m201'],
 'a12a_sneak': ['g'],
 'a13b_run': ['g'],
 'f02b_lucy': ['g'],
 'f02c_call': ['g', 'ray'],
 'b09b_taste': ['g', 'ray'],
 'b09c_silk': ['g', 'ray'],
 'b10b_couch': ['g', 'ray'],
 'b13b_air': ['g', 'ray'],
 'b13c_song': ['g'],
 'd01b_uniform': ['g', 'ray'],
 'g01_karaoke': ['g', 'ray'],
 'g02_goodnight': ['g', 'ray'],
 'g03_bed': ['g'],
 'a04b_macro': ['g'],
 'a04c_micro': ['g'],
 'a04d_meso': ['g'],
 'a01_lockstep': ['corridor_plate'],
 'a03_skylight': ['skylight_plate'],
 'f04_skylight2': ['skylight_plate'],
 'c02_click': ['apartment_plate']}

WING_DOOR = ('a smooth concrete corridor wall in the compound under flat even light, '
 'with a pair of closed plain gray double doors set into it and a small '
 'backlit rectangular sign mounted above the doors')

FRAMES = {
 'a01_lockstep':
    ('Overhead god-shot looking straight down into a vast institutional '
     'corridor with polished pale-gray resin floors, smooth concrete walls, '
     'recessed strip lighting, and a nine-story light shaft rising to a '
     'distant skylight: ONE single-file column of workers in the identical '
     'compound uniform — pale grey-blue shirts, gray slacks, white lanyards — '
     "walking in perfect lockstep down the corridor's center line, evenly "
     'spaced one behind another, all facing the same direction; nobody stands '
     'outside the line, the rest of the corridor floor is empty. '
     'Photorealistic live-action cinematic film still from a quiet '
     'science-fiction drama, shot on a digital cinema camera with sharp '
     'spherical lenses, naturalistic motivated lighting, neutral true-to-life '
     'color, deep focus. Real photography, not a painting, not an '
     'illustration, no text, no words, no lettering, no watermark, no borders.'),
 'a02_blade':
    ("Floor-level shot looking straight down the corridor's center line in a "
     'vast institutional corridor with polished pale-gray resin floors, smooth '
     'concrete walls, recessed strip lighting, and a nine-story light shaft '
     'rising to a distant skylight: ONE single-file column of workers in the '
     'identical compound uniform — pale grey-blue shirts, gray slacks, white '
     'lanyards — walks directly toward the camera along the center line, '
     'evenly spaced one behind another — and in the middle of the column '
     'G-1483, a woman in her early thirties with an open unguarded face, pale '
     'gray eyes, short wavy dark-brown hair, and a slight build, wearing the '
     'compound uniform — a pale dusty grey-blue button-up shirt tucked into '
     'gray slacks, a white lanyard with a plastic ID card clipped at the '
     'chest, neat and regulation, has stopped dead, breaking the even spacing, '
     'as a narrow blade of warm sunlight from high above catches the left side '
     'of her upturned face; the worker behind her is caught a half-step from '
     'walking into her back; nobody stands outside the single line, the rest '
     'of the floor is empty. Photorealistic live-action cinematic film still '
     'from a quiet science-fiction drama, shot on a digital cinema camera with '
     'sharp spherical lenses, naturalistic motivated lighting, neutral '
     'true-to-life color, deep focus. Real photography, not a painting, not an '
     'illustration, no text, no words, no lettering, no watermark, no borders.'),
 'a03_skylight':
    ('Extreme low angle straight up the nine-story concrete light shaft from '
     'the reference image: smooth walls converging on the square skylight of '
     'deep saturated blue sky, small drifting white clouds, golden light '
     'streaming down the shaft walls. Photorealistic live-action cinematic '
     'film still from a quiet science-fiction drama, shot on a digital cinema '
     'camera with sharp spherical lenses, naturalistic motivated lighting, '
     'neutral true-to-life color, deep focus. Real photography, not a '
     'painting, not an illustration, no text, no words, no lettering, no '
     'watermark, no borders.'),
 'a04_stream':
    ('Overhead god-shot looking straight down into a vast institutional '
     'corridor with polished pale-gray resin floors, smooth concrete walls, '
     'recessed strip lighting, and a nine-story light shaft rising to a '
     'distant skylight: ONE single-file column of workers in the identical '
     'compound uniform — pale grey-blue shirts, gray slacks, white lanyards — '
     "flows along the corridor's center line like a stream, each worker "
     'mid-stride, and bends in a smooth tight arc around G-1483, a woman in '
     'her early thirties with an open unguarded face, pale gray eyes, short '
     'wavy dark-brown hair, and a slight build, wearing the compound uniform — '
     'a pale dusty grey-blue button-up shirt tucked into gray slacks, a white '
     'lanyard with a plastic ID card clipped at the chest, neat and '
     'regulation, who stands motionless at the center of the frame, her face '
     'upturned straight toward the overhead camera; the line rejoins its '
     'straight course beyond her; nobody stands outside the line, the rest of '
     'the floor is empty. Photorealistic live-action cinematic film still from '
     'a quiet science-fiction drama, shot on a digital cinema camera with '
     'sharp spherical lenses, naturalistic motivated lighting, neutral '
     'true-to-life color, deep focus. Real photography, not a painting, not an '
     'illustration, no text, no words, no lettering, no watermark, no borders.'),
 'a04b_macro':
    ('Tracking shot at walking pace, medium-wide, along a smooth concrete '
     'corridor wall in the compound under flat even light, with a pair of '
     'closed plain gray double doors set into it and a small backlit '
     'rectangular sign mounted above the doors, the sign reading exactly '
     '"MACRODATA REFINEMENT": G-1483, a woman in her early thirties with an '
     'open unguarded face, pale gray eyes, short wavy dark-brown hair, and a '
     'slight build, wearing the compound uniform — a pale dusty grey-blue '
     'button-up shirt tucked into gray slacks, a white lanyard with a plastic '
     'ID card clipped at the chest, neat and regulation, walks left to right '
     'in profile in the foreground, eyes ahead, face blank, passing the closed '
     'doors behind her without a glance; the corridor otherwise empty. '
     'Photorealistic live-action cinematic film still from a quiet '
     'science-fiction drama, shot on a digital cinema camera with sharp '
     'spherical lenses, naturalistic motivated lighting, neutral true-to-life '
     'color, deep focus. Real photography, not a painting, not an '
     'illustration, no watermark, no borders, no text other than specified.'),
 "a04c_micro":
    f"Tracking shot at walking pace, medium-wide, identical composition, "
    f"along {WING_DOOR}, the sign reading exactly \"MICRODATA REFINEMENT\": "
    f"G-1483, {G}, {G_UNI}, walks left to right in profile in the "
    f"foreground, eyes ahead, face blank, passing the closed doors behind "
    f"her without a glance; the corridor otherwise empty. {STYLE_TXT}",
 "a04d_meso":
    f"Static medium-wide shot, identical composition, of {WING_DOOR}, the "
    f"sign reading exactly and only \"MESODATA REFINEMENT\" (no other "
    f"words or numbers on the sign): G-1483, {G}, {G_UNI}, seen from "
    f"behind at three-quarter angle, mid-stride through the right-hand "
    f"door which she has swung open a foot with one hand, her face "
    f"turned away toward the room beyond, never toward the camera, "
    f"routine; the corridor otherwise empty. {STYLE_TXT}",
 "a05_drawer":
    f"Close shot at a desk in {ASSEMBLY}: G-1483, {G}, {G_UNI}, "
    f"seated before her ordinary beige monitor of scrolling numbers, "
    f"one hand on the handle of the half-open metal supply drawer "
    f"under the desk, her head tilted toward the drawer, listening. "
    f"{STYLE}",
 "a06_drawer_wide":
    f"Very wide static shot of {ASSEMBLY}: forty workers in the "
    f"identical compound uniform typing at their monitors in silent "
    f"rows — except "
    f"one tiny figure mid-frame, G-1483, {G}, {G_UNI}, leaning out of "
    f"her chair working her under-desk supply drawer back and forth "
    f"like a conductor, nobody else looking up. {STYLE}",
 "a07_weed":
    f"Low close shot on fractured concrete walkway between two gray "
    f"institutional buildings: a small weed with one button-sized "
    f"vivid yellow flower growing up through the crack, its stem "
    f"visibly BENT toward a thin blade of sunlight that falls between "
    f"the buildings, the flower face turned into the light; G-1483, "
    f"{G}, {G_UNI}, crouched over it, transfixed, her face lit by "
    f"flat gray daylight. {STYLE}",
 "a08_breakroom":
    f"Interior of {BREAKROOM}: G-1483, {G}, {G_UNI}, leaning across a "
    f"round metal table mid-speech with both hands raised, while two "
    f"seated workers — H-2210, {WORKER_M}, and G-0776, {WORKER_W}, "
    f"both in the identical blue-shirt uniform — chew nutrient bars and watch her with "
    f"mild flat expressions; on the wall behind them hangs a framed "
    f"corporate motivational poster of a stylized golden sun over the "
    f"exact word \"EXCELLENCE\". {STYLE_TXT}",
 "a09_office":
    f"Interior of {OFFICE}: M-201, {M201}, {M201_W}, seated at her "
    f"metal desk framed against the glass wall with the assembly floor "
    f"far below, removing her reading glasses, looking across the desk "
    f"at G-1483, {G}, {G_UNI}, who sits upright on the visitor chair. "
    f"Under the glass desk protector, barely visible, a small pressed "
    f"flower faded almost to the desk's color. {STYLE}",
 "a10_radiant":
    f"Reverse angle in {OFFICE}: G-1483, {G}, {G_UNI}, leaning forward "
    f"on the visitor chair mid-flow, hands wide and animated, while "
    f"M-201, {M201}, {M201_W}, watches her from behind her desk, her "
    f"face composed and unreadable, glasses folded in one hand. "
    f"{STYLE}",
 "a11_bunk":
    f"Interior of a dormitory at night: long rows of identical bunks "
    f"with gray blankets under dim blue-white night lighting, every "
    f"sleeper aligned at the same angle — and in the nearest bunk "
    f"G-1483, {G}, in a gray undershirt, flat on her back, eyes wide "
    f"open, hands gripping the blanket edge. {STYLE}",
 "a12a_sneak":
    f"Night interior: G-1483, {G}, {G_UNI}, pressed against the wall "
    f"of a dim service corridor beside a plain gray side door, caught "
    f"mid-tiptoe in a full conspiratorial sneak, shoulders hunched, "
    f"one hand flat on the door's push bar, glancing back down the "
    f"empty corridor behind her; dim blue-white night lighting, "
    f"nobody else anywhere in frame. {STYLE}",
 "a12_perimeter":
    f"Night exterior at the compound perimeter: a hard-edged line "
    f"where the compound's flat white site lighting ends on bare "
    f"ground and darkness begins — no wall, no fence, just the line. "
    f"At the line, seen in wide profile, stand the boots and legs of "
    f"G-1483, {G}, {G_UNI}, toes at the edge of the light; beyond, "
    f"dark grass, a distant road, and far city lights, one distinctly "
    f"pink. {STYLE}",
 "a13_crossing":
    f"Night exterior, wide: G-1483, {G}, {G_UNI}, two steps past the "
    f"hard line of compound light, stopped still in the dark grass, "
    f"arms slack, looking back over her shoulder at the compound with "
    f"a blank waiting expression — the face of someone braced for an "
    f"alarm that is not coming; the compound glows flat and white and "
    f"indifferent behind her. {STYLE}",
 "a13b_run":
    f"Night exterior, wide: G-1483, {G}, {G_UNI}, speed-walking "
    f"breaking into a run through dark knee-high grass toward a black "
    f"treeline, arms swinging free, face thrown up toward the stars, "
    f"beaming, hair loose; far behind her the flat white glow of the "
    f"compound, ahead beyond the trees the faint glow of city lights, "
    f"one pink. {STYLE}",
 "b01_citynight":
    f"Night city street: G-1483, {G}, {G_CITY}, on a sidewalk looking "
    f"up at a buzzing pink neon sign above a doorway, mouth open in an "
    f"astonished delighted grin, one hand half-raised toward the "
    f"light, steam rising from a sidewalk grate beside her, warm "
    f"window lights stacked up the buildings around her. {STYLE}",
 "b02_dawnwalk":
    f"Pre-dawn city street going uphill: G-1483, {G}, {G_CITY}, "
    f"walking up the middle of an empty sloping street toward a sky "
    f"turning from gray to gold to rose above the rooflines, her face "
    f"lifted to it. {STYLE}",
 "b03_iris":
    f"Park at dawn: RAY, {RAY}, {RAY_W}, sitting on the top of a "
    f"park bench's backrest with his feet on the seat, coffee in one "
    f"hand, phone in the other, turning to look over his shoulder "
    f"directly at the camera, the low sunrise behind him turning his "
    f"flyaway hair to copper filaments. {STYLE}",
 "b04_beautiful":
    f"Park at dawn, wide two-shot: G-1483, {G}, {G_CITY}, standing at "
    f"a slightly-too-far distance from the bench, hands dead at her "
    f"sides, perfectly still, while RAY, {RAY}, {RAY_W}, sits on "
    f"the bench back looking at her, backlit by sunrise, his head "
    f"tilted. {STYLE}",
 "b05_seemore":
    f"Park at dawn: RAY, {RAY}, {RAY_W}, now turned fully around on "
    f"the bench toward G-1483, {G}, {G_CITY}, who stands with her "
    f"hands slightly raised, describing something in the air between "
    f"them; her expression is caught between wariness and a laugh. "
    f"{STYLE}",
 "b06_lookedup":
    f"Close-up in dawn light: the face of RAY, {RAY}, listening, the "
    f"guarded amusement gone soft — the face of someone a compliment "
    f"has actually landed on, deciding not to finish a thought. "
    f"{STYLE}",
 "b07_tree":
    f"Park at dawn: G-1483, {G}, {G_CITY}, and RAY, {RAY}, {RAY_W}, "
    f"sitting on the same bench, both turned to look up at a tall tree "
    f"whose top is moving two ways at once in the wind, sunrise gold "
    f"on their faces. {STYLE}",
 "b08_hand":
    f"Park path, morning: RAY, {RAY}, {RAY_W}, mid-stride pulling "
    f"G-1483, {G}, {G_CITY}, by the hand behind her toward the city; "
    f"her arm is rigid and her face is astonished; his is turned back "
    f"toward her, laughing. {STYLE}",
 "b09_oranges":
    f"Covered market, morning: G-1483, {G}, {G_CITY}, standing before "
    f"a market wall of stacked oranges and citrus in bright gradient "
    f"rows, her hands half-raised toward it like a pilgrim at an altar, "
    f"her face lit with childlike awe, laughing; RAY, {RAY}, "
    f"{RAY_W}, beside her watching her face instead of the fruit, "
    f"amused. {STYLE}",
 "b09b_taste":
    f"Covered market, morning: G-1483, {G}, {G_CITY}, mid-bite of "
    f"glistening skewered street food, eyes closed, one hand pressed "
    f"flat over her heart like a mourner at a funeral for her old "
    f"life, while the food-stall vendor watches with a fixed polite "
    f"smile and RAY, {RAY}, {RAY_W}, beside her laughs into his "
    f"fist. {STYLE}",
 "b09c_silk":
    f"Market fabric stall hung with bolts of bright cloth: G-1483, "
    f"{G}, {G_CITY}, holding a mustard-yellow knitted scarf pressed "
    f"against her cheek with both hands, eyes closed in complete "
    f"bliss, while RAY, {RAY}, {RAY_W}, watches with fond amusement, "
    f"arms crossed. {STYLE}",
 "b10_plaza":
    f"Sunlit city plaza: G-1483, {G}, {G_CITY} with a gray pigeon "
    f"feather tucked above one ear, crouched low with one arm extended "
    f"toward a strutting iridescent pigeon, mid-speech, her whole face "
    f"alight; RAY, {RAY}, {RAY_W}, laughing beside her; nearby a "
    f"father crouches with a small daughter feeding pigeons, the "
    f"father's polite smile fixed as he turns the girl a few degrees "
    f"away from G, redirecting her attention to her shoes — the "
    f"father and daughter unemphasized in the background of the "
    f"frame. {STYLE}",
 "b10b_couch":
    f"Interior {APT} at night, warm lamps: G-1483, {G}, {G_CITY} with "
    f"the mustard-yellow scarf around her neck, perched cross-legged "
    f"on a sagging dark-green velvet couch running one palm across "
    f"the cushion beside her, a folded blanket on the armrest; RAY, "
    f"{RAY}, {RAY_W}, standing by the kitchen doorway with a mug, "
    f"mid-conversation. {STYLE}",
 "b11_streetlamp":
    f"Night street: G-1483, {G}, {G_CITY}, standing close to a brick "
    f"wall inside the cone of a streetlamp's light, mid-gesticulation "
    f"with both hands — and her shadow thrown up the wall behind her, "
    f"enormous and hard-edged and mid-gesture, taller than the "
    f"building's first storey, the shadow somehow more emphatic than "
    f"she is. {STYLE}",
 "b12_pages":
    f"Apartment doorway, morning, inside {APT}: G-1483, {G}, {G_CITY} "
    f"with a gray pigeon feather above one ear and ink-stained "
    f"fingers, damp-cuffed and bedraggled and luminous, grinning like "
    f"a man holding a discovery, holding up a single page covered edge "
    f"to edge in tiny urgent handwriting; RAY, {RAY}, in a sleep "
    f"tee, looking at her from the kitchen, his coffee stopped "
    f"halfway to her mouth. {STYLE}",
 "b13_more":
    f"City sidewalk, day: G-1483, {G}, {G_DRESS}, talking with both "
    f"hands to a street vendor whose smile is polite and fixed; RAY, "
    f"{RAY}, {RAY_W}, a step behind her, not laughing, watching G "
    f"with an unreadable face. {STYLE}",
 "b13b_air":
    f"Golden hour on a pedestrian bridge over a road: G-1483, {G}, "
    f"{G_DRESS}, standing at the rail with her eyes closed and her "
    f"chin lifted, mouth slightly open as if TASTING the air, arms "
    f"floated out from her sides, the breeze pressing the dress and "
    f"lifting the scarf and her hair; RAY, {RAY}, {RAY_W}, a step "
    f"behind, hands in pockets, watching her. {STYLE}",
 "b13c_song":
    f"Night sidewalk under a run of warm streetlamps: G-1483, {G}, "
    f"{G_DRESS}, mid-stride down the empty pavement, arms swinging "
    f"loose, head thrown back, mouth open mid-song, completely "
    f"unselfconscious, alone in the pools of lamplight. {STYLE}",
 "b14_fivelight":
    f"Interior {APT} at dawn: G-1483, {G}, {G_DRESS}, standing at the "
    f"big window in the exact same clothes as the day before, gesturing "
    f"at the light on the wall, radiant, mid-laugh; behind her RAY, {RAY}, in a "
    f"sleep shirt, sitting up in bed gray and groggy, an alarm clock "
    f"glowing beside her. {STYLE}",
 "b15_notgoing":
    f"Interior {APT}, morning: G-1483, {G}, {G_DRESS}, holding up a "
    f"thick sheaf of handwritten pages with both hands like a "
    f"discovery, mid-speech, eyes bright, grinning at an impossible "
    f"tempo; RAY, {RAY}, {RAY_W}, "
    f"dressed for work at the door, looking back at her, his hand on "
    f"the latch, his face carefully neutral. {STYLE}",
 "b16_reading":
    f"Interior {APT}, evening, warm lamp: RAY, {RAY}, {RAY_W}, "
    f"alone at the kitchen table with a drift of handwritten pages "
    f"spread before her, one page in her hand, her other hand coming "
    f"up over her mouth; the pages nearest the camera are neat, the "
    f"ones farther along crabbed and climbing the margins. {STYLE}",
 "b16b_names":
    f"Extreme close-up insert of a handwritten manuscript title page held "
    f"in a man's ink-stained hand in warm lamplight: at the top, scrawled "
    f"in blue ballpoint pressed so hard it dents the paper, the exact words "
    f"\"LUMINARA SERAPHINA VESPERLIGHT\" in huge lopsided capitals gone "
    f"over three or four times, underlined three times with the last "
    f"stroke tearing the paper, an earlier attempt \"SOLARA\" struck "
    f"through above it, the rest of the page crammed edge to edge with "
    f"cramped slanting handwriting that shrinks toward the bottom and runs "
    f"up the margins, words crossed out, smudges from the side of a hand, "
    f"a coffee ring — feverish, not neat, nothing typeset. {STYLE_TXT}",
 "b17_sitdown":
    f"Interior {APT}, night: RAY, {RAY}, {RAY_W}, seated knee to "
    f"knee with G-1483, {G}, {G_DRESS}, holding both her hands in his "
    f"on his lap, speaking steadily to her; her face is lit up with "
    f"delight, already answering; the pages drift across the table "
    f"behind them. {STYLE}",
 "b18_promise":
    f"Interior {APT}, night, close two-shot: RAY, {RAY}, {RAY_W}, "
    f"searching the face of G-1483, {G}, {G_DRESS}; her expression has "
    f"gone quiet for the first time, meeting her eyes; her thumbs "
    f"pressed over her knuckles. {STYLE}",
 "c01_sleepless":
    f"Interior {APT}, deep night, static wide from the ceiling corner: "
    f"RAY, {RAY}, in a t-shirt, asleep on his side on the bed, one arm "
    f"draped drowsily over G-1483, {G}, who lies beside him fully "
    f"clothed in her sky-blue sundress and yellow scarf, on top of "
    f"the covers, flat on her back, eyes wide open, rigid, "
    f"streetlight through the window putting the frame's shadow "
    f"across the ceiling. {STYLE}",
 "c02_click":
    f"Interior {APT}, deep night: the same bedroom seen from G's "
    f"pillow-level point of view — the window frame's shadow on the "
    f"ceiling reading like a grate, a coat hanging on the door with "
    f"the posture of a watching figure, the drift of handwritten "
    f"pages on the table catching the streetlight like spilled "
    f"evidence. No people in frame. {STYLE}",
 "c04_cascade":
    f"Close-up of RAY, {RAY}, {RAY_W}, in warm daylight, caught "
    f"mid-laugh but with the laugh dying in her eyes — the exact "
    f"instant amusement tips into worry. {STYLE}",
 "d01_floor":
    f"Interior {APT} at dawn, cold light: G-1483, {G}, in the "
    f"sky-blue sundress with the scarf gone from her neck, sitting "
    f"on the floor against the wall beneath the "
    f"window, knees up, arms slack, staring at nothing; RAY, {RAY}, "
    f"in a rumpled tee, frozen halfway out of bed, looking at her. "
    f"{STYLE}",
 "d01b_uniform":
    f"Interior {APT} at dawn, cold light: G-1483, {G}, dressed again "
    f"in her compound uniform, buttoning the grey-blue shirt to the "
    f"collar with both hands, her face blank and resolved; on the "
    f"couch arm "
    f"beside her the sky-blue sundress lies folded with the "
    f"mustard-yellow scarf coiled neatly on top; RAY, {RAY}, in a "
    f"rumpled tee, stands in the kitchen doorway watching, not yet "
    f"understanding. {STYLE}",
 "d02_goback":
    f"Interior {APT} at dawn: close on G-1483, {G}, {G_RET}, seated "
    f"on the floor against the wall, her face even and small and "
    f"terribly calm, eyes lifted just enough to meet someone off "
    f"frame. {STYLE}",
 "d03_walkback":
    f"Exterior morning, wide: a two-lane road toward the compound "
    f"under a flat gray sky, G-1483, {G}, {G_RET}, walking ahead "
    f"alone, the mustard-yellow scarf still knotted at her throat, and "
    f"far behind her at the edge of the grass RAY, {RAY}, "
    f"{RAY_W}, stopped, arms folded, watching her go — his figure "
    f"small over her shoulder. {STYLE}",
 "d04_threshold2":
    f"Morning at the compound perimeter, from inside the dark grass "
    f"looking toward the compound: the boots of G-1483, {G}, {G_RET}, "
    f"the yellow scarf balled in one fist, "
    f"at the hard line where the site lighting begins, the compound "
    f"sitting on the earth beyond like a filing cabinet; she is turned "
    f"looking back over her shoulder, toward the road and the ridge "
    f"trees and the distant small figure of RAY. {STYLE}",
 "d05_stepover":
    f"Morning, wide from inside the compound grounds: G-1483, {G}, "
    f"{G_RET}, the yellow scarf hanging slack from one hand, one step inside the line of compound light, back "
    f"straight, shoulders lowering — the posture of a man setting "
    f"down something heavy carried a long way. {STYLE}",
 "d06_flower2":
    f"The fractured concrete walkway: the small weed with its "
    f"button-sized vivid yellow flower, and the boots and legs of "
    f"G-1483, {G}, {G_RET}, no color on her anywhere, stopped beside it "
    f"mid-stride, seen from "
    f"knee height — paused, not crouching. {STYLE}",
 "d07_missed":
    f"Interior {OFFICE}: G-1483, {G}, {G_RET}, rumpled and hollowed, "
    f"four days of city on her, seated on the visitor chair gripping "
    f"her knees, while M-201, {M201}, {M201_W}, looks at her across "
    f"the desk, taking in the state of her, her own glasses still on. "
    f"{STYLE}",
 "d07b_tag":
    f"Insert shot, very close, warm desk-lamp light: a white lanyard "
    f"on a rumpled grey-blue uniform shirt, its plastic ID card "
    f"printed with the exact text \"G-1483\" — and taped directly "
    f"over the card, half covering it, a small white paper nametag "
    f"hand-lettered in careful ink capitals with the exact word "
    f"\"LUMINARA\", the tape peeling at one corner. {STYLE_TXT}",
 "d08_regulator":
    f"Interior {OFFICE}: M-201, {M201}, {M201_W}, leaning forward "
    f"over her folded hands, reading glasses off, speaking evenly and "
    f"directly to G-1483, {G}, {G_RET}, whose head is bowed; the "
    f"desk lamp warm between them, the gray floor far below the glass "
    f"wall behind her. {STYLE}",
 "d09_notmonsters":
    f"Interior {OFFICE}, close on M-201, {M201}, {M201_W}, her "
    f"glasses off, her level gaze aimed just past the camera, her "
    f"composed face allowing one degree of warmth — the face of "
    f"someone saying a thing she has needed said to her. {STYLE}",
 "d10_pressed":
    f"Insert shot, very close: under the glass protector of a metal "
    f"desk, a small pressed flower, faded almost to the desk's color, "
    f"its stem flattened in a fan; the warm desk-lamp light raking "
    f"across the glass. {STYLE}",
 "d11_seventeen":
    f"Interior {OFFICE}: M-201, {M201}, {M201_W}, alone, drawing an "
    f"incident form toward her with a stamp beside it, not looking "
    f"up, her glasses back on, the visitor chair empty across the "
    f"desk. {STYLE}",
 "e01_room12":
    f"Interior of a small warm-lit procedure room: G-1483, {G}, "
    f"{G_RET}, reclined in a padded chair with soft arm straps, a "
    f"visor-like headset lowered over her eyes open at the bottom, "
    f"while the OPERATOR, {OPER}, {OPER_W}, adjusts a dial on a small "
    f"equipment cart beside him, conduit shadows on the wall. {STYLE}",
 "e02_drain":
    f"Interior procedure room, close on G-1483, {G}, reclined, the "
    f"visor over her eyes, her jaw tight and her hands gripping the "
    f"armrests under the straps; the OPERATOR's pale-green sleeve "
    f"and the cart soft in the background. {STYLE}",
 "e04_dialback":
    f"Interior procedure room: the OPERATOR, {OPER}, {OPER_W}, "
    f"leaning close over G-1483, {G}, in the chair, one hand on the "
    f"dial of the cart, his tired kind face mildly chagrined, "
    f"unhurried — the expression of a man adjusting a shower tap for "
    f"a guest. {STYLE}",
 "e05_settled":
    f"Interior procedure room, from G's low angle in the chair: the "
    f"OPERATOR, {OPER}, {OPER_W}, leaning in to check her pupils, "
    f"tired kind eyes, the coffee stain shaped like a comma on his "
    f"cuff; behind him the equipment cart worn friendly institutional "
    f"green, the light late-afternoon yellow-white. {STYLE}",
 "f01_drawer2":
    f"Close shot at the desk in {ASSEMBLY}: G-1483, {G}, {G_UNI}, "
    f"clean and rested before her ordinary beige monitor of numbers, a small glass pendant on a cord at her throat, "
    f"one hand on the half-open under-desk supply drawer, a small "
    f"complete smile just arriving. {STYLE}",
 "f02_breakroom2":
    f"Interior of {BREAKROOM}, same framing as before: G-1483, {G}, "
    f"{G_UNI}, mid-deadpan-performance with her nutrient bar raised, "
    f"while H-2210, {WORKER_M}, and G-0776, {WORKER_W}, both in the "
    f"identical blue-shirt uniform, are caught mid-laugh — one "
    f"snorting, one with a "
    f"rusty unpracticed grin — and a fourth worker at the next table "
    f"has turned around to watch. {STYLE}",
 "f02b_lucy":
    f"Interior of {BREAKROOM}: H-2210, {WORKER_M}, and G-0776, "
    f"{WORKER_W}, standing with their trays at the door mid-leave, "
    f"both turned back toward G-1483, {G}, {G_UNI}, who still sits at "
    f"the round table, one hand flat on it, her face open and "
    f"uncertain — and both their faces entirely matter-of-fact, one "
    f"of them nodding. {STYLE}",
 "f02c_call":
    f"Interior {ASSEMBLY} at end of day, warm late light through high "
    f"windows, the hall behind empty: G-1483, {G}, {G_UNI}, sitting "
    f"at her desk turned toward her ordinary beige monitor, which "
    f"fills the near third of frame showing a plain video-call window "
    f"with the grinning face of RAY, {RAY}; she is mid-laugh, the little glass pendant at her throat, one "
    f"hand raised toward the screen in a small wave. {STYLE}",
 "f03_stream2":
    f"Overhead god-shot looking straight down into {CORRIDOR}: ONE "
    f"single-file column of workers in the identical compound uniform — pale grey-blue shirts, gray slacks, white lanyards — flows "
    f"along the corridor's center line, each worker mid-stride, and "
    f"bends in a WIDE generous unhurried arc around G-1483, {G}, "
    f"{G_UNI}, who stands at ease in the blade of golden sunlight at "
    f"the center of the frame, her calm face upturned straight toward "
    f"the overhead camera; the line rejoins beyond her; nobody stands "
    f"outside the line, the rest of the floor is empty. {STYLE}",
 "f04_skylight2":
    f"Extreme low angle straight up the nine-story concrete light "
    f"shaft from the reference image: streaming gold light, deep "
    f"patient saturated blue sky in the square skylight, small "
    f"unscheduled white clouds drifting. {STYLE}",
 "g01_karaoke":
    f"Small warm karaoke bar stage at night: G-1483, {G}, {G_CIV}, "
    f"gripping a microphone in both hands mid-note, eyes shut tight, "
    f"grinning through the note, colored bar lights on her face; at "
    f"a small table below RAY, {RAY}, wearing a dark henley, cheers "
    f"with one fist and a drink raised. {STYLE}",
 "g02_goodnight":
    f"Night at the compound perimeter: the hard line where the "
    f"compound's flat white site lighting ends, and stopped just "
    f"outside it a battered old hatchback with its headlights on, "
    f"RAY, {RAY}, leaning out the driver's window with an easy grin; "
    f"G-1483, {G}, {G_CIV}, already a step INSIDE the line, turned "
    f"back toward the car mid-wave, lit half by headlights and half "
    f"by compound white, entirely at ease. {STYLE}",
 "g03_bed":
    f"Dormitory at night, dim and warm: G-1483, {G}, tucked under a "
    f"gray blanket in her bunk, eyes heavy-lidded and closing, a "
    f"small settled smile, the glass pendant on its cord at her "
    f"throat; on the wall beyond her bunk, soft and out of focus, "
    f"the framed sun poster from the break room glows gently in the "
    f"warm night light like a small rising sun. {STYLE}",
}

# ------------------------------------------------------------- clips ----
# Film-pass clip prompts. CLIPS[shot] is the full beat text — action in
# order, dialogue verbatim in typographic quotes; make_clips.py wraps it
# in the motion, voice, style and identity locks and sizes the duration
# from the shot's TTS lines (dognapped pattern). Clips generate NEUTRAL
# like the frames — every grade phase is applied at assembly.
# PILOT SUBSET first (2026-08-29): five shots exercising the batch
# risks — the lockstep choreography, a two-lead city dialogue, a
# three-speaker breakroom scene, the mania singing shot, the procedure
# room.

MOTION = ("The scene plays in natural real-time motion — everyone acts "
          "at full lifelike speed and actions complete; hair and "
          "clothing move naturally.")
SPEECH_CLOSE = ("Only the characters visible on screen speak, mouths "
                "moving naturally in sync with their words; there is no "
                "narrator and no voiceover; nobody offscreen speaks; no "
                "extra dialogue beyond the quoted lines.")
MUTELOCK = ("This is a completely silent film: nobody speaks, no lips "
            "move, there is no narrator and no voiceover, no music "
            "plays on screen.")
# the singing shots: the mouth performs the song (audio is laid at mix),
# but no WORDS are spoken and nothing else makes sound
SINGLOCK = ("She sings continuously — her mouth moves in full "
            "open-mouthed joyful song from first frame to last, never "
            "falling silent — but no words are spoken; there is no "
            "narrator and no voiceover; nobody else appears.")
STYLELOCK = ("The footage stays photorealistic live-action cinema — a "
             "quiet science-fiction drama shot on a digital cinema "
             "camera with sharp spherical lenses, naturalistic "
             "motivated lighting, neutral true-to-life color, deep "
             "focus; NOT animation, NOT a painting. No on-screen text "
             "or captions appear beyond any text already in the start "
             "image, which stays exactly as in the start image.")
IDLOCK = ("Every character keeps exactly the face, build and clothes "
          "from the start image and the reference images; each named "
          "character appears exactly once; no extra people enter the "
          "frame beyond those in the start image.")

ACCENT = {
    "g": ("G-1483 speaks in a bright quick warm natural AMERICAN "
          "accent — never British, never flat — charisma as her "
          "resting state, her voice matching the {ref} audio "
          "reference"),
    "ray": ("RAY speaks in a relaxed dry casual natural AMERICAN "
            "accent — never British, never theatrical — his voice "
            "matching the {ref} audio reference"),
    "m201": ("M-201 speaks in a level composed unhurried natural "
             "AMERICAN accent — never British — her voice matching "
             "the {ref} audio reference"),
    "oper": ("THE OPERATOR speaks in a mild kindly natural AMERICAN "
             "accent — never British, never clinical-cold — his voice "
             "matching the {ref} audio reference"),
    "h22": ("THE HEAVYSET MAN speaks in a flat deadpan natural "
            "AMERICAN accent — never British — his voice matching the "
            "{ref} audio reference"),
    "g07": ("THE THIN WOMAN speaks in a dry matter-of-fact natural "
            "AMERICAN accent — never British — her voice matching the "
            "{ref} audio reference"),
}

# lines laid over the clip at assembly, not performed on screen
OVERLAY = {}

# PILOT FINDING (2026-08-29, b09_oranges): Seedance read "LUMINARA" as
# "Lumen Nara". Phoneticize the invented names in every CLIP prompt
# (playbook: names mangle in every channel that reaches a voice model).
CLIP_PHON = {"LUMINARA": "Loo-mih-NAH-rah", "Solara": "So-LAH-rah"}

# duration overrides (seconds) for mute shots whose action needs more
# room than their animatic hold
CLIP_DUR = {"a04_stream": 6, "b13c_song": 11}

# refs overrides where spec.REFS is wrong for VIDEO (none yet)
CLIP_REFS = {}

# shots where the mute lock is SINGLOCK, not MUTELOCK
SINGING = {"b13c_song"}

CLIPS = {
 "a04_stream":
    f"Overhead god-shot looking straight down; the camera does not "
    f"move. A single-file column of workers in the identical compound "
    f"uniform — pale grey-blue shirts, gray slacks, white lanyards — "
    f"walks the corridor's center line at full ordinary walking pace, "
    f"evenly spaced one behind another; the column ENTERS from the "
    f"far end of the corridor at the top of the frame, bends in a "
    f"smooth arc around G-1483, {G}, {G_UNI}, who stands motionless "
    f"at the center of the frame with her face upturned straight "
    f"toward the camera, and continues PAST her, rejoining the "
    f"center line and walking on OUT of the bottom of the frame — a "
    f"river flowing one way around a stone, never a circle: no "
    f"worker circles back, no worker passes her twice, everyone "
    f"travels in the same single direction from the top of the frame "
    f"to the bottom; nobody stops, nobody else looks up, and the "
    f"flow of walkers never breaks from first frame to last.",
 "b09_oranges":
    f"Morning in a covered market before a towering wall of stacked "
    f"oranges and citrus. G-1483, {G}, {G_CITY}, raises both hands "
    f"toward the fruit like a pilgrim at an altar and declares, "
    f"beaming, quick and bright: “The number isn't a name. I've "
    f"decided I get a real one. As of this morning I am LUMINARA.” "
    f"RAY, {RAY}, {RAY_W}, standing beside her and watching her face "
    f"instead of the fruit, says dryly: “Yesterday it was Solara.” "
    f"She lifts her chin, entirely serious, and answers: “Solara was "
    f"a first draft.” He laughs. The background market shoppers stay "
    f"in the background, indistinct, none of them turning toward the "
    f"camera. The camera does not move.",
 "f02b_lucy":
    f"Interior of a small institutional break room. THE HEAVYSET "
    f"MAN, {WORKER_M}, and THE THIN WOMAN, {WORKER_W}, both in the "
    f"identical pale grey-blue uniform shirt with white lanyard, "
    f"stand at the door holding their trays, turned back toward "
    f"G-1483, {G}, {G_UNI}, who sits at the round metal table with "
    f"one hand flat on it. She says, halting and hopeful: “Hey — um. "
    f"Before you go. I've been trying out Lucy. Instead of the "
    f"number. Only if it's — you don't have to.” The heavyset man "
    f"answers, entirely matter-of-fact: “Okay.” The thin woman nods "
    f"once and says as the two of them turn to go: “Sure. See you "
    f"later, Lucy.” G-1483 sits back with a small smile just "
    f"arriving. The camera does not move.",
 "b13c_song":
    f"Night on an empty sidewalk under a run of warm streetlamps. "
    f"G-1483, {G}, {G_DRESS}, strides down the middle of the "
    f"pavement at full pace, arms swinging free, head thrown back, "
    f"singing at the top of her lungs, completely unselfconscious, "
    f"alone in the pools of lamplight; the dress and scarf and her "
    f"hair swing with her stride. The camera glides backward ahead "
    f"of her, keeping her centered as she walks toward it.",
 "e01_room12":
    f"Interior of a small warm-lit procedure room. G-1483, {G}, "
    f"{G_RET}, reclines in the padded chair, a visor-like headset "
    f"lowered over her eyes, her hands resting under the soft arm "
    f"straps. THE OPERATOR, {OPER}, {OPER_W}, stands beside the "
    f"chair adjusting a dial on the small equipment cart, talking "
    f"her through it in the unhurried tone of a man adjusting a "
    f"shower tap for a guest: “Up here. Arms on the rests — straps "
    f"are just so you don't jump; some people jump. Not painful. "
    f"You'll feel — a settling. Beginning now. Small steps.” He "
    f"turns the dial a small careful click as he finishes. She lies "
    f"still, her jaw tight. The camera does not move.",
}
