"""DEPOIS EU LIGO: o pai. Fonte única das fichas, dos quadros iniciais e dos movimentos.
Uma cor só em cada filme: aqui, o azul do telefone, do fio e do lápis."""
FILME = "ligo"
ESTILO = ("STYLE: original theatrical 3D animated feature film, sophisticated stylization, slightly large eyes, believable proportions, real skin, "
          "hair, wool and paper detail, skin translucency. Anamorphic lens, shallow depth of field, clean neutral whites, deep clean blacks. A quiet "
          "world of chalk white, grey wood and muted grey-green, in which the only strongly saturated colour is COBALT BLUE: the old rotary telephone, "
          "its wire, the scarf and the pencil. Not sepia, no amber wash, no golden filter. Every screen is blank. One clear subject, strong silhouette.")
ANT = ("ANTONIO, 84: thin, light olive weathered skin with deep wrinkles, white hair neatly combed back, big white moustache, large ears, white shirt "
       "buttoned to the neck, grey knitted vest, dark trousers")
HEL = "HELENA, 56: light olive skin, chin-length dark hair with one wide silver streak at the front, thin round glasses"
TRAB = "charcoal blazer over a white blouse, a cobalt-blue silk scarf around her neck"
CASA_ = "a plain light grey sweater"
RUA = "a dark grey raincoat over a light grey sweater, a cobalt-blue silk scarf around her neck, soaked by the rain"
SALA = ("the small living room of an old country house: white walls, grey wooden floor, one worn grey armchair and, beside it, a small round wooden table "
        "with ONE old cobalt-blue rotary telephone with a coiled cord; a window with a light white curtain")
QUINTAL = ("a small white country house with a grey roof, one tall wooden telephone pole in the yard with ONE cobalt-blue wire running to the house, one big "
           "tree and a wooden bench under it")
