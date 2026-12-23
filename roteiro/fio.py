"""O FIO VERMELHO: a avó. Fonte única das fichas, dos quadros iniciais e dos movimentos.
Uma cor só em cada filme: aqui, o vermelho do cabelo e da lã."""
FILME = "fio"
ESTILO = ("STYLE: original theatrical 3D animated feature film, sophisticated stylization, slightly large eyes, believable proportions, real wool, "
          "hair and snow detail, skin translucency. Anamorphic lens, shallow depth of field, clean neutral whites, deep clean blacks, cool blue-grey world "
          "in which the only saturated colour is RED: the girl's copper-red hair and the red wool yarn. Not sepia, no amber wash. One clear subject, strong silhouette.")
LIA = ("LIA, an 8-year-old girl, vivid copper-red wavy hair in one long thick braid over her shoulder, many freckles, green eyes, "
       "cream knitted sweater, dark teal wool dress")
VO = ("GRANDMOTHER ROSA, 78, slim, snow-white hair in one long thick braid over her shoulder, the same green eyes and faded freckles as the girl, "
      "soft wrinkles, long slate-blue knitted cardigan over a light grey dress")
CASACO = "wearing a dark teal hooded wool coat, cream mittens and boots"
FICHAS = {
 "f-lia": f"Character portrait, three-quarter view, waist up, plain soft grey background, even light: {LIA}. Gentle, brave, curious expression.",
 "f-vovo": f"Character portrait, three-quarter view, waist up, plain soft grey background, even light: {VO}. Tender, slightly lost expression.",
 "f-casa": "Interior of an old wooden house in the mountains in winter, nobody in it: a grey velvet armchair beside a large snowy window, a long corridor with framed family photographs, an upright dark piano, white walls, cool daylight, a wicker basket with ONE ball of bright red wool yarn on the floor.",
}
# id, segundos gerados, fichas, quadro inicial, movimento
C = [
("F01", 5, ["f-vovo", "f-lia", "f-casa"], f"Medium two-shot beside the snowy window. {VO}, sits in the grey velvet armchair and looks at the girl politely and puzzled, as if at a stranger. {LIA}, stands in front of her offering a white cup of tea with both hands, smiling.",
 "The grandmother looks at the girl's face, searching, and slowly shakes her head with an apologetic, lost smile. The girl's smile falters, still holding the cup. Very slow push-in."),
("F02", 5, ["f-lia", "f-casa"], f"Close-up of {LIA}, front view, her smile just fading, green eyes shining with held-back tears, cool window light on her freckles, dark blurred room behind.",
 "Her smile fades. Her eyes fill, one tear runs down. She lowers her eyes and touches the end of her red braid with her fingers. Very slow push-in."),
("F03", 4, ["f-lia", "f-vovo", "f-casa"], f"In the corridor, close over-the-shoulder shot of {LIA}, seen from behind on the left, looking at one framed photograph on the wall: a young woman about 25 with the SAME vivid copper-red braid, freckles and green eyes, laughing in the snow. The photograph is sharp.",
 "The girl slowly raises her own red braid beside the photograph, comparing the two. She tilts her head. Slow push-in toward the photograph."),
("F04", 4, ["f-lia", "f-casa"], f"Low angle close to the wooden floor. In the foreground a wicker basket with one ball of bright red wool yarn. Behind it {LIA} kneels, reaching for it, her eyes lit by an idea.",
 "She picks up the red ball of yarn, looks at it, and her sad face changes into a small determined smile. Static camera."),
("F05", 5, ["f-lia", "f-casa"], f"Wide shot of the corridor. A red yarn is tied to the arm of the grey armchair in the foreground. {LIA}, seen from behind, is running away down the corridor with the red ball in her hand, the yarn unrolling behind her.",
 "She runs down the corridor, the red yarn unrolling behind her and stretching along the wall past the photographs. Her braid bounces. The camera glides after her."),
("F06", 5, ["f-vovo", "f-casa"], f"Medium shot in the corridor, daylight. {VO}, walks slowly with her fingertips resting on a taut red yarn that runs along the wall at hand height, tied from one framed photograph to the next.",
 "She walks slowly, her fingertips sliding along the red yarn. She stops at a photograph, looks at it, and a tender smile of recognition slowly opens. Slow lateral tracking."),
("F07", 4, ["f-casa"], "The same room at night, dark blue moonlight. The grey velvet armchair is EMPTY, a slate-blue shawl fallen on the floor. A red yarn tied to its arm runs across the floor to the front door, wide open to a snowstorm. Snow blows inside. Nobody in the picture.",
 "Snow blows in through the open door, the door swings in the wind, the loose red yarn trembles on the floor. Slow push-in toward the open door."),
("F08", 5, ["f-lia", "f-casa"], f"Night, at the open front door seen from outside in heavy snowfall: {LIA}, {CASACO}, hood down, holds the big ball of red yarn, frightened, looking out into the storm. In front of her, footprints in the snow vanish into the dark.",
 "She calls out into the storm, breath fogging. Then she quickly ties the end of the red yarn around the iron door handle, pulls the knot tight and lifts her hood. Snow blows hard."),
("F09", 5, [], "Extreme wide high aerial view at night: an immense pale snowfield and black bare trees in a snowstorm. A very small girl in a dark teal hooded coat walks alone, and behind her ONE thin bright red line of yarn crosses the whole white field back to a tiny house with one lit window.",
 "The tiny girl walks forward against the wind, the thin red line growing behind her across the white field. Snow streams across the frame. The camera rises slowly."),
("F10", 5, ["f-lia"], f"Close shot in the night snowstorm: {LIA}, {CASACO}, hood up covering her hair, at chest height. The yarn behind her is stretched tight and in her mittens she holds only the very last end of the red yarn. The ball is gone. She looks at it in fear.",
 "The yarn pulls tight and stops her. She tugs once, looks at the last end in her mitten, then looks up into the white dark, desperate, breathing hard. Snow hits her face."),
("F11", 6, ["f-lia"], f"Medium close-up, low angle, night snowstorm: {LIA}, {CASACO}, one hand still holding the end of the red yarn, the other hand at the edge of her hood, about to pull it off. A long strand of vivid copper-red hair already escapes into the wind. Determined eyes.",
 "She pulls her hood back and shakes her braid loose. Her long copper-red hair bursts free and streams in the wind like a red flag, the only colour in the white storm. She raises her arm holding the yarn high. Slow push-in."),
("F12", 5, ["f-vovo"], f"Night snowstorm among black bare trees: {VO}, without a coat, snow on her white hair and shoulders, leans with one hand on a tree trunk, lost and frightened, arms close to her body. Medium close-up.",
 "She shivers and looks around, lost. Then she stops, her eyes fix on something far away, widen, and her fear slowly turns into wonder. Snow falls. Slow push-in."),
("F13", 4, [], "Point of view between two black tree trunks at night: total white blizzard, and far away in the centre ONE small girl in a dark teal coat standing and FACING the camera, one arm raised, her long loose vivid copper-red hair streaming sideways in the wind like a flame and a thin red yarn from her raised hand, the only colour in the whole white picture.",
 "The far red hair waves in the wind like a flame, vanishing and reappearing behind curtains of snow. The camera moves slowly forward between the trees, toward it."),
("F14", 6, ["f-lia", "f-vovo"], f"Night, snowfall growing softer. {VO}, snow on her hair, has just reached the girl. {LIA}, {CASACO}, hood down, her long red hair completely LOOSE and unbraided, wind-blown, NO braid, opens her arms. They are one step apart, both in profile, medium shot.",
 "The girl throws her arms around her grandmother. The grandmother kneels in the snow and holds her tight, closes her eyes, and buries her face in the red hair. The wind calms, the snow falls gently. Slow push-in."),
("F15", 5, ["f-lia", "f-vovo"], "Wide shot from behind, night, calm falling snow: the grandmother with a long white braid, the girl's teal coat over her shoulders, and the small girl with loose copper-red hair in a cream sweater, walk side by side away from the camera toward the same small timber-framed house with one lit window. There is exactly ONE single red yarn in the picture: it starts in the girl's outer hand, runs in front of them over the snow and ends at the door of the house. No yarn behind them, no yarn on the grandmother's side; the grandmother holds the girl's other hand.",
 "They walk slowly toward the house, hands on the red yarn, leaving footprints. The girl leans on her grandmother. The camera follows gently behind."),
("F16", 5, ["f-lia", "f-vovo", "f-casa"], "Extreme close-up in bright clean morning light: the wrinkled, freckled hands of the grandmother braiding the girl's long copper-red hair, seen from behind, weaving one strand of bright red wool yarn into the braid. Slate-blue sleeves.",
 "The old hands braid the red hair slowly and with complete certainty, crossing strand over strand and weaving the red yarn in. Static camera."),
("F17", 6, ["f-lia", "f-vovo", "f-casa"], f"Medium close-up, front view, bright morning light by the snowy window. {LIA}, sits in front. Behind her {VO}, finishes the girl's braid, looking down at it with deep tenderness.",
 "The girl feels the hands in her hair, closes her eyes, and a tear falls over a growing smile. The grandmother leans forward and rests her cheek on the red hair. Very slow push-in."),
("F18", 6, ["f-lia", "f-vovo", "f-casa"], "Seen from behind, symmetrical medium shot: the grandmother and the girl sit side by side on a bench before a large window with a bright snowy morning. One long white braid and one long copper-red braid hang down their backs, tied together at the ends by one single bow of bright red yarn.",
 "The girl leans her head on her grandmother's shoulder, the grandmother rests her head on the girl's. The two braids joined by the red yarn move softly. Gentle snow outside. The camera slowly pulls back."),
]
DERIVA = {}
FRASES = [("F01", .5, "Hoje a vovó esqueceu o meu nome."), ("F05", .4, "Então eu fiz um caminho para ela."), ("F10", 1.7, "O fio acabou."),
          ("F16", .5, "Ela não lembrou o meu nome."), ("F17", .9, "Mas as mãos dela lembraram de mim.")]
