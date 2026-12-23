"""NO COLO: a mãe. Fonte única das fichas, dos quadros iniciais e dos movimentos.
Uma cor só em cada filme: aqui, o amarelo da mantinha."""
FILME = "colo"
ESTILO = ("STYLE: original theatrical 3D animated feature film, sophisticated stylization, slightly large eyes, believable proportions, real skin, "
          "hair, linen and wool detail, skin translucency. Anamorphic lens, shallow depth of field, clean neutral whites, deep clean blacks. A calm natural "
          "world of chalk white, stone grey and muted green, in which the only strongly saturated colour is YELLOW: one small hand-knitted blanket. "
          "Not sepia, no amber wash, no golden filter. One clear subject, strong silhouette.")
DORA30 = ("DORA at 30: warm brown skin, long black curly hair loosely tied back, thick expressive eyebrows, a small beauty mark on her left cheek, "
          "small round gold earrings, slim strong arms, plain white cotton dress")
DORA85 = ("DORA at 85: very small and thin, warm brown skin with deep soft wrinkles, short snow-white curly hair, a small beauty mark on her left "
          "cheek, small round gold earrings, plain white cotton dress under a light grey knitted cardigan")
CAIO3 = "CAIO at 3: a small boy, warm brown skin, big loose black curls, round cheeks, white t-shirt, dark navy shorts, barefoot"
CAIO9 = "CAIO at 9: a skinny boy with long legs, warm brown skin, short black curls, white t-shirt, dark navy shorts, worn leather sandals"
CAIO56 = ("CAIO at 56: a sturdy man, warm brown skin, short curly salt-and-pepper hair, short grey beard, tired kind eyes, dark navy linen shirt with "
          "rolled sleeves over a white t-shirt, beige trousers")
