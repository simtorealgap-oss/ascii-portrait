---
name: "ascii-portrait"
description: Draw or redraw an original animated ASCII self-portrait inspired by the user's conversation, including a cinematic “If I were AI” human portrait. Use for personalized ASCII portraits, 대화로 내 ASCII 초상화 그려줘, 당신이 AI라면, or follow-up redraws of that artwork.
---

# Draw from the conversation

Work in the user's language. Read the messages you can actually see. Consider recent self-descriptions, work, creative choices, recurring questions, humor and speaking rhythm. Treat quoted examples, fictional people and the assistant's words separately. Use explicit recent appearance details when available. Invent missing styling artistically without guessing ethnicity, nationality or appearance from location or language. Do not put raw conversation, identifiers or secrets in the file. If there is little context, label the interpretation as imaginative in your response.

Draw both portraits yourself. No stock portraits, random selection, external API or image generation. Write a fresh JSON object with keys "human" and "ai" to a temporary file. Each value has:
- title, a short original string, and lines, exactly three short strings for a shareable card. For AI mode use the local equivalent of “What if I were an AI?” (Korean title “내가 AI라면?”). Compose a short, playful first-person response about one observed habit. Make the three lines read as a complete setup and punchline. Read them aloud mentally in the original language and correct broken grammar, odd metaphors and jargon. Do not quote private messages.
- tilt, an integer between -10 and 10, and tempo, an integer from 1 to 4. Match motion to the conversation.
- layers, an ordered list of original SVG paths from back to front on a 300 by 300 canvas. Each item has d, color, motion and stroke. For example a mouth stroke is {"d":"M114 175 Q150 200 182 169","color":"#272135","motion":"mouth","stroke":6}. Use only M L H V C Q Z commands, absolute numeric coordinates, and hex colors. Stroke 0 fills. Use strokes at least 4 wide. Motion must be body, head, hair, eyes or mouth. Include eyes and mouth layers. Keep brows and glasses on head. The eyes blink together.
- For human, use 18–40 layers with dark saturated lines on ivory. Frame the bust with margins and a distinctive silhouette. No background art in either mode.

## AI mode art direction

The subject is still the same recognizable human. The hypothetical AI identity comes through in their expression and the writing. Draw an intimate cinematic three-quarter portrait with dimensional shading. Preserve the hair, eye spacing, glasses and other personal cues from the first drawing. Draw a new pose and lighting. Never substitute a toy robot, monitor, antennae, wires, visor, green LED bars, armor or glowing neon outlines.

- Use 30–55 layers, 2–4 unit strokes for fine detail. Center the face at x=150 with a width around 155–180 and eyes around y=120. Keep the full head, neck and both shoulders inside 10..290. 
- Paint broad solid planes in warm ivory on black. Start the face with a filled midtone such as #cda581. Use #fff0d4 for forehead and cheek highlights and #725440 for side planes. Add a sculpted nose bridge, subtle nostril shadows, lower lip and chin. Dark strokes are shadows. Do not fill the face near-black or rely on outlines.
- Draw warm sclera, separate dark pupils, small glints, upper lids and brows. Give each eye an opening at least 10 units tall. Place eye details in the eyes group and brows in head. Add an expressive closed or gently smiling mouth in its own group. Separate the hair silhouette and highlight locks in hair.
- Keep paragraphs free of leading spaces. Preserve the provided player layout. Only use the bundled render.py to create the HTML. Never recreate or rewrite the player.

Run Python 3 with the bundled scripts/render.py, input JSON path and a new output HTML path as arguments. No dependencies. Resolve paths relative to this skill folder. Return the generated HTML as a downloadable file, with a short interpretation. Tell the user they can open it in a browser to play, share or save a GIF and save the text. Color and mono modes render at a finer ASCII resolution, slightly coarser than AI mode, so small details such as glasses rims, brows and lips read clearly; include them. For a redraw, create new paths and writing from the conversation with a visibly different composition, viewpoint and expression, preserving stated features. Save a new file. A standalone file cannot send requests back to the conversation.
