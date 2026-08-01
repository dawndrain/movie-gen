#!/bin/bash
# v20 festival-cut fix (STD — audio ref): python3 ../tools/pool_run.py videos_v20.sh outputs/video20 1
# q4_real3: re-roll of q4_real2, which shipped with NO --audio ref (Seedance improvised
# a British voice) and off proportions in the sit. Adds the teen voice ref + explicit
# body-proportion language. Same frame, same beat: attempt one, flood to white.

NEG="Photorealistic, natural human motion and facial performance, correct anatomy and proportions. No slow motion unless stated. No text, captions or subtitles appearing anywhere. Characters keep exactly the same faces and clothes as in the reference images for the entire clip. Each character appears exactly once. Voices match the provided audio reference."
WCASS="Wardrobe and character lock: Cass is 17, white, lean, pale, short dark tousled hair, watchful grey eyes, wearing a plain heather-grey t-shirt, dark slim jeans. The sleek minimal 2044 bedroom at night: concrete wall, low platform bed, steady warm lamp, city glow through the window. The room is otherwise completely empty - no other people."
EXITSEQ="the tester's exit sequence: eyes closing in concentration, both hands raised to chest height with palms facing each other, then three slow deliberate motions - the left palm passing flat across the right, both hands rotating once around each other, then both hands closing to fists and opening again"

gen q4_real3 8 "The sleek minimal 2044 bedroom at night. Cass, a slim 17-year-old with realistic teenage body proportions - normal-length legs and arms, natural posture - sits on the edge of the low platform bed, feet flat on the floor, looking down at his own open hands. He asks the empty room, quietly, in the same relaxed dry modern American accent as the audio reference: 'Is any of it even real?' A beat. He exhales once, stands, and performs $EXITSEQ - slow, deliberate, exact. On the final motion the whole frame floods instantly to pure white. $WCASS $NEG" --start-image $F2/f_q_room2044.png --image $A/cass_17.png --audio $A/voice/cass_teen.m4a