FICHAS = {
 "l-ant": f"Character portrait, three-quarter view, waist up, plain soft grey background, even light: {ANT}. Shy, hopeful, kind expression.",
 "l-hel": f"Character portrait, three-quarter view, waist up, plain soft grey background, even light: {HEL}, {TRAB}. She has the same eyes and the same nose as the old man in the reference picture: she is his daughter. Tired, intelligent, kind expression.",
 "l-sala": f"Place study, nobody in it, clear neutral daylight: {SALA}.",
 "l-quintal": f"Place study, nobody in it, clear neutral daylight, seen from the road: {QUINTAL}. Low green-grey hills behind.",
 "l-caderno": "Top view of an open notebook with cream paper. Both pages are filled with simple, tender hand drawings made with one cobalt-blue pencil by an old man who never studied drawing: a tree in blossom, a bird on its nest, a steaming pot, a dog, and in every drawing the same two people side by side: an old man with a big moustache and a woman with chin-length hair and round glasses. No writing at all.",
}
DERIVA = {"l-hel": ["l-ant"], "l-quintal": ["l-sala"], "l-caderno": ["l-ant", "l-hel"]}
C = [
("L01", 6, ["l-ant", "l-sala"],
 f"Symmetrical medium-wide shot in {SALA}. Clear daylight from the window. {ANT}, sits very upright on the edge of the worn grey armchair, hands on his knees, hair freshly combed, looking at the cobalt-blue telephone on the table beside him, waiting, hopeful like a boy.",
 "He smooths his hair, straightens his collar, puts his hands back on his knees and looks at the blue telephone, waiting. The curtain moves softly. Very slow push-in."),
("L02", 5, ["l-ant", "l-sala"],
 f"Close shot, clear daylight: {ANT}, holds the blue receiver at his ear while one old finger turns the dial of the cobalt-blue rotary telephone. A small hopeful smile under the white moustache.",
 "His finger turns the dial and the dial rolls back. He presses the receiver to his ear and waits, smiling, eyebrows raised. Static camera."),
("L03", 5, ["l-hel"],
 f"Evening, a modern glass office high above a grey city, everyone else has gone home, empty dark desks behind, cold neutral light: {HEL}, {TRAB}, sits at a desk in front of an open laptop, tired, papers around her. Beside her hand her mobile phone lights up with a plain cobalt-blue glow and she looks at it from the corner of her eye. The screens show only plain light, no text and no icons.",
 "The phone glows blue and vibrates on the desk. She looks at it, sighs, hesitates, and looks back at the laptop. Very slow push-in."),
("L04", 5, ["l-hel", "L03"],
 "Extreme close-up of the same office desk: a woman's hand with a charcoal sleeve closes over a mobile phone whose blank screen glows plain cobalt blue, about to turn it face down on the desk. The edge of a cobalt-blue silk scarf at the border of the picture. Cold laptop light. The screen shows only plain blue light.",
 "The hand turns the phone face down on the desk. The blue glow goes out. The hand stays on it for a moment, then slowly leaves the picture. Static camera."),
("L05", 5, ["l-ant", "l-sala"],
 f"Medium close-up in the living room, late light behind the white curtain: {ANT}, sits in the worn grey armchair with the blue receiver at his ear. His hopeful smile is just beginning to fade.",
 "He listens. His smile slowly fades. He lowers the blue receiver, looks at it, and puts it back on the telephone very gently, as if not to bother anyone. Static camera."),
("L06", 5, ["l-ant", "l-sala"],
 f"Medium shot from the front in the living room: {ANT}, bends over an open notebook on his knees and draws in it with a cobalt-blue pencil, with a small tender smile. We see only the grey cover of the notebook, never the pages. The blue telephone is silent on the table beside him.",
 "He draws with small careful strokes, stops, looks at the silent blue telephone, nods to himself and keeps drawing. Very slow push-in."),
("L07", 5, ["l-hel"],
 f"Night, heavy rain, inside a car stopped in city traffic, seen from the passenger side: {HEL}, {TRAB}, sits at the wheel, tired. Out-of-focus white city lights on the wet windows. In the foreground, on the empty passenger seat, her mobile phone glows plain cobalt blue and lights her face.",
 "The phone glows and vibrates on the seat. She looks at it, then looks back at the road and does not pick it up. The blue glow goes out. Rain runs down the window. Static camera."),
("L08", 5, ["l-ant", "l-sala"],
 f"Night in the living room, one small lamp with neutral white light, rain on the dark window: {ANT}, sleeps sitting in the worn grey armchair, a closed grey notebook on his lap, a cobalt-blue pencil between his fingers, and his other hand resting on the cobalt-blue telephone.",
 "He breathes slowly in his sleep, his hand resting on the silent blue telephone. His fingers move a little on it. Very slow push-in."),
("L09", 5, ["l-hel"],
 f"Late at night, a dark modern bedroom: {HEL}, {CASA_}, sits on the edge of her bed, exhausted. On the night table her mobile phone glows plain cobalt blue and lights her face. Her hand has stopped in the air halfway to it.",
 "Her hand stays in the air, halfway to the glowing phone. The blue glow goes out. She slowly pulls her hand back and closes her tired eyes. Static camera."),
("L10", 5, ["l-quintal"],
 f"Wide shot at night in a violent storm, nobody in it: {QUINTAL}. The pole leans, the blue wire whips in the wind, the tree bends, the rain falls in sheets. One single window of the house is lit. The sky is lit white by a flash of lightning.",
 "The wind bends the tree, the blue wire whips wildly, lightning flashes. The single lit window goes dark. Static camera."),
("L11", 5, ["l-hel"],
 f"Grey rainy morning, a modern white kitchen: {HEL}, {CASA_}, sits at the table with a cup of coffee, her mobile phone lying dark and silent in front of her. She looks at it, waiting. A cobalt-blue silk scarf hangs on the back of the next chair.",
 "She looks at the dark phone, slowly turns the cup, touches the screen with one finger: nothing happens. She frowns, uneasy. Very slow push-in."),
("L12", 5, ["l-hel", "L11"],
 f"Close-up by a kitchen window with rain running down the glass, grey light: {HEL}, {CASA_}, holds the mobile phone at her ear and listens, with worry starting behind her round glasses.",
 "She listens to the phone, waiting. Her calm face slowly turns to worry, then to fear. She lowers her eyes. Very slow push-in."),
("L13", 5, ["l-sala"],
 f"Grey rainy light, nobody in the picture: {SALA}. The armchair is EMPTY. The blue telephone stands silent with its receiver in place. The window is open, the wet white curtain blows into the room, there are wet leaves and a puddle on the floor, and one old slipper lies alone in front of the armchair.",
 "The wet curtain blows into the room. Leaves move on the floor. The blue telephone stays silent. Slow push-in toward the telephone. Nobody appears."),
("L14", 5, ["l-quintal", "l-hel"],
 f"Wide shot from behind, heavy rain, grey daylight: {HEL}, {RUA}, runs along a muddy path toward the front door of the small white country house with a grey roof. The scarf flies behind her. The front door is ajar. At the left edge her car stands with its door open. Framed so that only the house, the tree, the path and the car are in the picture: NO telephone pole and NO wire anywhere.",
 "She runs through the rain toward the house, slipping in the mud, the blue scarf flying. The camera follows behind her."),
("L15", 5, ["l-sala", "L13", "l-hel"],
 f"The same living room as in the reference pictures: plain empty WHITE walls, grey wooden floor, no pictures and no other furniture. Grey rainy light. In the foreground, seen from behind, the EMPTY worn grey armchair and the cobalt-blue telephone on the small round table. Behind them, in the open grey wooden front door with the rain outside, {HEL}, {RUA}, has stopped and stares at the empty armchair.",
 "She stands in the doorway, out of breath, sees the empty armchair, and her hand slowly rises to her mouth. Static camera."),
("L16", 6, ["l-caderno", "l-hel", "l-sala"],
 "Over-the-shoulder close shot, grey window light: the wet hands of a woman in a dark grey raincoat hold the open notebook with cream pages. Both pages are filled with the simple, tender cobalt-blue pencil drawings of the reference: a tree in blossom, a bird on its nest, a steaming pot, and in every drawing the same old man with a big moustache beside the same woman with round glasses. Part of her hair with the silver streak at the left border. No writing at all.",
 "Her wet fingers slowly touch the drawing of the two people. Then she turns the page: the next pages are full of blue drawings too. A drop of water falls on the paper. Very slow push-in."),
("L17", 5, ["l-hel", "l-sala"],
 f"Close-up, front view, grey light: {HEL}, {RUA}, kneels beside the empty grey armchair and holds the open notebook against her chest, crying silently, her glasses wet.",
 "She cries silently, closes her eyes and presses the notebook to her chest. A tear runs down. Then she opens her eyes and slowly turns her head toward a clean white light that grows on her face. Static camera."),
("L18", 5, ["L19", "l-quintal", "l-hel"],
 f"From inside the dark living room, over the shoulder of {HEL}, {RUA}, seen from behind as a dark silhouette with one hand on the frame of a wide open back door. Outside, in bright clean light after the storm: the muddy yard, the wooden telephone pole broken and fallen on the ground, and in the centre of the open door, small and far away, the old man of the first reference picture: soaked white shirt, grey knitted vest, big white moustache. He stands beside the pole and presses together, in front of his chest, the two ends of a cobalt-blue wire, one end in each fist; the blue wire hangs down from both his hands to the ground.",
 "She takes one slow step toward the open door. The light grows. Far away in the yard the old man stands still, pressing the two ends of the blue wire together in front of his chest. The focus moves from her to him."),
("L19", 6, ["l-ant", "l-quintal"],
 f"Medium shot, front view, bright clean light after the storm: {ANT}, soaked, white hair in disorder, wet shirt and vest, stands in the muddy yard beside the fallen wooden telephone pole. In each hand he holds one end of the broken cobalt-blue wire and he presses the two ends together in front of his chest with all his strength, stubborn and hopeful, looking past the camera toward the house.",
 "He presses the two ends of the blue wire together with trembling hands, holds his breath and looks toward the house, waiting for the telephone to ring. He nods to himself and presses harder. Slow push-in."),
("L20", 7, ["l-hel", "L19"],
 f"The same muddy yard and the same light, medium shot in three-quarter view: {HEL}, {RUA}, has just thrown her arms around her father and hugs him tightly, her face on his shoulder, crying. The old man, soaked, big white moustache, eyebrows raised in surprise, still holds the two ends of the broken cobalt-blue wire in his hands behind her back.",
 "She hugs him tightly. He stands surprised for a moment, still holding the two ends of the wire. Then his face melts, he lets the blue wire fall and wraps both arms around her, closing his eyes. Very slow push-in."),
("L21", 7, ["l-ant", "l-hel", "l-quintal"],
 f"Clear sunny day, medium-wide shot: on the wooden bench under the big tree, now covered with white blossoms, {ANT}, and {HEL}, light grey sweater, sit side by side, laughing, with the open notebook of blue pencil drawings on their laps. The cobalt-blue silk scarf is now around HIS neck. The old cobalt-blue telephone stands on the grass beside the bench, not connected to anything. White petals fall.",
 "He explains a drawing with big gestures. She laughs, wipes a tear and leans her head on his shoulder. White petals fall around them. The camera slowly pulls back."),
]
FRASES = [("L01", .7, "Todo domingo meu pai|espera o telefone tocar."), ("L04", .8, "Depois eu ligo."), ("L07", 1.0, "Depois eu ligo."),
          ("L09", .9, "Amanhã eu ligo."), ("L11", .7, "Naquele domingo ele não ligou."), ("L13", .5, "E ninguém atendeu."),
          ("L16", 1.0, "Cada ligação que eu não atendi|virou um desenho.", None, 2.6), ("L19", 1.2, "Ele estava segurando a linha do telefone."),
          ("L20", 1.2, "Para o caso de eu ligar."), ("L21", .7, "Agora, todo domingo, eu vou.")]