MANTA = "the small hand-knitted bright yellow blanket with a scalloped edge"
ESCADA = "the long narrow stairway of old grey stone steps that climbs straight up the steep green hill to one small wind-bent tree at the very top"
FICHAS = {
 "c-dora30": f"Character portrait, three-quarter view, waist up, plain soft grey background, even light: {DORA30}. Warm, strong, joyful expression.",
 "c-dora85": f"Character portrait, three-quarter view, waist up, plain soft grey background, even light: {DORA85}. The SAME woman as in the reference picture, fifty-five years older: same bone structure, same nose, same eyes. Tender, fragile, bright eyes.",
 "c-caio3": f"Character portrait, full body, plain soft grey background, even light: {CAIO3}. Joyful expression.",
 "c-caio9": f"Character portrait, full body, plain soft grey background, even light: {CAIO9}. The SAME boy as in the reference picture, six years older. Laughing.",
 "c-caio56": f"Character portrait, three-quarter view, waist up, plain soft grey background, even light: {CAIO56}. The SAME person as the boy in the reference picture, now a grown man of 56: same eyes and same nose. Gentle, moved expression.",
 "c-escada": f"Place study, nobody in it, seen from the foot of the hill, clear neutral daylight: {ESCADA}. A dirt road passes at the foot of the stairs. Pale sky. No sea visible from here.",
 "c-alto": "Place study, nobody in it, seen from behind the viewpoint: the top of the green hill, one small wind-bent tree at the right, one low stone bench at the left, short grass, and in front, far below, the immense silver-blue sea and an empty road along the shore. Clear neutral daylight.",
}
# De quem cada ficha é derivada (a mesma pessoa em outra idade)
DERIVA = {"c-dora85": ["c-dora30"], "c-caio9": ["c-caio3"], "c-caio56": ["c-caio3"], "c-alto": ["c-escada"]}
# id, segundos gerados, fichas ou quadros de referência, quadro inicial, movimento
C = [
("C01", 6, ["c-dora85", "c-caio56", "c-escada"],
 f"Wide symmetrical shot from behind, at the foot of the hill, overcast pale morning. In the lower third, seen from behind and small in the picture: {DORA85}, sits in a simple old wheelchair, and {CAIO56}, stands beside her with one hand on her shoulder. Both look up at {ESCADA}. The stairway fills the picture and looks endless. The wheelchair stands right before the first step.",
 "A breeze moves the grass. The old woman slowly lifts her face toward the top of the stairs. The man looks up too and gently presses her shoulder. Very slow push-in."),
("C02", 5, ["c-dora85", "c-escada"],
 f"Close-up, front view, soft overcast light: {DORA85}, looks up past the camera toward the top of the hill, eyes bright with longing. Behind her, out of focus, a man's hand in a dark navy sleeve rests on the handle of the wheelchair.",
 "Her eyes shine with longing. Then she lowers her gaze, gives a small resigned smile and gently shakes her head, as if to say it does not matter. Very slow push-in."),
("C03", 5, ["c-caio56", "c-escada"],
 f"Close-up, three-quarter view, soft overcast light: {CAIO56}, looks down at someone out of the picture, moved. Behind him, out of focus, the grey stone steps going up.",
 "He looks down, swallows, then slowly turns his eyes to the stone steps beside him. His gaze gets lost in a memory and softens. Very slow push-in."),
("C04", 5, ["c-caio3", "c-escada"],
 f"Point of view of a standing adult looking down, high angle, bright sunny day, the child in the exact centre of the picture: {CAIO3}, stands on the first grey stone step, looks straight up into the camera with a huge hopeful smile and lifts BOTH arms high toward the camera, asking to be picked up. {MANTA} hangs around his shoulders. Green grass around the step.",
 "The little boy stretches both arms up to the camera, opening and closing his small hands, rising on tiptoe, laughing. The camera moves slightly down toward him."),
("C05", 5, ["c-dora30", "c-caio3", "c-escada"],
 f"Medium shot from the front, slightly low angle, bright sunny windy day: {DORA30}, climbs the grey stone stairway toward the camera carrying {CAIO3}, in her arms, wrapped in {MANTA}. His head rests on her shoulder and one small hand is in her curls. Below them, out of focus, the stairs, green grass and white village houses.",
 "She climbs step by step toward the camera, smiling, her hair moving in the wind. The boy plays with a curl of her hair and nestles his head on her shoulder. The camera moves back with them."),
("C06", 5, ["c-dora30", "c-caio3", "c-alto"],
 f"Wide shot from behind at the top of the hill, bright clear day: {DORA30}, stands in the centre with {CAIO3}, sitting on her arm; both are seen from behind. {MANTA} is around the boy and flies in the wind like a flag. The small wind-bent tree is at the right, the low stone bench at the left. In front of them the immense silver-blue sea.",
 "The yellow blanket flies in the wind. The little boy points at the sea with one arm. The mother rests her head against his. The sea glitters. The camera slowly rises."),
("C07", 5, ["c-dora30", "c-caio3"],
 f"Night, heavy rain, an empty village street with wet cobblestones and one cold white street lamp: the same woman, DORA at 30, soaked black curly hair, wearing a heavy, opaque, buttoned dark grey wool coat down to the knees over her white dress, runs toward the camera holding {CAIO3}, feverish and asleep, tightly wrapped in {MANTA}, her hand protecting his head. Fear and determination in her eyes. Medium-wide shot.",
 "She runs toward the camera through the rain, breathing hard, holding the child tight and covering his head with her hand. Water splashes under her feet. The camera moves back with her."),
("C08", 6, ["c-dora30", "c-caio9", "c-escada"],
 f"Bright sunny day, halfway up the grey stone stairway, seen from a few steps above, looking slightly down the stairs, medium shot: the same woman, DORA, now 36, white cotton dress, black curly hair tied back, stands facing the camera, out of breath and smiling, and lowers {CAIO9}, onto the stone step in front of her, holding him by the waist. He is already too big for her arms: his sandals are just touching the stone and his arms are still around her neck, so we see his back and her face over his shoulder. {MANTA} hangs over her shoulder. Below them the stairs go down to the green valley.",
 "His feet touch the step. He lets go of her neck, turns around laughing toward the camera and runs up the stairs past the camera, out of the picture. She stays alone on the stairs, breathless, her arms still open and empty. Static camera."),
("C09", 6, ["c-dora30", "c-escada"],
 f"Medium close-up, front view, halfway up the stairs, bright windy day: the same woman, DORA, now 36, white cotton dress, black curly hair tied back, alone, looks up toward the top of the stairs. Her arms are still half open and curved in the shape of holding a child, but they are EMPTY; {MANTA} hangs from one hand. A smile that is just starting to fade.",
 "She looks at where he ran. Her smile slowly fades. She looks down at her empty arms, then slowly gathers the yellow blanket and hugs it to her chest. Very slow push-in."),
("C10", 5, ["c-dora30", "c-escada"],
 f"Wide shot, pale morning, on the dirt road at the foot of the green hill with the stone stairway: the same woman, DORA, now 47, the first grey streaks in her tied-back black curls, white cotton dress, seen from behind in three-quarter view, stands alone in the middle of the road holding {MANTA}, folded, against her chest. Ahead of her an old small white bus is driving away and a young man's arm in a dark navy sleeve waves from a window.",
 "The bus drives away down the road, raising pale dust, the arm waving from the window until it is far. She slowly raises one hand and keeps it in the air. Static camera."),
("C11", 5, ["c-dora30", "c-alto"],
 f"Wide symmetrical shot from behind at the top of the hill, summer, clear light: the same woman, DORA, now 58, dark grey curly hair, white cotton dress, sits ALONE on the low stone bench beside the wind-bent tree full of green leaves, looking at the sea and at the empty road along the shore. The place beside her on the bench is empty and {MANTA} lies there, folded.",
 "She sits still, looking at the sea and the empty road. The leaves and her hair move in the wind. Clouds pass. Static camera."),
("C12", 5, ["C11", "c-dora85"],
 "EXACTLY the same framing, bench, hill and camera position as the first reference picture, twenty years later, in winter, pale cold light: the same woman, now 78, smaller and thinner, curved back, snow-white curly hair, light grey knitted cardigan over a white dress, seen from behind, sits alone in the same place on the same stone bench. The same tree now has bare branches. The yellow blanket, folded, is still on the empty place beside her.",
 "She sits still, small, her white hair moving in the cold wind. She slowly rests her hand on the yellow blanket beside her. Static camera."),
("C13", 5, ["c-caio56", "c-dora85", "c-escada"],
 f"Soft overcast light, foot of the stairs, medium two-shot in profile: {CAIO56}, kneels on one knee in front of the wheelchair and puts {MANTA}, old and worn, around the shoulders of {DORA85}, who sits in the wheelchair. She looks down at the blanket, touched, remembering. The first grey stone steps behind them.",
 "He wraps the yellow blanket around her shoulders with care. She touches the wool with her thin fingers, remembering, and slowly looks up at him. Very slow push-in."),
("C14", 5, ["C04", "c-dora85"],
 f"EXACTLY the same high-angle point of view and the same centred composition as the first reference picture, in which a small child lifts both arms to the camera. Now, fifty years later, soft overcast light: {DORA85}, sits in a simple old wheelchair in front of the first grey stone step, {MANTA} around her shoulders. She looks straight up into the camera with shy, shining eyes and lifts BOTH thin arms high toward the camera, asking to be picked up like a little child. No child in the picture.",
 "The old woman stretches both thin arms up to the camera, her fingers opening, with a shy childlike smile, her eyes filling with tears. The camera moves slightly down toward her."),
("C15", 6, ["c-caio56", "c-dora85", "c-escada"],
 f"Medium shot, side view, foot of the stairs, soft overcast light: {CAIO56}, has just lifted {DORA85}, out of the wheelchair and holds her in both arms like a child, {MANTA} around her. She is tiny. Her arms are around his neck and her white head rests on his shoulder. He looks at her, stunned by how light she is, his eyes wet. The empty wheelchair stands beside them.",
 "He holds her in his arms and stops, surprised at how light she is. His eyes fill with tears. She nestles her head on his shoulder. He breathes in and turns his face toward the stairs. Slow push-in."),
("C16", 6, ["c-escada", "c-caio56", "c-dora85"],
 f"Wide low-angle shot from the foot of the hill: in the foreground at the left, large and slightly out of focus, the EMPTY wheelchair. Beyond it, seen from behind, the man with salt-and-pepper curls and dark navy shirt climbs {ESCADA}, carrying the tiny white-haired old woman in his arms, {MANTA} trailing in the wind. Above the hill the clouds are opening and the first clean sunlight comes through.",
 "He climbs step by step, steady, carrying her in his arms. The yellow blanket waves in the wind. The clouds open and the light slides down the green hill. The empty wheelchair stays still in the foreground. Static camera."),
("C17", 5, ["c-caio56", "c-dora85", "C15"],
 f"Medium close-up from the front, a little above them, while he climbs the hill toward the camera: {CAIO56}, carries {DORA85}, in both arms, one arm under her knees and one arm around her back, as in the last reference picture. She is tiny. Her eyes are closed, her head rests on his shoulder, she smiles, and her thin hand strokes the curls at the back of his head. He is sweating, breathing hard, his eyes wet. {MANTA} around her shoulders. Behind and far below them, out of focus, the grey stone stairs go down the green hill to a tiny empty wheelchair on the road. Clean sunlight.",
 "He climbs step by step toward the camera, breathing hard, a tear running into his beard. She keeps her eyes closed and slowly strokes the curls at the back of his head, the way one strokes a child. The camera moves back with them."),
("C18", 6, ["C06", "c-caio56", "c-dora85"],
 f"EXACTLY the same framing and composition as the first reference picture, fifty years later: at the top of the same hill, seen from behind, the same wind-bent tree at the right, now old and thick, the same stone bench at the left. In the centre {CAIO56}, stands with tiny {DORA85}, sitting in his arms; both are seen from behind. {MANTA} is around her and flies in the wind like a flag. In front of them the immense silver-blue sea, with sunbeams breaking through the clouds. No child in the picture.",
 "The yellow blanket flies in the wind. The man frees his left arm and points at the sea with it, showing it to his mother. She keeps both arms around his neck and does not look at the sea: she slowly turns her head and looks at his face. Sunbeams move on the water. The camera rises only a little."),
("C19", 7, ["c-caio56", "c-dora85", "C18"],
 f"Close-up, front view, at the top of the green hill, seen from the side of the sea, both faces very close and lit by clean bright light: {CAIO56}, holds his mother in his arms and looks straight ahead over the camera at the sea, amazed. {DORA85}, does NOT look at the sea: she looks only at his face, with endless tenderness, her thin hand starting to touch his grey beard. {MANTA} around them. Behind them, out of focus: only the green grass of the hilltop, the old wind-bent tree and the open sky. No rocks, no cliffs, no water behind them.",
 "He looks ahead at the sea. She keeps looking only at his face and slowly caresses his grey beard with her thin hand. He notices, turns to her, and they gently rest forehead against forehead and close their eyes. Very slow push-in."),
]
# Letreiros (feitos em código): cena, segundo em que entra, texto e, se precisar, a altura na tela
FRASES = [("C01", .7, "Minha mãe queria ver o mar mais uma vez.", 330, 2.6), ("C04", .4, "Quando eu pedia colo, ela nunca dizia não."),
          ("C07", .4, "Nem de madrugada, nem na chuva."),
          ("C08", .5, "Um dia ela me pôs no chão."), ("C09", 1.4, "Foi a última vez. Ninguém avisou."), ("C10", .5, "Eu fui viver a minha vida."),
          ("C11", .5, "Ela continuou subindo para me esperar."), ("C15", 1.0, "Ela estava tão leve."), ("C19", 1.2, "Ela nem olhou para o mar.")]
