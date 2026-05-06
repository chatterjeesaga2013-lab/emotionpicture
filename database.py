"""
VibeMatch Database — 25 Vibe Categories, 220+ Movies & Series
Each vibe captures a distinct emotional fingerprint that movie enthusiasts
describe when curating mood-based watchlists.
"""

# ─────────────────────────────────────────────────────────
# VIBE TAXONOMY — 25 Distinct Emotional Fingerprints
# ─────────────────────────────────────────────────────────

VIBES = {

    # ── 1 ──────────────────────────────────────────────
    "raunchy_fun": {
        "name": "Raunchy Fun & Zero Filter",
        "emoji": "🍺🤪",
        "tagline": "No thoughts, just vibes and bad decisions",
        "description": (
            "Unashamed raunchy comedy where nothing is off limits. Crude humor, "
            "lovable idiots stumbling through embarrassing situations, outrageous "
            "set-pieces played for maximum belly laughs. You want to laugh until "
            "your stomach hurts without a single deep thought. The humor is crass, "
            "the characters are endearing disasters, and the whole thing feels like "
            "a party with your dumbest, funniest friends."
        ),
        "mood_keywords": [
            "funny", "raunchy", "crude", "party", "wild", "hilarious",
            "stupid humor", "inappropriate", "no filter", "bromance", "crass",
            "outrageous", "gross-out", "carefree", "ridiculous", "immature fun"
        ],
        "feelings": [
            "want to laugh so hard I cry",
            "don't want to think at all",
            "feeling goofy and wild",
            "want something dumb and fun",
            "party mood energy",
            "need cheap laughs and I'm not ashamed"
        ],
        "color": "bright_yellow"
    },

    # ── 2 ──────────────────────────────────────────────
    "authentic_real": {
        "name": "Painfully Real & Authentically Human",
        "emoji": "🪞💬",
        "tagline": "Dialogue that sounds like eavesdropping on real life",
        "description": (
            "Movies that feel like eavesdropping on actual human beings. The dialogue "
            "sounds like real conversations you've had — awkward pauses, half-finished "
            "thoughts, the way people actually talk. Relationships feel lived-in, not "
            "manufactured. The emotional beats land because they're grounded in truth, "
            "not Hollywood formula. No grand gestures at airports, no perfect speeches — "
            "just messy, honest, recognizable human behavior."
        ),
        "mood_keywords": [
            "authentic", "realistic", "grounded", "relatable", "honest",
            "natural dialogue", "real relationships", "no clichés", "genuine",
            "slice of life", "understated", "awkward", "true to life",
            "conversational", "human", "organic", "messy", "imperfect"
        ],
        "feelings": [
            "want something that feels real not fake",
            "tired of typical movie plots",
            "want authentic human connection on screen",
            "looking for something honest and grounded",
            "want to see real social dynamics",
            "craving realism over fantasy"
        ],
        "color": "dark_olive_green_3"
    },

    # ── 3 ──────────────────────────────────────────────
    "adrenaline_epic": {
        "name": "Adrenaline-Soaked Epic Ride",
        "emoji": "🏎️🔥",
        "tagline": "Pedal to the metal, no brakes, no apologies",
        "description": (
            "Blood-pumping, heart-racing spectacle where the stakes are impossibly "
            "high and the action never relents. Speed, rebellion, survival against "
            "all odds, chosen-one journeys through dangerous worlds. You're living "
            "vicariously through characters doing impossible things — racing at "
            "breakneck speed, fighting in deadly arenas, questing through hostile "
            "territories. It's that primal 'hell yeah' feeling that makes your "
            "pulse quicken and your fists clench."
        ),
        "mood_keywords": [
            "adrenaline", "action", "fast", "thrilling", "epic", "racing",
            "survival", "rebellion", "adventure", "intense", "high stakes",
            "explosive", "quest", "hero", "chosen one", "dangerous", "speed",
            "combat", "dystopian", "warrior", "hunt", "chase"
        ],
        "feelings": [
            "need an adrenaline rush",
            "want to feel my heart pound",
            "craving speed and action",
            "want an epic adventure ride",
            "feeling restless and need intensity",
            "want to watch someone fight against impossible odds"
        ],
        "color": "red1"
    },

    # ── 4 ──────────────────────────────────────────────
    "beautiful_ache": {
        "name": "The Beautiful Ache",
        "emoji": "🌧️💔",
        "tagline": "Sadness that somehow feels like a warm blanket",
        "description": (
            "That gorgeous melancholy where you feel everything deeply. Life's "
            "impermanence, lost connections, quiet longing for something you can't "
            "quite name. These films make sadness feel poetic and beautiful — not "
            "devastating, but gently aching. The cinematography is usually gorgeous, "
            "the pace is meditative, and the emotions wash over you in waves. You "
            "want to feel sad in a way that's somehow deeply comforting, like rain "
            "against a window when you're warm inside."
        ),
        "mood_keywords": [
            "melancholy", "longing", "bittersweet", "wistful", "pensive",
            "sad but beautiful", "contemplative", "poetic", "loss", "nostalgia",
            "yearning", "tender", "aching", "ethereal", "gentle sadness",
            "impermanence", "quiet grief", "transient beauty"
        ],
        "feelings": [
            "want to feel something deep and gentle",
            "in a melancholy mood and want to lean into it",
            "feeling wistful and contemplative",
            "want beautiful sadness not devastating sadness",
            "need something poetic and meditative",
            "feeling tender and emotionally open"
        ],
        "color": "steel_blue"
    },

    # ── 5 ──────────────────────────────────────────────
    "warm_comfort": {
        "name": "Warm Hug Cinema",
        "emoji": "☕🧸",
        "tagline": "Hot chocolate for your soul on a rainy evening",
        "description": (
            "Pure cinematic comfort food. Predictable in the best way — you know "
            "love will win, the good guy will smile, and everything will be okay. "
            "Charming characters, cozy settings, gentle humor, and an overwhelming "
            "sense of warmth. These films feel like being wrapped in a blanket with "
            "someone you love. You're not looking for surprises — you want reassurance "
            "that the world can be kind, people can connect, and happy endings exist."
        ),
        "mood_keywords": [
            "cozy", "warm", "comforting", "feel-good", "wholesome", "charming",
            "romantic", "sweet", "gentle", "heartwarming", "uplifting", "soft",
            "safe", "happy ending", "optimistic", "cute", "snuggle", "rainy day"
        ],
        "feelings": [
            "want to feel warm and safe",
            "need comfort and reassurance",
            "want something cozy and charming",
            "feeling soft and want a gentle movie",
            "rainy day mood need wholesome vibes",
            "want guaranteed happy ending"
        ],
        "color": "sandy_brown"
    },

    # ── 6 ──────────────────────────────────────────────
    "dark_gritty": {
        "name": "Dark & Unrelenting",
        "emoji": "🌑🔪",
        "tagline": "The world is harsh and this film doesn't flinch",
        "description": (
            "Intense, morally complex cinema that refuses easy answers. Characters "
            "operate in shades of grey, violence has real consequences, and the "
            "tension is suffocating. These films portray a harsh, unforgiving world "
            "with unflinching honesty. The atmosphere is thick with dread, the stakes "
            "feel genuinely dangerous, and you're never sure who will survive. "
            "You want something raw, intense, and unapologetically bleak."
        ),
        "mood_keywords": [
            "dark", "gritty", "intense", "violent", "noir", "bleak", "raw",
            "brutal", "unflinching", "morally grey", "tense", "dangerous",
            "atmospheric", "crime", "thriller", "hard-boiled", "menacing",
            "uncompromising", "severe", "harrowing"
        ],
        "feelings": [
            "want something dark and intense",
            "in the mood for morally grey stories",
            "want raw unflinching cinema",
            "craving tension and danger",
            "feeling edgy and want something brutal",
            "need a film that doesn't hold my hand"
        ],
        "color": "grey30"
    },

    # ── 7 ──────────────────────────────────────────────
    "mind_bending": {
        "name": "Reality Glitch",
        "emoji": "🧠🌀",
        "tagline": "What if everything you know is wrong?",
        "description": (
            "Your brain wants a workout. What's real? What isn't? These films play "
            "with perception, time, memory, and identity until you're not sure which "
            "way is up. Layers of meaning unfold with each viewing, twist revelations "
            "recontextualize everything, and that satisfying moment when the puzzle "
            "clicks (or deliberately refuses to) is pure cinema dopamine. You want "
            "to think, theorize, and have your mind genuinely blown."
        ),
        "mood_keywords": [
            "mind-bending", "twist", "puzzle", "cerebral", "complex", "trippy",
            "reality", "perception", "time", "memory", "layers", "philosophical",
            "intelligent", "confusing", "matrix", "simulation", "dream",
            "psychological", "inception", "meta", "non-linear"
        ],
        "feelings": [
            "want my mind blown",
            "in the mood for a brain workout",
            "want to question reality",
            "craving something complex and layered",
            "feeling intellectual and want a puzzle",
            "want a movie I need to think about for days"
        ],
        "color": "medium_purple"
    },

    # ── 8 ──────────────────────────────────────────────
    "quirky_indie": {
        "name": "Charmingly Weird",
        "emoji": "🎪✨",
        "tagline": "Delightfully off-kilter in the best possible way",
        "description": (
            "Quirky, offbeat, and unapologetically strange. Dry humor, eccentric "
            "characters who'd be outcasts anywhere else but are perfect here, and "
            "a worldview that's slightly tilted from normal. The aesthetics are "
            "distinctive, the humor is deadpan, and there's an underlying sweetness "
            "beneath the weirdness. These films march to their own beat and invite "
            "you to dance along to a rhythm nobody else hears."
        ),
        "mood_keywords": [
            "quirky", "indie", "offbeat", "whimsical", "dry humor", "eccentric",
            "unique", "deadpan", "charming", "weird", "artsy", "unconventional",
            "wes anderson", "hipster", "alternative", "twee", "oddball"
        ],
        "feelings": [
            "want something different and unique",
            "in the mood for dry quirky humor",
            "feeling offbeat and want something that matches",
            "tired of mainstream want something indie",
            "want charming weirdness",
            "craving a film with its own unique flavor"
        ],
        "color": "dark_goldenrod"
    },

    # ── 9 ──────────────────────────────────────────────
    "cathartic_cry": {
        "name": "Cathartic Ugly Cry",
        "emoji": "😭🫂",
        "tagline": "You need to cry and this film will hold your hand",
        "description": (
            "You need emotional release. These films earn their tears through genuine "
            "storytelling — not cheap manipulation but authentic emotional journeys "
            "that build to devastating, cathartic crescendos. The tears feel good "
            "because the stories are profound. Themes of sacrifice, redemption, "
            "human dignity, and love in its purest forms. After watching, you feel "
            "emotionally cleansed, lighter, like something was released that needed "
            "to come out."
        ),
        "mood_keywords": [
            "cry", "emotional", "tearjerker", "moving", "profound", "cathartic",
            "touching", "heartbreaking", "redemption", "sacrifice", "inspirational",
            "bittersweet", "devastating", "powerful", "soul-stirring", "weep",
            "sobbing", "deeply moving", "emotionally draining"
        ],
        "feelings": [
            "need a good cry",
            "want to feel deeply moved",
            "emotionally constipated and need release",
            "want something profoundly touching",
            "in the mood to sob into a pillow",
            "want a film that earns its emotional impact"
        ],
        "color": "deep_sky_blue1"
    },

    # ── 10 ─────────────────────────────────────────────
    "creeping_dread": {
        "name": "Creeping Dread",
        "emoji": "👁️🕳️",
        "tagline": "Something is very, very wrong here",
        "description": (
            "Not jump scares — slow, building realization that something is deeply, "
            "fundamentally wrong. Atmospheric horror and psychological unease that "
            "gets under your skin and stays there for days. The dread is in what you "
            "don't see, in the wrongness of things that look almost normal. These "
            "films weaponize discomfort and ambiguity, leaving you unsettled long "
            "after the credits roll."
        ),
        "mood_keywords": [
            "creepy", "unsettling", "dread", "atmospheric", "horror", "eerie",
            "disturbing", "slow burn", "psychological horror", "uncanny",
            "uncomfortable", "sinister", "foreboding", "unnerving", "haunting",
            "folk horror", "body horror", "anxiety-inducing"
        ],
        "feelings": [
            "want to feel genuinely unsettled",
            "in the mood for slow-burn horror",
            "want atmospheric dread not cheap scares",
            "craving something deeply disturbing",
            "want a horror film that stays with me",
            "feeling brave and want to be genuinely creeped out"
        ],
        "color": "dark_red"
    },

    # ── 11 ─────────────────────────────────────────────
    "chaos_energy": {
        "name": "Unhinged Chaos Energy",
        "emoji": "🌪️🤯",
        "tagline": "Beautiful creative anarchy that shouldn't work but does",
        "description": (
            "Wild, unpredictable, genre-defying madness that throws the rulebook "
            "out the window and lights it on fire. These films are creative anarchy — "
            "absurdist humor, unexpected tonal shifts, visual inventiveness cranked "
            "to eleven. They shouldn't work but they absolutely do because they "
            "commit fully to their unhinged vision. Pure distilled creative energy "
            "that leaves you buzzing."
        ),
        "mood_keywords": [
            "chaotic", "wild", "absurd", "unpredictable", "unhinged", "crazy",
            "genre-bending", "anarchic", "surreal comedy", "over the top",
            "madcap", "frenetic", "bonkers", "inventive", "irreverent",
            "no rules", "creative chaos"
        ],
        "feelings": [
            "want something absolutely unhinged",
            "in the mood for beautiful chaos",
            "want to be surprised and confused in a good way",
            "feeling wild and need matching energy",
            "want a movie that breaks all the rules",
            "craving creative madness"
        ],
        "color": "magenta"
    },

    # ── 12 ─────────────────────────────────────────────
    "late_night_solitude": {
        "name": "3AM Solitude",
        "emoji": "🌃🚬",
        "tagline": "Alone with your thoughts in a city that never sleeps",
        "description": (
            "For those quiet hours when the world is asleep and you're wide awake "
            "with your thoughts. Urban isolation, existential weight, characters "
            "who move through the world feeling fundamentally disconnected. Neon-lit "
            "cityscapes, sparse dialogue, ambient soundscapes. These films understand "
            "that particular brand of loneliness that hits hardest when surrounded by "
            "millions of people. They're meditative, sometimes nihilistic, always "
            "achingly solitary."
        ),
        "mood_keywords": [
            "lonely", "solitary", "isolated", "urban", "night", "existential",
            "disconnected", "alienated", "introspective", "dark", "moody",
            "atmospheric", "noir", "meditative", "withdrawn", "insomnia",
            "empty", "detached", "nocturnal"
        ],
        "feelings": [
            "it's late and I feel alone",
            "feeling disconnected from everyone",
            "in a solitary introspective mood",
            "want a movie that understands loneliness",
            "can't sleep and feeling existential",
            "want something dark and atmospheric for a lonely night"
        ],
        "color": "navy_blue"
    },

    # ── 13 ─────────────────────────────────────────────
    "nostalgic_coming_of_age": {
        "name": "Golden Hour Nostalgia",
        "emoji": "🌅🛹",
        "tagline": "The bittersweet ache of the summers that shaped you",
        "description": (
            "Coming-of-age stories bathed in the warm glow of memory. That "
            "bittersweet recognition that a particular time — a summer, a school "
            "year, a friendship — shaped who you are forever. First loves, first "
            "heartbreaks, the intoxicating freedom of youth mixed with the dawning "
            "realization that nothing stays the same. Soundtracks you'll never "
            "forget, moments that feel like polaroid photographs."
        ),
        "mood_keywords": [
            "nostalgic", "coming of age", "youth", "growing up", "summer",
            "first love", "teen", "adolescence", "innocent", "bittersweet",
            "memory", "high school", "friendship", "identity", "self-discovery",
            "formative years", "young adult", "puberty", "teenage angst"
        ],
        "feelings": [
            "feeling nostalgic for simpler times",
            "want to relive the feeling of growing up",
            "missing my youth and those golden summers",
            "in a bittersweet reminiscing mood",
            "want a movie about the beautiful mess of being young",
            "craving that coming-of-age warmth"
        ],
        "color": "dark_orange"
    },

    # ── 14 ─────────────────────────────────────────────
    "stylish_crime": {
        "name": "Smooth Criminal Cool",
        "emoji": "🎩💎",
        "tagline": "Slick suits, sharp dialogue, impeccable crimes",
        "description": (
            "Style, swagger, and moral ambiguity turned into an art form. Heist "
            "planning montages, razor-sharp dialogue, impeccable soundtracks, and "
            "characters who make crime look effortlessly cool. These films revel in "
            "the mechanics of the score, the cat-and-mouse between criminal and law, "
            "and the seductive allure of the underworld. Everything is curated — the "
            "wardrobe, the music, the pacing — to make you feel impossibly cool "
            "just by watching."
        ),
        "mood_keywords": [
            "crime", "heist", "cool", "stylish", "swagger", "gangster", "mafia",
            "slick", "suave", "underworld", "caper", "con", "sharp", "witty",
            "sophisticated crime", "robbery", "organized crime", "smooth"
        ],
        "feelings": [
            "want to feel cool and slick",
            "in the mood for a stylish heist or crime film",
            "want sharp dialogue and swagger",
            "craving that gangster movie energy",
            "want something with impeccable style",
            "feeling like watching smooth criminals at work"
        ],
        "color": "gold1"
    },

    # ── 15 ─────────────────────────────────────────────
    "bittersweet_romance": {
        "name": "Love That Leaves a Mark",
        "emoji": "🥀💌",
        "tagline": "Romance that isn't fairy tale — it's consuming and true",
        "description": (
            "Love stories that aren't fairy tales — they're consuming, bittersweet, "
            "and sometimes painful. The kind of romance that haunts you because it "
            "feels achingly true. These films understand that the most powerful love "
            "stories often involve loss, timing, and the heartbreaking gap between "
            "what we want and what we get. They make you believe in love while "
            "simultaneously breaking your heart."
        ),
        "mood_keywords": [
            "romantic", "bittersweet", "love", "heartache", "passion", "yearning",
            "star-crossed", "tragic romance", "soulmates", "timing", "missed chance",
            "unrequited", "consuming love", "tender", "aching", "poignant",
            "love story", "devotion"
        ],
        "feelings": [
            "want a love story that hurts in the best way",
            "feeling romantic and achingly tender",
            "want romance that feels real not cheesy",
            "in the mood for a bittersweet love story",
            "craving deep romantic yearning",
            "want to believe in love even if it makes me cry"
        ],
        "color": "deep_pink4"
    },

    # ── 16 ─────────────────────────────────────────────
    "surreal_dreamlike": {
        "name": "Fever Dream Beautiful",
        "emoji": "🦋🌙",
        "tagline": "A waking dream you never want to end",
        "description": (
            "Visually intoxicating films that feel like stepping into a painting "
            "or a lucid dream. Logic takes a backseat to atmosphere, imagery, and "
            "emotional texture. Every frame could be hung in a gallery. These films "
            "prioritize feeling over plot — they wash over you in waves of color, "
            "sound, and sensation. Reality bends, fantasy bleeds into the everyday, "
            "and the result is hypnotic, transportive beauty."
        ),
        "mood_keywords": [
            "surreal", "dreamlike", "visual", "fantasy", "ethereal", "magical",
            "atmospheric", "fairytale", "otherworldly", "enchanting", "hypnotic",
            "painterly", "lyrical", "imaginative", "fantastical", "visionary",
            "lush", "gorgeous"
        ],
        "feelings": [
            "want to escape into a beautiful other world",
            "craving visual beauty and wonder",
            "in the mood for something dreamlike and magical",
            "want a movie that feels like a painting come alive",
            "feeling imaginative and want otherworldly beauty",
            "want to be transported somewhere impossibly beautiful"
        ],
        "color": "medium_orchid"
    },

    # ── 17 ─────────────────────────────────────────────
    "anti_establishment": {
        "name": "Burn the System",
        "emoji": "✊🔥",
        "tagline": "The system is broken and someone needs to fight back",
        "description": (
            "Anti-establishment rage channeled through compelling narratives. "
            "Stories about fighting power structures, exposing corruption, and "
            "refusing to accept an unjust status quo. For when you're angry at "
            "the world and want to see someone — anyone — push back. Class warfare, "
            "dystopian rebellion, punk-rock defiance, and the righteous fury of the "
            "marginalized. These films validate your anger and channel it."
        ),
        "mood_keywords": [
            "rebellion", "revolution", "anti-establishment", "dystopian", "protest",
            "fight the power", "class warfare", "corruption", "resistance",
            "anarchy", "defiance", "punk", "rage against the machine",
            "inequality", "justice", "uprising", "freedom"
        ],
        "feelings": [
            "angry at the system and want to see it burn",
            "feeling rebellious and anti-authority",
            "frustrated with inequality and injustice",
            "want to watch the underclass fight back",
            "in a defiant mood need revolutionary energy",
            "want a film that validates my rage at the world"
        ],
        "color": "red3"
    },

    # ── 18 ─────────────────────────────────────────────
    "wanderlust": {
        "name": "Horizon Calling",
        "emoji": "🏔️🗺️",
        "tagline": "The open road is the only therapy you need",
        "description": (
            "Wanderlust and self-discovery through travel, nature, and the open road. "
            "These films capture the transformative power of going somewhere new — "
            "leaving behind your old life and finding yourself in unfamiliar "
            "landscapes. Breathtaking scenery, introspective journeys, and the "
            "realization that sometimes you need to get lost to find yourself. "
            "They make you want to quit your job, buy a backpack, and disappear."
        ),
        "mood_keywords": [
            "travel", "wanderlust", "adventure", "nature", "road trip", "freedom",
            "self-discovery", "journey", "backpacking", "exploration", "wilderness",
            "escape", "landscape", "solo travel", "open road", "hiking",
            "finding yourself", "nomad"
        ],
        "feelings": [
            "want to escape and go somewhere far away",
            "feeling trapped and craving freedom",
            "in a wanderlust mood dreaming of travel",
            "want a beautiful journey of self-discovery",
            "need the open road and wide landscapes",
            "craving nature and adventure"
        ],
        "color": "spring_green3"
    },

    # ── 19 ─────────────────────────────────────────────
    "psychological_thriller": {
        "name": "Mind Games & Manipulation",
        "emoji": "🎭🕸️",
        "tagline": "Trust no one — everyone has an agenda",
        "description": (
            "Psychological tension between characters trying to outmaneuver each "
            "other. Trust is a weapon, identity is fluid, and everyone has an agenda "
            "beneath their surface. These films are chess matches played with human "
            "lives — manipulation, deception, obsession, and the terrifying "
            "realization that the person closest to you might be the most dangerous. "
            "Every scene crackles with suspicion and subtext."
        ),
        "mood_keywords": [
            "psychological", "manipulation", "suspense", "deception", "paranoia",
            "thriller", "obsession", "cat and mouse", "trust", "betrayal",
            "sinister", "cunning", "scheming", "identity", "twists",
            "unreliable narrator", "gaslighting"
        ],
        "feelings": [
            "want to be kept guessing and on edge",
            "in the mood for psychological games",
            "want a thriller where I can't trust anyone",
            "craving suspense and manipulation",
            "feeling sharp and want a cat-and-mouse story",
            "want a movie that plays mind games with me"
        ],
        "color": "dark_violet"
    },

    # ── 20 ─────────────────────────────────────────────
    "underdog_triumph": {
        "name": "Heart of a Fighter",
        "emoji": "🥊🏆",
        "tagline": "It's not about how hard you hit — it's about getting back up",
        "description": (
            "Underdog stories that make you want to stand up and cheer. The triumph "
            "of will, determination, and heart over impossible odds. Characters who "
            "have every reason to quit but refuse. Training montages that give you "
            "chills, climactic moments that make you fist-pump, and the deep "
            "satisfaction of watching someone earn their victory through sheer "
            "persistence and courage. You want to feel inspired, empowered, and "
            "reminded that you can overcome anything."
        ),
        "mood_keywords": [
            "underdog", "triumph", "sports", "determination", "perseverance",
            "inspirational", "champion", "fighter", "comeback", "never give up",
            "training", "victory", "overcoming odds", "courage", "willpower",
            "motivational", "empowering", "grit"
        ],
        "feelings": [
            "need motivation and inspiration",
            "feeling beaten down and need a pick-me-up",
            "want to see someone overcome impossible odds",
            "craving an underdog victory story",
            "want to feel empowered and fired up",
            "need a reminder that hard work pays off"
        ],
        "color": "chartreuse3"
    },

    # ── 21 ─────────────────────────────────────────────
    "teen_nostalgia": {
        "name": "Peak Teen Energy",
        "emoji": "📱💅",
        "tagline": "Iconic, quotable, eternally rewatchable teen cinema",
        "description": (
            "Iconic teen movies that capture the drama, humor, and sheer intensity "
            "of high school life. Cliques, crushes, prom, parties, and the feeling "
            "that every emotion is the biggest thing that's ever happened. Quotable "
            "dialogue, memorable characters who are archetypes and individuals "
            "simultaneously, and plots that distill the entire teenage experience "
            "into two perfect hours. Rewatchable forever."
        ),
        "mood_keywords": [
            "teen", "high school", "popular", "cliques", "prom", "crush",
            "mean girls", "makeover", "coming of age", "iconic", "quotable",
            "gossip", "cheerleader", "party", "teen drama", "social hierarchy",
            "90s", "2000s", "nostalgic"
        ],
        "feelings": [
            "want classic teen movie vibes",
            "feeling nostalgic for high school movies",
            "want something fun quotable and iconic",
            "in the mood for peak 90s or 2000s teen energy",
            "craving lighthearted teen drama and comedy",
            "want to rewatch something eternally rewatchable"
        ],
        "color": "hot_pink"
    },

    # ── 22 ─────────────────────────────────────────────
    "found_family": {
        "name": "Found Family Warmth",
        "emoji": "🏠❤️",
        "tagline": "The people you choose become your home",
        "description": (
            "Misfits, outcasts, and lonely people who find each other and become "
            "family. The beautiful realization that blood isn't everything — that "
            "the people you choose can become your home. These films celebrate "
            "unconventional bonds, unlikely friendships, and the healing power of "
            "belonging. They make you want to call your best friends, hug someone, "
            "and remember that you're never truly alone."
        ),
        "mood_keywords": [
            "found family", "friendship", "belonging", "misfits", "outcasts",
            "bond", "team", "unconventional family", "loyalty", "togetherness",
            "healing", "acceptance", "support", "crew", "gang", "group",
            "brotherhood", "sisterhood", "connection"
        ],
        "feelings": [
            "want to feel the warmth of belonging",
            "feeling alone and want to see people find each other",
            "craving stories about friendships that become family",
            "want to see misfits come together",
            "in the mood for group dynamics and bonding",
            "need to feel like connection is possible"
        ],
        "color": "orange1"
    },

    # ── 23 ─────────────────────────────────────────────
    "musical_euphoria": {
        "name": "Life's a Soundtrack",
        "emoji": "🎵🎸",
        "tagline": "The music is the story and the story is the music",
        "description": (
            "Music-driven films where the songs are as important as the story. "
            "Characters who express through music what they can't say in words. "
            "Electrifying performance sequences, soundtracks that become part of "
            "your identity, and that soaring feeling when a perfect song hits at "
            "the perfect moment. These films make you want to start a band, fall "
            "in love, dance in the rain, or just put on headphones and disappear."
        ),
        "mood_keywords": [
            "music", "musical", "soundtrack", "band", "singing", "dancing",
            "rock and roll", "concert", "performance", "rhythm", "melody",
            "euphoric", "soaring", "artistic expression", "musician",
            "songs", "vinyl", "festival"
        ],
        "feelings": [
            "want a movie with an amazing soundtrack",
            "in the mood for music-driven storytelling",
            "feeling musical and want something that sings",
            "craving that euphoric concert feeling",
            "want a film where music is the heart of everything",
            "feeling artistic and want creative inspiration"
        ],
        "color": "cyan"
    },

    # ── 24 ─────────────────────────────────────────────
    "cosmic_wonder": {
        "name": "Cosmic Wonder",
        "emoji": "🌌🔭",
        "tagline": "We are tiny and the universe is beautiful",
        "description": (
            "Philosophical science fiction that makes you feel small in the best "
            "way. Big questions about existence, consciousness, time, and humanity's "
            "place in an incomprehensibly vast universe. These films combine "
            "scientific awe with deep emotional resonance — the scale of the cosmos "
            "becomes a mirror for the most intimate human experiences. They leave "
            "you staring at the ceiling thinking about existence."
        ),
        "mood_keywords": [
            "space", "cosmos", "philosophical", "existence", "time", "universe",
            "sci-fi", "wonder", "awe", "consciousness", "humanity", "stars",
            "exploration", "infinity", "deep", "transcendent", "science",
            "meaning of life", "cerebral sci-fi"
        ],
        "feelings": [
            "want to contemplate the vastness of existence",
            "feeling philosophical about life and the universe",
            "in the mood for awe-inspiring science fiction",
            "want to feel small in a beautiful cosmic way",
            "craving deep thoughtful sci-fi",
            "want a film that makes me think about everything"
        ],
        "color": "blue_violet"
    },

    # ── 25 ─────────────────────────────────────────────
    "spectacle_fun": {
        "name": "Glorious Brain-Off Spectacle",
        "emoji": "💥🍿",
        "tagline": "Turn brain off. Explosions on. Maximum popcorn.",
        "description": (
            "Unabashed blockbuster entertainment where spectacle is the point. You "
            "know it's ridiculous — that's exactly why you love it. Giant creatures, "
            "massive explosions, impossible physics, and one-liner dialogue delivered "
            "with absolute conviction. No pretension, no subtlety, just pure "
            "mainlined visual spectacle designed to make you go 'WHOA' while "
            "shoveling popcorn into your face."
        ),
        "mood_keywords": [
            "blockbuster", "explosions", "spectacle", "popcorn", "fun",
            "dumb fun", "action", "CGI", "giant monsters", "disaster",
            "big budget", "turn brain off", "summer movie", "loud",
            "entertaining", "no thinking", "epic scale"
        ],
        "feelings": [
            "just want pure brainless entertainment",
            "want explosions and spectacle",
            "don't want to think just want wow factor",
            "in a popcorn movie mood",
            "want the biggest dumbest most fun thing possible",
            "craving maximum spectacle zero effort"
        ],
        "color": "bright_red"
    },
}


# ─────────────────────────────────────────────────────────
# MOVIE & SERIES DATABASE — 220+ Entries
# ─────────────────────────────────────────────────────────

def _m(title, year, genres, vibes, desc, tags, kind="movie"):
    """Helper to construct a media entry."""
    return {
        "title": title, "year": year, "type": kind,
        "genres": genres, "vibes": vibes, "desc": desc, "tags": tags
    }

MOVIES = [

    # ═══════════════════════════════════════════════════
    # RAUNCHY FUN & ZERO FILTER
    # ═══════════════════════════════════════════════════
    _m("American Pie", 1999, ["Comedy"],
       ["raunchy_fun", "teen_nostalgia"],
       "Four high school friends make a pact to lose their virginity before graduation.",
       ["hilarious", "crude", "friendship", "iconic"]),

    _m("She's Out of My League", 2010, ["Comedy", "Romance"],
       ["raunchy_fun", "authentic_real"],
       "An average airport security agent can't believe a gorgeous woman is interested in him.",
       ["underdog romance", "self-deprecating", "sweet", "funny"]),

    _m("Superbad", 2007, ["Comedy"],
       ["raunchy_fun", "nostalgic_coming_of_age"],
       "Two co-dependent teens try to score alcohol for a party before graduation separates them.",
       ["hilarious", "friendship", "coming of age", "iconic"]),

    _m("The 40-Year-Old Virgin", 2005, ["Comedy", "Romance"],
       ["raunchy_fun", "warm_comfort"],
       "A middle-aged man's friends discover he's a virgin and set out to help him.",
       ["heartwarming", "crude", "bromance", "wholesome underneath"]),

    _m("Knocked Up", 2007, ["Comedy", "Romance"],
       ["raunchy_fun", "authentic_real"],
       "A one-night stand leads to pregnancy, forcing two mismatched people to figure it out.",
       ["real", "messy", "funny", "growing up"]),

    _m("The Hangover", 2009, ["Comedy"],
       ["raunchy_fun", "chaos_energy"],
       "Three groomsmen retrace their steps through Las Vegas after a forgotten bachelor party.",
       ["wild", "outrageous", "mystery", "unforgettable"]),

    _m("Bridesmaids", 2011, ["Comedy"],
       ["raunchy_fun", "found_family"],
       "A woman's insecurities spiral as she competes for best friend status during wedding prep.",
       ["female friendship", "raw", "hilarious", "relatable"]),

    _m("Wedding Crashers", 2005, ["Comedy", "Romance"],
       ["raunchy_fun", "warm_comfort"],
       "Two divorce mediators crash weddings to meet women until one falls genuinely in love.",
       ["charming", "wild", "bromance", "romantic"]),

    _m("EuroTrip", 2004, ["Comedy", "Adventure"],
       ["raunchy_fun", "wanderlust"],
       "A dumped teenager travels across Europe with friends to find his pen pal.",
       ["outrageous", "travel", "teen", "absurd"]),

    _m("Road Trip", 2000, ["Comedy"],
       ["raunchy_fun", "chaos_energy"],
       "College friends race cross-country to intercept an accidentally mailed sex tape.",
       ["wild", "road trip", "absurd", "college"]),

    _m("Van Wilder", 2002, ["Comedy"],
       ["raunchy_fun", "teen_nostalgia"],
       "A legendary college party animal is forced to grow up when his dad cuts him off.",
       ["party", "crude", "charming", "college"]),

    _m("Sex Drive", 2008, ["Comedy"],
       ["raunchy_fun", "nostalgic_coming_of_age"],
       "A teen drives cross-country to lose his virginity to an online crush.",
       ["road trip", "hilarious", "teen", "absurd"]),

    # ═══════════════════════════════════════════════════
    # PAINFULLY REAL & AUTHENTICALLY HUMAN
    # ═══════════════════════════════════════════════════
    _m("Forgetting Sarah Marshall", 2008, ["Comedy", "Romance", "Drama"],
       ["authentic_real", "raunchy_fun", "cathartic_cry"],
       "A devastated composer goes to Hawaii to heal, only to find his ex at the same resort.",
       ["heartbreak", "vulnerability", "honest", "funny"]),

    _m("500 Days of Summer", 2009, ["Romance", "Comedy", "Drama"],
       ["authentic_real", "bittersweet_romance", "beautiful_ache"],
       "A greeting-card writer reflects on his failed relationship, questioning love vs. fantasy.",
       ["non-linear", "realistic", "bittersweet", "self-aware"]),

    _m("I Love You, Man", 2009, ["Comedy"],
       ["authentic_real", "found_family"],
       "A friendless groom searches for a best man and discovers the awkwardness of male bonding.",
       ["bromance", "awkward", "genuine", "sweet"]),

    _m("The Big Sick", 2017, ["Comedy", "Romance", "Drama"],
       ["authentic_real", "warm_comfort"],
       "A comedian and grad student navigate cultural differences while she's in a coma.",
       ["true story", "cultural clash", "honest", "tender"]),

    _m("Garden State", 2004, ["Comedy", "Drama", "Romance"],
       ["authentic_real", "beautiful_ache"],
       "A medicated actor returns home for his mother's funeral and begins to feel again.",
       ["numbness", "awakening", "indie", "melancholy"]),

    _m("Frances Ha", 2012, ["Comedy", "Drama"],
       ["authentic_real", "quirky_indie"],
       "A young dancer navigates friendship, ambition, and adulthood in New York City.",
       ["aimless", "friendship", "authentic", "charming"]),

    _m("Swingers", 1996, ["Comedy", "Drama"],
       ["authentic_real", "stylish_crime"],
       "Struggling actors in LA try to move on from breakups through the swing scene.",
       ["bromance", "90s cool", "heartbreak recovery", "authentic"]),

    _m("High Fidelity", 2000, ["Comedy", "Drama", "Romance"],
       ["authentic_real", "musical_euphoria"],
       "A record store owner revisits his top five breakups to understand why love fails.",
       ["music nerd", "self-examination", "witty", "honest"]),

    _m("Drinking Buddies", 2013, ["Comedy", "Drama", "Romance"],
       ["authentic_real", "beautiful_ache"],
       "Two brewery coworkers blur the lines of friendship while in other relationships.",
       ["improvised", "natural", "unresolved tension", "real"]),

    _m("Obvious Child", 2014, ["Comedy", "Romance"],
       ["authentic_real", "quirky_indie"],
       "A comedian deals with a breakup, job loss, and unplanned pregnancy with honest humor.",
       ["frank", "unapologetic", "real", "funny"]),

    _m("Enough Said", 2013, ["Comedy", "Romance"],
       ["authentic_real", "warm_comfort"],
       "A divorced masseuse falls for a sweet man while unknowingly befriending his ex-wife.",
       ["midlife", "genuine", "understated", "real"]),

    # ═══════════════════════════════════════════════════
    # ADRENALINE-SOAKED EPIC RIDE
    # ═══════════════════════════════════════════════════
    _m("Mad Max: Fury Road", 2015, ["Action", "Sci-Fi"],
       ["adrenaline_epic", "anti_establishment", "chaos_energy"],
       "A war rig driver rebels against a tyrannical warlord across a post-apocalyptic wasteland.",
       ["non-stop action", "feminist", "practical effects", "masterpiece"]),

    _m("Need for Speed", 2014, ["Action", "Thriller"],
       ["adrenaline_epic", "underdog_triumph"],
       "A street racer framed for murder seeks revenge in a cross-country underground race.",
       ["speed", "revenge", "cars", "real stunts"]),

    _m("The Fast and the Furious", 2001, ["Action", "Crime"],
       ["adrenaline_epic", "found_family"],
       "An undercover cop infiltrates street racers and finds loyalty blurring his mission.",
       ["cars", "family", "speed", "iconic"]),

    _m("The Hunger Games", 2012, ["Sci-Fi", "Action", "Drama"],
       ["adrenaline_epic", "anti_establishment"],
       "A girl volunteers to fight to the death in a televised arena to save her sister.",
       ["survival", "rebellion", "dystopian", "strong female lead"]),

    _m("The Maze Runner", 2014, ["Sci-Fi", "Action", "Thriller"],
       ["adrenaline_epic", "mind_bending"],
       "A teen wakes in a deadly maze with no memory and must lead others to escape.",
       ["mystery", "survival", "claustrophobic", "team"]),

    _m("Percy Jackson & the Olympians: The Lightning Thief", 2010,
       ["Fantasy", "Adventure", "Action"],
       ["adrenaline_epic", "found_family"],
       "A teenager discovers he's a demigod and must prevent a war among the Greek gods.",
       ["mythology", "quest", "chosen one", "adventure"]),

    _m("Edge of Tomorrow", 2014, ["Sci-Fi", "Action"],
       ["adrenaline_epic", "mind_bending"],
       "A soldier relives the same alien invasion battle repeatedly, getting better each time.",
       ["time loop", "alien war", "clever", "intense"]),

    _m("Ready Player One", 2018, ["Sci-Fi", "Action", "Adventure"],
       ["adrenaline_epic", "nostalgic_coming_of_age"],
       "In a VR-dominated future, a teen hunts for an Easter egg worth controlling the virtual world.",
       ["gaming", "pop culture", "quest", "visually stunning"]),

    _m("Divergent", 2014, ["Sci-Fi", "Action"],
       ["adrenaline_epic", "anti_establishment"],
       "A girl in a faction-based society discovers she doesn't fit any category.",
       ["dystopian", "identity", "rebellion", "chosen one"]),

    _m("Ender's Game", 2013, ["Sci-Fi", "Action"],
       ["adrenaline_epic", "cosmic_wonder"],
       "A gifted child is recruited to a military academy to prepare for an alien war.",
       ["strategy", "child soldier", "moral dilemma", "space"]),

    _m("Alita: Battle Angel", 2019, ["Sci-Fi", "Action"],
       ["adrenaline_epic", "surreal_dreamlike"],
       "A discarded cyborg is rebuilt and discovers her forgotten warrior identity.",
       ["cyberpunk", "identity", "fighting", "visually stunning"]),

    # ═══════════════════════════════════════════════════
    # THE BEAUTIFUL ACHE
    # ═══════════════════════════════════════════════════
    _m("Lost in Translation", 2003, ["Drama", "Romance"],
       ["beautiful_ache", "late_night_solitude"],
       "Two lonely Americans form an unlikely connection in the neon haze of Tokyo.",
       ["loneliness", "connection", "atmospheric", "whispered"]),

    _m("Her", 2013, ["Sci-Fi", "Romance", "Drama"],
       ["beautiful_ache", "cosmic_wonder"],
       "A lonely writer falls in love with his AI operating system.",
       ["loneliness", "technology", "intimacy", "futuristic"]),

    _m("Eternal Sunshine of the Spotless Mind", 2004,
       ["Sci-Fi", "Romance", "Drama"],
       ["beautiful_ache", "mind_bending", "bittersweet_romance"],
       "A couple erases each other from their memories, only to find each other again.",
       ["memory", "love", "loss", "non-linear"]),

    _m("Moonlight", 2016, ["Drama"],
       ["beautiful_ache", "authentic_real"],
       "A young Black man's identity unfolds across three defining chapters of his life.",
       ["identity", "masculinity", "tenderness", "poetic"]),

    _m("Manchester by the Sea", 2016, ["Drama"],
       ["beautiful_ache", "authentic_real"],
       "A man returns home to care for his nephew after his brother's death, confronting his past.",
       ["grief", "guilt", "understated", "devastating"]),

    _m("Never Let Me Go", 2010, ["Sci-Fi", "Drama", "Romance"],
       ["beautiful_ache", "creeping_dread"],
       "Students at an idyllic school slowly discover the horrifying purpose of their existence.",
       ["mortality", "acceptance", "quietly devastating", "elegant"]),

    _m("A Ghost Story", 2017, ["Drama", "Fantasy"],
       ["beautiful_ache", "cosmic_wonder"],
       "A ghost in a bedsheet watches time pass in the house where he lived and loved.",
       ["time", "grief", "patience", "existential"]),

    _m("The Virgin Suicides", 1999, ["Drama", "Romance"],
       ["beautiful_ache", "nostalgic_coming_of_age"],
       "Five sheltered sisters captivate neighborhood boys who can never truly know them.",
       ["mystery", "suburban", "ethereal", "tragic"]),

    _m("Anomalisa", 2015, ["Animation", "Drama"],
       ["beautiful_ache", "late_night_solitude"],
       "A motivational speaker perceives everyone as identical until he meets one unique woman.",
       ["isolation", "identity", "stop-motion", "melancholy"]),

    # ═══════════════════════════════════════════════════
    # WARM HUG CINEMA
    # ═══════════════════════════════════════════════════
    _m("When Harry Met Sally", 1989, ["Comedy", "Romance"],
       ["warm_comfort", "authentic_real"],
       "Two friends wrestle with whether men and women can ever be 'just friends.'",
       ["witty", "classic", "cozy", "New York"]),

    _m("Notting Hill", 1999, ["Comedy", "Romance"],
       ["warm_comfort", "bittersweet_romance"],
       "A humble London bookshop owner falls for the world's most famous actress.",
       ["charming", "British", "sweet", "fairy tale"]),

    _m("The Holiday", 2006, ["Comedy", "Romance"],
       ["warm_comfort", "warm_comfort"],
       "Two women swap homes across the ocean and find unexpected love.",
       ["Christmas", "cozy", "escapist", "feel-good"]),

    _m("About Time", 2013, ["Comedy", "Romance", "Fantasy"],
       ["warm_comfort", "cathartic_cry"],
       "A man who can time travel learns that the best moments don't need fixing.",
       ["family", "love", "cherishing moments", "beautiful"]),

    _m("Crazy, Rich Asians", 2018, ["Comedy", "Romance"],
       ["warm_comfort", "spectacle_fun"],
       "A woman discovers her boyfriend is the heir to one of Asia's wealthiest families.",
       ["glamorous", "culture clash", "family", "empowering"]),

    _m("Love Actually", 2003, ["Comedy", "Romance"],
       ["warm_comfort", "cathartic_cry"],
       "Eight intertwined London love stories unfold in the weeks before Christmas.",
       ["ensemble", "Christmas", "heartwarming", "iconic"]),

    _m("The Proposal", 2009, ["Comedy", "Romance"],
       ["warm_comfort", "raunchy_fun"],
       "A demanding editor forces her assistant to pretend to be her fiancé to avoid deportation.",
       ["enemies to lovers", "funny", "Alaska", "charming"]),

    _m("To All the Boys I've Loved Before", 2018, ["Romance", "Comedy"],
       ["warm_comfort", "teen_nostalgia"],
       "A girl's secret love letters are mailed out, turning her quiet life upside down.",
       ["adorable", "teen", "sweet", "cozy"]),

    _m("Sleepless in Seattle", 1993, ["Comedy", "Romance"],
       ["warm_comfort", "bittersweet_romance"],
       "A widower's son calls a radio show to find his dad a new wife.",
       ["fate", "classic", "tender", "romantic"]),

    # ═══════════════════════════════════════════════════
    # DARK & UNRELENTING
    # ═══════════════════════════════════════════════════
    _m("Nightcrawler", 2014, ["Crime", "Thriller"],
       ["dark_gritty", "late_night_solitude", "psychological_thriller"],
       "A driven loner becomes an unethical freelance crime journalist in nocturnal LA.",
       ["sociopathic", "media critique", "nocturnal", "disturbing"]),

    _m("Drive", 2011, ["Crime", "Drama", "Thriller"],
       ["dark_gritty", "late_night_solitude", "stylish_crime"],
       "A quiet Hollywood stunt driver moonlights as a getaway driver with violent consequences.",
       ["minimal dialogue", "neon noir", "ultraviolent", "atmospheric"]),

    _m("No Country for Old Men", 2007, ["Crime", "Drama", "Thriller"],
       ["dark_gritty", "psychological_thriller"],
       "A hunter stumbles on drug money and is pursued by an unstoppable killer.",
       ["relentless", "nihilistic", "Coen Brothers", "masterpiece"]),

    _m("Prisoners", 2013, ["Crime", "Drama", "Thriller"],
       ["dark_gritty", "psychological_thriller"],
       "A father takes justice into his own hands when his daughter disappears.",
       ["moral descent", "desperation", "rain-soaked", "intense"]),

    _m("Sicario", 2015, ["Action", "Crime", "Thriller"],
       ["dark_gritty", "adrenaline_epic"],
       "An idealistic FBI agent is drawn into a covert operation against a drug cartel.",
       ["moral grey area", "tension", "border war", "atmospheric"]),

    _m("Se7en", 1995, ["Crime", "Drama", "Thriller"],
       ["dark_gritty", "creeping_dread"],
       "Two detectives hunt a serial killer who uses the seven deadly sins as his MO.",
       ["disturbing", "rain", "iconic twist", "bleak"]),

    _m("Zodiac", 2007, ["Crime", "Drama", "Thriller"],
       ["dark_gritty", "authentic_real", "psychological_thriller"],
       "A cartoonist becomes obsessed with tracking the Zodiac Killer over decades.",
       ["obsession", "meticulous", "unsolved", "slow burn"]),

    _m("Gone Girl", 2014, ["Drama", "Thriller"],
       ["dark_gritty", "psychological_thriller"],
       "A man becomes the prime suspect when his wife vanishes on their anniversary.",
       ["toxic marriage", "media circus", "twist", "razor sharp"]),

    _m("Wind River", 2017, ["Crime", "Drama", "Thriller"],
       ["dark_gritty", "wanderlust"],
       "A hunter and FBI agent investigate a murder on a frigid Native American reservation.",
       ["snow", "injustice", "grief", "brutal"]),

    _m("Hell or High Water", 2016, ["Crime", "Drama", "Western"],
       ["dark_gritty", "anti_establishment"],
       "Two brothers rob banks to save their family ranch from foreclosure.",
       ["modern western", "class struggle", "dusty", "sharp"]),

    # ═══════════════════════════════════════════════════
    # REALITY GLITCH (MIND-BENDING)
    # ═══════════════════════════════════════════════════
    _m("Inception", 2010, ["Sci-Fi", "Action", "Thriller"],
       ["mind_bending", "adrenaline_epic"],
       "A thief who steals secrets through dream invasion takes on an impossible planting job.",
       ["dreams", "layers", "architecture", "spinning top"]),

    _m("The Matrix", 1999, ["Sci-Fi", "Action"],
       ["mind_bending", "anti_establishment", "adrenaline_epic"],
       "A hacker discovers reality is a simulation and joins a rebellion against the machines.",
       ["simulation", "red pill", "kung fu", "revolutionary"]),

    _m("Donnie Darko", 2001, ["Sci-Fi", "Drama", "Thriller"],
       ["mind_bending", "nostalgic_coming_of_age", "creeping_dread"],
       "A troubled teen is visited by a giant rabbit who tells him the world will end.",
       ["time travel", "suburban horror", "80s", "cult classic"]),

    _m("Memento", 2000, ["Thriller", "Mystery"],
       ["mind_bending", "dark_gritty"],
       "A man with no short-term memory hunts for his wife's killer using tattoos and notes.",
       ["reverse chronology", "unreliable narrator", "puzzle", "brilliant"]),

    _m("Arrival", 2016, ["Sci-Fi", "Drama"],
       ["mind_bending", "cosmic_wonder", "beautiful_ache"],
       "A linguist is recruited to communicate with aliens, discovering time isn't linear.",
       ["language", "time", "grief", "profound"]),

    _m("The Prestige", 2006, ["Drama", "Mystery", "Thriller"],
       ["mind_bending", "dark_gritty"],
       "Two rival magicians escalate their feud with increasingly dangerous tricks.",
       ["obsession", "sacrifice", "twist", "Victorian"]),

    _m("Coherence", 2013, ["Sci-Fi", "Thriller"],
       ["mind_bending", "creeping_dread"],
       "A dinner party unravels when a passing comet creates parallel realities.",
       ["low budget", "paranoia", "parallel worlds", "tense"]),

    _m("Predestination", 2014, ["Sci-Fi", "Thriller"],
       ["mind_bending", "cosmic_wonder"],
       "A temporal agent pursues a criminal across time in a mind-breaking loop.",
       ["time travel", "identity", "paradox", "mind-blown"]),

    _m("Source Code", 2011, ["Sci-Fi", "Thriller"],
       ["mind_bending", "adrenaline_epic"],
       "A soldier relives the last 8 minutes of a bombing victim's life to find the bomber.",
       ["time loop", "race against time", "identity", "clever"]),

    _m("Shutter Island", 2010, ["Thriller", "Mystery"],
       ["mind_bending", "creeping_dread", "psychological_thriller"],
       "A US Marshal investigates a psychiatric facility on a remote island.",
       ["paranoia", "unreliable reality", "twist", "atmospheric"]),

    # ═══════════════════════════════════════════════════
    # CHARMINGLY WEIRD (QUIRKY INDIE)
    # ═══════════════════════════════════════════════════
    _m("The Grand Budapest Hotel", 2014, ["Comedy", "Adventure"],
       ["quirky_indie", "stylish_crime"],
       "A legendary concierge and his protégé are framed for murder at a famous hotel.",
       ["Wes Anderson", "symmetrical", "whimsical", "pastel"]),

    _m("Moonrise Kingdom", 2012, ["Comedy", "Drama", "Romance"],
       ["quirky_indie", "nostalgic_coming_of_age"],
       "Two misfit kids fall in love and run away together on a New England island.",
       ["young love", "whimsical", "storybook", "adorable"]),

    _m("Little Miss Sunshine", 2006, ["Comedy", "Drama"],
       ["quirky_indie", "found_family", "cathartic_cry"],
       "A dysfunctional family road-trips to a children's beauty pageant.",
       ["family dysfunction", "road trip", "heartwarming", "indie"]),

    _m("Juno", 2007, ["Comedy", "Drama"],
       ["quirky_indie", "authentic_real", "nostalgic_coming_of_age"],
       "A sharp-witted teen navigates an unplanned pregnancy with dry humor and grace.",
       ["teen pregnancy", "witty", "soundtrack", "indie"]),

    _m("Napoleon Dynamite", 2004, ["Comedy"],
       ["quirky_indie", "nostalgic_coming_of_age"],
       "An awkward Idaho teen helps his friend run for class president.",
       ["deadpan", "absurd", "quotable", "cult classic"]),

    _m("Amélie", 2001, ["Comedy", "Romance"],
       ["quirky_indie", "surreal_dreamlike", "warm_comfort"],
       "A shy Parisian waitress secretly orchestrates happiness for others.",
       ["whimsical", "French", "colorful", "magical realism"]),

    _m("Hunt for the Wilderpeople", 2016, ["Comedy", "Adventure"],
       ["quirky_indie", "found_family", "wanderlust"],
       "A rebellious foster kid and his grumpy guardian go on the run in the NZ bush.",
       ["New Zealand", "heartwarming", "hilarious", "nature"]),

    _m("The Royal Tenenbaums", 2001, ["Comedy", "Drama"],
       ["quirky_indie", "found_family", "beautiful_ache"],
       "A family of former child prodigies reunites when their estranged father fakes illness.",
       ["dysfunctional family", "Wes Anderson", "melancholy", "witty"]),

    _m("Submarine", 2010, ["Comedy", "Drama", "Romance"],
       ["quirky_indie", "nostalgic_coming_of_age"],
       "A Welsh teen navigates first love while trying to save his parents' marriage.",
       ["British", "deadpan", "coming of age", "soundtrack"]),

    # ═══════════════════════════════════════════════════
    # CATHARTIC UGLY CRY
    # ═══════════════════════════════════════════════════
    _m("The Shawshank Redemption", 1994, ["Drama"],
       ["cathartic_cry", "underdog_triumph"],
       "A wrongly convicted banker endures decades in prison, never losing hope.",
       ["hope", "friendship", "patience", "redemption"]),

    _m("Good Will Hunting", 1997, ["Drama"],
       ["cathartic_cry", "found_family", "authentic_real"],
       "A genius janitor is forced into therapy where he confronts his painful past.",
       ["therapy", "potential", "Boston", "it's not your fault"]),

    _m("Dead Poets Society", 1989, ["Drama"],
       ["cathartic_cry", "anti_establishment", "nostalgic_coming_of_age"],
       "An unconventional teacher inspires students to seize the day at a rigid prep school.",
       ["carpe diem", "poetry", "freedom", "tragic"]),

    _m("Forrest Gump", 1994, ["Drama", "Romance"],
       ["cathartic_cry", "warm_comfort"],
       "A kind-hearted man with low IQ inadvertently influences major historical events.",
       ["innocence", "history", "love", "destiny"]),

    _m("The Pursuit of Happyness", 2006, ["Drama"],
       ["cathartic_cry", "underdog_triumph"],
       "A homeless salesman fights to build a future for himself and his young son.",
       ["perseverance", "fatherhood", "poverty", "triumph"]),

    _m("Life Is Beautiful", 1997, ["Comedy", "Drama", "War"],
       ["cathartic_cry", "warm_comfort"],
       "A father uses humor and imagination to protect his son in a Nazi concentration camp.",
       ["Holocaust", "love", "imagination", "heartbreaking"]),

    _m("Hachi: A Dog's Tale", 2009, ["Drama", "Family"],
       ["cathartic_cry", "warm_comfort"],
       "A loyal Akita waits at a train station for his deceased owner every day for years.",
       ["loyalty", "dog", "devastating", "true story"]),

    _m("Schindler's List", 1993, ["Drama", "History", "War"],
       ["cathartic_cry", "dark_gritty"],
       "A German businessman saves over a thousand Jewish lives during the Holocaust.",
       ["Holocaust", "humanity", "devastating", "masterpiece"]),

    _m("The Green Mile", 1999, ["Drama", "Fantasy"],
       ["cathartic_cry", "surreal_dreamlike"],
       "A death row corrections officer discovers an inmate has supernatural healing powers.",
       ["injustice", "miracles", "empathy", "devastating"]),

    # ═══════════════════════════════════════════════════
    # CREEPING DREAD
    # ═══════════════════════════════════════════════════
    _m("Hereditary", 2018, ["Horror", "Drama"],
       ["creeping_dread", "dark_gritty"],
       "A family unravels after the death of their secretive grandmother.",
       ["family trauma", "demonic", "unbearable tension", "art horror"]),

    _m("Midsommar", 2019, ["Horror", "Drama"],
       ["creeping_dread", "surreal_dreamlike"],
       "A grieving woman joins her boyfriend's trip to a Swedish midsummer festival gone wrong.",
       ["daylight horror", "breakup", "cult", "folk horror"]),

    _m("The Witch", 2015, ["Horror", "Drama"],
       ["creeping_dread", "dark_gritty"],
       "A Puritan family encounters evil forces in the woods beyond their farm.",
       ["period horror", "paranoia", "religious", "atmospheric"]),

    _m("It Follows", 2014, ["Horror", "Thriller"],
       ["creeping_dread", "nostalgic_coming_of_age"],
       "A teen is pursued by a supernatural entity passed through sexual contact.",
       ["relentless", "suburban", "dread", "allegory"]),

    _m("Get Out", 2017, ["Horror", "Thriller"],
       ["creeping_dread", "psychological_thriller", "anti_establishment"],
       "A Black man visits his white girlfriend's family estate and uncovers sinister secrets.",
       ["social horror", "racism", "brilliant", "twists"]),

    _m("The Babadook", 2014, ["Horror", "Drama"],
       ["creeping_dread", "beautiful_ache"],
       "A widowed mother is terrorized by a monster from her son's storybook.",
       ["grief", "motherhood", "psychological", "metaphorical"]),

    _m("Under the Skin", 2013, ["Sci-Fi", "Horror"],
       ["creeping_dread", "late_night_solitude", "surreal_dreamlike"],
       "An alien in human form lures men in Scotland for a mysterious purpose.",
       ["alien", "predatory", "hypnotic", "Scarlett Johansson"]),

    _m("The Lighthouse", 2019, ["Horror", "Drama"],
       ["creeping_dread", "chaos_energy", "late_night_solitude"],
       "Two lighthouse keepers descend into madness on a remote New England island.",
       ["isolation", "madness", "black and white", "mythological"]),

    _m("Annihilation", 2018, ["Sci-Fi", "Horror", "Thriller"],
       ["creeping_dread", "cosmic_wonder", "surreal_dreamlike"],
       "A biologist enters an expanding alien zone where nature mutates unpredictably.",
       ["body horror", "self-destruction", "alien", "beautiful"]),

    # ═══════════════════════════════════════════════════
    # UNHINGED CHAOS ENERGY
    # ═══════════════════════════════════════════════════
    _m("Everything Everywhere All at Once", 2022,
       ["Sci-Fi", "Action", "Comedy"],
       ["chaos_energy", "found_family", "cathartic_cry"],
       "A laundromat owner discovers she must channel alternate-universe versions of herself.",
       ["multiverse", "immigrant story", "absurdist", "emotional"]),

    _m("Scott Pilgrim vs. the World", 2010, ["Action", "Comedy", "Romance"],
       ["chaos_energy", "quirky_indie", "teen_nostalgia"],
       "A slacker must defeat his new girlfriend's seven evil exes in video-game-style battles.",
       ["video game", "comic book", "Edgar Wright", "energetic"]),

    _m("The Big Lebowski", 1998, ["Comedy", "Crime"],
       ["chaos_energy", "quirky_indie"],
       "A laid-back bowler is drawn into a kidnapping scheme through mistaken identity.",
       ["stoner", "nihilists", "quotable", "Coen Brothers"]),

    _m("Hot Fuzz", 2007, ["Action", "Comedy"],
       ["chaos_energy", "stylish_crime", "found_family"],
       "A top London cop is reassigned to a sleepy village with a disturbing secret.",
       ["buddy cop", "parody", "British", "Edgar Wright"]),

    _m("Swiss Army Man", 2016, ["Comedy", "Drama", "Fantasy"],
       ["chaos_energy", "beautiful_ache", "surreal_dreamlike"],
       "A stranded man befriends a flatulent corpse that becomes his survival tool.",
       ["fart jokes", "existential", "surprisingly touching", "weird"]),

    _m("Sorry to Bother You", 2018, ["Comedy", "Sci-Fi"],
       ["chaos_energy", "anti_establishment"],
       "A Black telemarketer discovers a magical key to success that leads somewhere horrifying.",
       ["surreal", "capitalism critique", "unhinged", "original"]),

    _m("Tucker and Dale vs Evil", 2010, ["Comedy", "Horror"],
       ["chaos_energy", "raunchy_fun"],
       "Two friendly hillbillies are mistaken for murderers by panicking college kids.",
       ["misunderstanding", "parody", "gory comedy", "clever"]),

    _m("Kung Fu Hustle", 2004, ["Action", "Comedy"],
       ["chaos_energy", "adrenaline_epic"],
       "A wannabe gangster accidentally becomes the hero of a kung-fu-filled slum.",
       ["martial arts", "Looney Tunes energy", "slapstick", "brilliant"]),

    _m("The Cabin in the Woods", 2012, ["Horror", "Comedy"],
       ["chaos_energy", "creeping_dread"],
       "Five friends visit a remote cabin, unknowingly controlled by a secret organization.",
       ["meta horror", "genre deconstruction", "twist", "clever"]),

    # ═══════════════════════════════════════════════════
    # 3AM SOLITUDE
    # ═══════════════════════════════════════════════════
    _m("Taxi Driver", 1976, ["Crime", "Drama"],
       ["late_night_solitude", "dark_gritty", "anti_establishment"],
       "An insomniac Vietnam vet drives a cab through nocturnal NYC's moral decay.",
       ["isolation", "urban decay", "obsession", "iconic"]),

    _m("Blade Runner", 1982, ["Sci-Fi", "Drama"],
       ["late_night_solitude", "cosmic_wonder", "surreal_dreamlike"],
       "A blade runner hunts rogue replicants in a rain-soaked dystopian Los Angeles.",
       ["what is human", "neon noir", "philosophical", "atmospheric"]),

    _m("Blade Runner 2049", 2017, ["Sci-Fi", "Drama"],
       ["late_night_solitude", "cosmic_wonder", "beautiful_ache"],
       "A new blade runner discovers a secret that could unravel society.",
       ["identity", "loneliness", "gorgeous", "meditative"]),

    _m("Moon", 2009, ["Sci-Fi", "Drama"],
       ["late_night_solitude", "mind_bending", "beautiful_ache"],
       "A lonely astronaut nearing the end of his lunar stint makes a disturbing discovery.",
       ["isolation", "identity", "Sam Rockwell", "quiet"]),

    _m("Collateral", 2004, ["Crime", "Thriller"],
       ["late_night_solitude", "dark_gritty", "stylish_crime"],
       "A cab driver is taken hostage by a hitman who has five stops to make in one night.",
       ["nocturnal LA", "tension", "Tom Cruise villain", "atmospheric"]),

    _m("The Machinist", 2004, ["Drama", "Thriller"],
       ["late_night_solitude", "mind_bending", "creeping_dread"],
       "An insomniac factory worker's reality deteriorates as he wastes away.",
       ["insomnia", "paranoia", "emaciated", "psychological"]),

    _m("First Reformed", 2017, ["Drama", "Thriller"],
       ["late_night_solitude", "beautiful_ache", "anti_establishment"],
       "A tormented priest journals his despair while counseling an environmental activist.",
       ["existential crisis", "faith", "environment", "bleak"]),

    _m("Into the Wild", 2007, ["Adventure", "Drama"],
       ["late_night_solitude", "wanderlust", "anti_establishment"],
       "A young idealist abandons society to live alone in the Alaskan wilderness.",
       ["solitude", "nature", "freedom", "tragic idealism"]),

    # ═══════════════════════════════════════════════════
    # GOLDEN HOUR NOSTALGIA (COMING-OF-AGE)
    # ═══════════════════════════════════════════════════
    _m("Stand by Me", 1986, ["Adventure", "Drama"],
       ["nostalgic_coming_of_age", "found_family"],
       "Four boys trek through the Oregon woods to find a dead body in the summer of '59.",
       ["friendship", "childhood", "adventure", "bittersweet"]),

    _m("Dazed and Confused", 1993, ["Comedy"],
       ["nostalgic_coming_of_age", "raunchy_fun"],
       "Teens celebrate the last day of school in 1976 with hazing, partying, and cruising.",
       ["70s", "soundtrack", "hangout movie", "classic"]),

    _m("Lady Bird", 2017, ["Comedy", "Drama"],
       ["nostalgic_coming_of_age", "authentic_real"],
       "A strong-willed teen navigates love, ambition, and her complex bond with her mother.",
       ["mother-daughter", "Sacramento", "identity", "tender"]),

    _m("The Perks of Being a Wallflower", 2012, ["Drama", "Romance"],
       ["nostalgic_coming_of_age", "found_family", "beautiful_ache"],
       "An introverted freshman is taken in by two charismatic seniors.",
       ["friendship", "trauma", "music", "we are infinite"]),

    _m("Boyhood", 2014, ["Drama"],
       ["nostalgic_coming_of_age", "authentic_real"],
       "A boy's life unfolds from ages 6 to 18, filmed over 12 actual years.",
       ["real time", "subtle", "ambitious", "life itself"]),

    _m("Almost Famous", 2000, ["Comedy", "Drama", "Music"],
       ["nostalgic_coming_of_age", "musical_euphoria"],
       "A teenage journalist tours with a rock band for Rolling Stone magazine.",
       ["70s rock", "groupies", "coming of age", "magical"]),

    _m("The Edge of Seventeen", 2016, ["Comedy", "Drama"],
       ["nostalgic_coming_of_age", "authentic_real"],
       "An angsty teen's world crumbles when her best friend starts dating her brother.",
       ["teen angst", "sharp wit", "relatable", "honest"]),

    _m("Mid90s", 2018, ["Comedy", "Drama"],
       ["nostalgic_coming_of_age", "authentic_real"],
       "A 13-year-old finds belonging among older skateboarders in 90s LA.",
       ["skateboarding", "90s", "fitting in", "raw"]),

    _m("Adventureland", 2009, ["Comedy", "Romance"],
       ["nostalgic_coming_of_age", "authentic_real", "musical_euphoria"],
       "A college grad takes a summer job at a crappy amusement park and finds love.",
       ["80s", "summer job", "real", "bittersweet"]),

    _m("Ferris Bueller's Day Off", 1986, ["Comedy"],
       ["nostalgic_coming_of_age", "chaos_energy"],
       "A charming teen orchestrates an elaborate skip day in Chicago.",
       ["iconic", "freedom", "joy", "fourth wall"]),

    # ═══════════════════════════════════════════════════
    # SMOOTH CRIMINAL COOL
    # ═══════════════════════════════════════════════════
    _m("Pulp Fiction", 1994, ["Crime", "Drama"],
       ["stylish_crime", "chaos_energy"],
       "Interwoven stories of LA criminals, a boxer, and a briefcase.",
       ["non-linear", "dialogue", "iconic", "Tarantino"]),

    _m("Goodfellas", 1990, ["Crime", "Drama"],
       ["stylish_crime", "dark_gritty"],
       "The rise and fall of a mobster from street kid to FBI informant.",
       ["mafia", "narration", "Scorsese", "epic"]),

    _m("Ocean's Eleven", 2001, ["Crime", "Comedy"],
       ["stylish_crime", "warm_comfort"],
       "A charismatic thief assembles a team of specialists to rob three Las Vegas casinos.",
       ["heist", "cool", "ensemble", "slick"]),

    _m("Baby Driver", 2017, ["Action", "Crime", "Music"],
       ["stylish_crime", "musical_euphoria", "adrenaline_epic"],
       "A young getaway driver syncs his heists to music to drown out tinnitus.",
       ["music-driven", "car chases", "Edgar Wright", "rhythm"]),

    _m("Snatch", 2000, ["Crime", "Comedy"],
       ["stylish_crime", "chaos_energy"],
       "A stolen diamond connects Turkish boxing promoters, gangsters, and travelers.",
       ["Guy Ritchie", "fast-paced", "ensemble", "witty"]),

    _m("Heat", 1995, ["Crime", "Drama", "Action"],
       ["stylish_crime", "dark_gritty"],
       "A meticulous thief and an obsessive detective circle each other in Los Angeles.",
       ["cat and mouse", "De Niro vs Pacino", "epic", "shootout"]),

    _m("Reservoir Dogs", 1992, ["Crime", "Thriller"],
       ["stylish_crime", "dark_gritty"],
       "A diamond heist goes wrong, and the surviving criminals suspect a rat among them.",
       ["paranoia", "Tarantino", "non-linear", "intense"]),

    _m("Logan Lucky", 2017, ["Comedy", "Crime"],
       ["stylish_crime", "raunchy_fun", "underdog_triumph"],
       "Two brothers plan a heist during a NASCAR race in rural West Virginia.",
       ["blue collar heist", "funny", "clever", "charming"]),

    _m("The Town", 2010, ["Crime", "Drama", "Thriller"],
       ["stylish_crime", "dark_gritty", "bittersweet_romance"],
       "A bank robber falls for a woman he took hostage while planning one last job.",
       ["Boston", "heist", "loyalty", "intense"]),

    # ═══════════════════════════════════════════════════
    # LOVE THAT LEAVES A MARK
    # ═══════════════════════════════════════════════════
    _m("Before Sunrise", 1995, ["Romance", "Drama"],
       ["bittersweet_romance", "authentic_real", "wanderlust"],
       "Two strangers spend one magical night walking and talking through Vienna.",
       ["conversation", "connection", "fleeting", "perfect"]),

    _m("Before Sunset", 2004, ["Romance", "Drama"],
       ["bittersweet_romance", "authentic_real"],
       "The Vienna couple reunites in Paris nine years later with everything unsaid.",
       ["regret", "what if", "real-time", "devastating"]),

    _m("Call Me by Your Name", 2017, ["Romance", "Drama"],
       ["bittersweet_romance", "beautiful_ache"],
       "A teen falls for his father's research assistant during a languorous Italian summer.",
       ["summer", "first love", "Italy", "aching beauty"]),

    _m("Pride & Prejudice", 2005, ["Romance", "Drama"],
       ["bittersweet_romance", "warm_comfort"],
       "A spirited woman and a proud aristocrat clash and fall in love in Regency England.",
       ["period", "tension", "rain scene", "timeless"]),

    _m("La La Land", 2016, ["Musical", "Romance", "Drama"],
       ["bittersweet_romance", "musical_euphoria"],
       "A jazz pianist and an aspiring actress chase dreams that may cost them their love.",
       ["dreams vs love", "Hollywood", "music", "bittersweet ending"]),

    _m("Blue Valentine", 2010, ["Romance", "Drama"],
       ["bittersweet_romance", "authentic_real", "dark_gritty"],
       "A couple's love story is told through the intercut of their beginning and end.",
       ["raw", "painful", "honest", "dual timeline"]),

    _m("In the Mood for Love", 2000, ["Romance", "Drama"],
       ["bittersweet_romance", "beautiful_ache", "surreal_dreamlike"],
       "Two neighbors discover their spouses are having an affair and fall for each other.",
       ["repressed desire", "Hong Kong", "gorgeous", "restrained"]),

    _m("Portrait of a Lady on Fire", 2019, ["Romance", "Drama"],
       ["bittersweet_romance", "beautiful_ache"],
       "A painter falls for the reluctant bride she's been commissioned to paint.",
       ["female gaze", "18th century", "devastating", "beautiful"]),

    _m("Atonement", 2007, ["Romance", "Drama", "War"],
       ["bittersweet_romance", "cathartic_cry"],
       "A lie told by a young girl destroys the lives of two lovers across WWII.",
       ["guilt", "war", "tragic", "literary"]),

    # ═══════════════════════════════════════════════════
    # FEVER DREAM BEAUTIFUL
    # ═══════════════════════════════════════════════════
    _m("Pan's Labyrinth", 2006, ["Fantasy", "Drama", "War"],
       ["surreal_dreamlike", "dark_gritty", "cathartic_cry"],
       "A girl escapes post-Civil War Spain into a dark fairy tale underworld.",
       ["fairy tale", "dark fantasy", "del Toro", "haunting"]),

    _m("Spirited Away", 2001, ["Animation", "Fantasy", "Adventure"],
       ["surreal_dreamlike", "nostalgic_coming_of_age"],
       "A girl trapped in a spirit world must work in a magical bathhouse to free her parents.",
       ["Miyazaki", "magical", "Japanese", "enchanting"]),

    _m("Big Fish", 2003, ["Fantasy", "Drama"],
       ["surreal_dreamlike", "cathartic_cry", "warm_comfort"],
       "A son tries to separate truth from fiction in his dying father's fantastical life stories.",
       ["tall tales", "father-son", "Tim Burton", "magical"]),

    _m("Edward Scissorhands", 1990, ["Fantasy", "Drama", "Romance"],
       ["surreal_dreamlike", "beautiful_ache"],
       "A gentle artificial man with scissors for hands is taken in by a suburban family.",
       ["outsider", "Tim Burton", "gothic", "tender"]),

    _m("The Fall", 2006, ["Adventure", "Drama", "Fantasy"],
       ["surreal_dreamlike", "cathartic_cry"],
       "A stuntman tells an epic story to a little girl in a 1920s hospital.",
       ["visually stunning", "storytelling", "imagination", "gorgeous"]),

    _m("The Shape of Water", 2017, ["Fantasy", "Drama", "Romance"],
       ["surreal_dreamlike", "bittersweet_romance"],
       "A mute janitor falls in love with a captive amphibian creature.",
       ["fairy tale", "Cold War", "del Toro", "unusual love"]),

    _m("Paprika", 2006, ["Animation", "Sci-Fi", "Thriller"],
       ["surreal_dreamlike", "mind_bending", "chaos_energy"],
       "A device that allows therapists to enter dreams is stolen with reality-bending consequences.",
       ["anime", "dreams", "psychedelic", "Satoshi Kon"]),

    _m("A Monster Calls", 2016, ["Fantasy", "Drama"],
       ["surreal_dreamlike", "cathartic_cry"],
       "A boy dealing with his mother's illness is visited by a tree monster with stories.",
       ["grief", "fairy tales", "growing up", "devastating"]),

    # ═══════════════════════════════════════════════════
    # BURN THE SYSTEM
    # ═══════════════════════════════════════════════════
    _m("V for Vendetta", 2005, ["Action", "Drama", "Sci-Fi"],
       ["anti_establishment", "adrenaline_epic"],
       "A masked vigilante fights a totalitarian UK government with ideas and explosives.",
       ["revolution", "Guy Fawkes", "freedom", "iconic"]),

    _m("Snowpiercer", 2013, ["Sci-Fi", "Action", "Drama"],
       ["anti_establishment", "adrenaline_epic", "dark_gritty"],
       "Survivors on a perpetual-motion train rebel against a rigid class system.",
       ["class warfare", "train", "Bong Joon-ho", "allegory"]),

    _m("Parasite", 2019, ["Drama", "Thriller", "Comedy"],
       ["anti_establishment", "psychological_thriller", "dark_gritty"],
       "A poor family schemes to infiltrate a wealthy household with devastating results.",
       ["class divide", "twists", "Bong Joon-ho", "masterpiece"]),

    _m("Network", 1976, ["Drama"],
       ["anti_establishment", "authentic_real"],
       "A deranged news anchor becomes the voice of populist rage on live television.",
       ["media", "mad as hell", "prophetic", "satire"]),

    _m("The Platform", 2019, ["Horror", "Sci-Fi", "Thriller"],
       ["anti_establishment", "creeping_dread"],
       "In a vertical prison, food descends level by level — those above eat, those below starve.",
       ["allegory", "brutal", "Spanish", "class system"]),

    _m("Equilibrium", 2002, ["Sci-Fi", "Action"],
       ["anti_establishment", "adrenaline_epic"],
       "In an emotionless dystopia, a top enforcer begins to feel and joins the resistance.",
       ["gun kata", "emotion as crime", "Orwellian", "cult classic"]),

    _m("They Live", 1988, ["Sci-Fi", "Action", "Horror"],
       ["anti_establishment", "chaos_energy"],
       "A drifter discovers sunglasses that reveal aliens controlling humanity through media.",
       ["conspiracy", "fight scene", "John Carpenter", "punk"]),

    _m("In Time", 2011, ["Sci-Fi", "Action", "Thriller"],
       ["anti_establishment", "adrenaline_epic"],
       "In a world where time is currency, a poor man fights the system with stolen years.",
       ["time as money", "class warfare", "chase", "concept"]),

    # ═══════════════════════════════════════════════════
    # HORIZON CALLING (WANDERLUST)
    # ═══════════════════════════════════════════════════
    _m("The Secret Life of Walter Mitty", 2013,
       ["Adventure", "Comedy", "Drama"],
       ["wanderlust", "underdog_triumph", "warm_comfort"],
       "A daydreaming photo editor goes on a real adventure to find a missing negative.",
       ["Iceland", "self-discovery", "beautiful", "inspiring"]),

    _m("Wild", 2014, ["Adventure", "Drama"],
       ["wanderlust", "cathartic_cry", "beautiful_ache"],
       "A woman hikes the Pacific Crest Trail to heal from grief and self-destruction.",
       ["solo", "nature", "healing", "Reese Witherspoon"]),

    _m("The Motorcycle Diaries", 2004, ["Adventure", "Drama"],
       ["wanderlust", "anti_establishment", "nostalgic_coming_of_age"],
       "Young Che Guevara's transformative motorcycle journey across South America.",
       ["political awakening", "friendship", "scenery", "true story"]),

    _m("Nomadland", 2020, ["Drama"],
       ["wanderlust", "beautiful_ache", "authentic_real"],
       "A woman lives as a modern-day nomad in a van after economic collapse.",
       ["van life", "community", "American West", "meditative"]),

    _m("Captain Fantastic", 2016, ["Comedy", "Drama"],
       ["wanderlust", "found_family", "anti_establishment"],
       "A father raises his children off-grid in the Pacific Northwest wilderness.",
       ["alternative living", "parenting", "nature", "clashing worlds"]),

    _m("The Darjeeling Limited", 2007, ["Comedy", "Adventure", "Drama"],
       ["wanderlust", "quirky_indie", "found_family"],
       "Three estranged brothers reconnect on a train journey across India.",
       ["Wes Anderson", "India", "family", "spiritual"]),

    _m("127 Hours", 2010, ["Adventure", "Drama"],
       ["wanderlust", "underdog_triumph"],
       "A canyoneer is trapped by a boulder and must make an impossible choice to survive.",
       ["survival", "true story", "visceral", "willpower"]),

    _m("The Way", 2010, ["Adventure", "Drama"],
       ["wanderlust", "cathartic_cry", "found_family"],
       "A grieving father walks the Camino de Santiago to honor his dead son.",
       ["pilgrimage", "grief", "Spain", "spiritual"]),

    # ═══════════════════════════════════════════════════
    # MIND GAMES & MANIPULATION
    # ═══════════════════════════════════════════════════
    _m("The Silence of the Lambs", 1991, ["Crime", "Thriller", "Horror"],
       ["psychological_thriller", "creeping_dread"],
       "An FBI trainee seeks a brilliant imprisoned cannibal's help to catch a serial killer.",
       ["Hannibal", "cat and mouse", "iconic", "terrifying"]),

    _m("Black Swan", 2010, ["Drama", "Thriller"],
       ["psychological_thriller", "creeping_dread", "surreal_dreamlike"],
       "A ballet dancer's pursuit of perfection pushes her into paranoid psychosis.",
       ["obsession", "duality", "body horror", "Aronofsky"]),

    _m("The Talented Mr. Ripley", 1999, ["Crime", "Drama", "Thriller"],
       ["psychological_thriller", "stylish_crime"],
       "A young con man insinuates himself into a wealthy playboy's life in 1950s Italy.",
       ["identity theft", "obsession", "Italy", "unsettling"]),

    _m("Knives Out", 2019, ["Comedy", "Crime", "Mystery"],
       ["psychological_thriller", "chaos_energy", "stylish_crime"],
       "A detective investigates the death of a wealthy patriarch among his scheming family.",
       ["whodunit", "clever", "ensemble", "fun"]),

    _m("The Game", 1997, ["Drama", "Mystery", "Thriller"],
       ["psychological_thriller", "mind_bending"],
       "A wealthy man's brother gifts him a mysterious 'game' that takes over his reality.",
       ["paranoia", "Fincher", "reality blurring", "twists"]),

    _m("Oldboy", 2003, ["Action", "Drama", "Thriller"],
       ["psychological_thriller", "dark_gritty", "chaos_energy"],
       "A man imprisoned for 15 years without reason is released to find his captor.",
       ["revenge", "Korean", "devastating twist", "brutal"]),

    _m("Thoroughbreds", 2017, ["Drama", "Thriller"],
       ["psychological_thriller", "dark_gritty"],
       "Two privileged teenage girls reconnect and plot a sinister act with chilling calm.",
       ["sociopathy", "dark comedy", "tension", "cold"]),

    _m("Primal Fear", 1996, ["Crime", "Drama", "Thriller"],
       ["psychological_thriller", "stylish_crime"],
       "A defense attorney takes on the case of a seemingly innocent altar boy accused of murder.",
       ["courtroom", "twist", "manipulation", "debut Norton"]),

    # ═══════════════════════════════════════════════════
    # HEART OF A FIGHTER (UNDERDOG TRIUMPH)
    # ═══════════════════════════════════════════════════
    _m("Rocky", 1976, ["Drama", "Sport"],
       ["underdog_triumph", "cathartic_cry"],
       "A small-time Philadelphia boxer gets a once-in-a-lifetime shot at the heavyweight title.",
       ["boxing", "training montage", "heart", "iconic"]),

    _m("Whiplash", 2014, ["Drama", "Music"],
       ["underdog_triumph", "dark_gritty", "musical_euphoria"],
       "A jazz drumming student is pushed to the limit by a terrifying instructor.",
       ["obsession", "music", "abuse", "greatness"]),

    _m("Warrior", 2011, ["Drama", "Sport"],
       ["underdog_triumph", "cathartic_cry", "found_family"],
       "Two estranged brothers enter the same MMA tournament, each fighting personal demons.",
       ["family", "MMA", "redemption", "devastating"]),

    _m("Creed", 2015, ["Drama", "Sport"],
       ["underdog_triumph", "found_family"],
       "Apollo Creed's son seeks Rocky's mentorship to forge his own boxing legacy.",
       ["legacy", "boxing", "mentorship", "powerful"]),

    _m("Remember the Titans", 2000, ["Drama", "Sport"],
       ["underdog_triumph", "found_family"],
       "A newly integrated high school football team overcomes racism in 1970s Virginia.",
       ["racism", "teamwork", "inspirational", "true story"]),

    _m("Coach Carter", 2005, ["Drama", "Sport"],
       ["underdog_triumph", "anti_establishment"],
       "A controversial basketball coach benches his undefeated team over poor grades.",
       ["education", "discipline", "inspirational", "true story"]),

    _m("Eddie the Eagle", 2016, ["Comedy", "Drama", "Sport"],
       ["underdog_triumph", "warm_comfort"],
       "A lovable British underdog defies everyone to compete in Olympic ski jumping.",
       ["Olympics", "heart", "British", "feel-good"]),

    _m("Cool Runnings", 1993, ["Comedy", "Sport"],
       ["underdog_triumph", "found_family", "warm_comfort"],
       "Jamaica's first bobsled team overcomes ridicule to compete in the Winter Olympics.",
       ["Olympics", "team", "hilarious", "heartwarming"]),

    _m("The Karate Kid", 1984, ["Action", "Drama", "Sport"],
       ["underdog_triumph", "nostalgic_coming_of_age", "found_family"],
       "A bullied teen learns karate and life lessons from an unlikely Japanese mentor.",
       ["mentorship", "training", "80s", "crane kick"]),

    # ═══════════════════════════════════════════════════
    # PEAK TEEN ENERGY
    # ═══════════════════════════════════════════════════
    _m("Mean Girls", 2004, ["Comedy"],
       ["teen_nostalgia", "chaos_energy"],
       "A homeschooled girl infiltrates the most exclusive clique at her new high school.",
       ["quotable", "cliques", "Tina Fey", "iconic"]),

    _m("Clueless", 1995, ["Comedy", "Romance"],
       ["teen_nostalgia", "warm_comfort"],
       "A wealthy Beverly Hills teen plays matchmaker while navigating her own love life.",
       ["90s", "fashion", "quotable", "Jane Austen"]),

    _m("10 Things I Hate About You", 1999, ["Comedy", "Romance"],
       ["teen_nostalgia", "bittersweet_romance"],
       "A scheme to date a popular girl requires first finding someone for her angry sister.",
       ["Shakespeare", "Heath Ledger", "90s", "perfect"]),

    _m("Easy A", 2010, ["Comedy", "Romance"],
       ["teen_nostalgia", "quirky_indie"],
       "A clean-cut student's fake reputation as the school tramp spirals out of control.",
       ["smart", "meta", "Emma Stone", "sharp"]),

    _m("Booksmart", 2019, ["Comedy"],
       ["teen_nostalgia", "found_family", "raunchy_fun"],
       "Two overachieving best friends cram four years of partying into one epic night.",
       ["female friendship", "smart", "fresh", "hilarious"]),

    _m("Bring It On", 2000, ["Comedy", "Sport"],
       ["teen_nostalgia", "underdog_triumph"],
       "A cheerleading captain discovers her squad's routines were stolen from a rival team.",
       ["cheerleading", "competition", "fun", "iconic"]),

    _m("The Breakfast Club", 1985, ["Comedy", "Drama"],
       ["teen_nostalgia", "found_family", "nostalgic_coming_of_age"],
       "Five high school stereotypes discover common ground during Saturday detention.",
       ["John Hughes", "identity", "iconic", "timeless"]),

    _m("She's All That", 1999, ["Comedy", "Romance"],
       ["teen_nostalgia", "warm_comfort"],
       "A popular jock bets he can turn an art nerd into prom queen.",
       ["makeover", "90s", "prom", "sweet"]),

    # ═══════════════════════════════════════════════════
    # FOUND FAMILY WARMTH
    # ═══════════════════════════════════════════════════
    _m("Guardians of the Galaxy", 2014, ["Action", "Sci-Fi", "Comedy"],
       ["found_family", "adrenaline_epic", "musical_euphoria"],
       "A group of intergalactic misfits must work together to save the universe.",
       ["misfits", "space", "soundtrack", "heartwarming"]),

    _m("The Goonies", 1985, ["Adventure", "Comedy"],
       ["found_family", "adrenaline_epic", "nostalgic_coming_of_age"],
       "A group of kids follow a treasure map to save their neighborhood from demolition.",
       ["80s", "treasure hunt", "adventure", "friendship"]),

    _m("Short Term 12", 2013, ["Drama"],
       ["found_family", "authentic_real", "cathartic_cry"],
       "A supervisor at a foster-care facility confronts her own past while helping troubled teens.",
       ["foster care", "healing", "raw", "powerful"]),

    _m("The Peanut Butter Falcon", 2019, ["Adventure", "Comedy", "Drama"],
       ["found_family", "wanderlust", "warm_comfort"],
       "A young man with Down syndrome escapes his care facility to become a pro wrestler.",
       ["unlikely friendship", "road trip", "heartwarming", "Southern"]),

    _m("Paddington 2", 2017, ["Comedy", "Adventure", "Family"],
       ["found_family", "warm_comfort"],
       "The lovable bear is framed for a crime and must clear his name from prison.",
       ["wholesome", "British", "perfect", "pure joy"]),

    _m("Lilo & Stitch", 2002, ["Animation", "Comedy", "Family"],
       ["found_family", "warm_comfort"],
       "A lonely Hawaiian girl adopts an alien disguised as a dog.",
       ["ohana", "misfits", "Elvis", "emotional"]),

    _m("Pitch Perfect", 2012, ["Comedy", "Music"],
       ["found_family", "musical_euphoria", "teen_nostalgia"],
       "A reluctant freshman joins an a cappella group that becomes her unlikely family.",
       ["music", "competition", "funny", "empowering"]),

    _m("Hook", 1991, ["Adventure", "Comedy", "Family"],
       ["found_family", "nostalgic_coming_of_age"],
       "A grown-up Peter Pan must return to Neverland to save his children.",
       ["nostalgia", "inner child", "Spielberg", "magical"]),

    # ═══════════════════════════════════════════════════
    # LIFE'S A SOUNDTRACK
    # ═══════════════════════════════════════════════════
    _m("Sing Street", 2016, ["Comedy", "Drama", "Music"],
       ["musical_euphoria", "nostalgic_coming_of_age", "warm_comfort"],
       "A Dublin teen starts a band to impress a girl during the bleak 1980s.",
       ["80s music", "coming of age", "joyful", "original songs"]),

    _m("Begin Again", 2013, ["Comedy", "Drama", "Music"],
       ["musical_euphoria", "authentic_real", "warm_comfort"],
       "A disgraced music exec and a heartbroken singer-songwriter record an album in NYC streets.",
       ["New York", "collaboration", "raw music", "uplifting"]),

    _m("School of Rock", 2003, ["Comedy", "Music"],
       ["musical_euphoria", "found_family", "underdog_triumph"],
       "A failed rocker poses as a substitute teacher and turns his class into a rock band.",
       ["Jack Black", "hilarious", "music education", "heartwarming"]),

    _m("Once", 2007, ["Romance", "Music", "Drama"],
       ["musical_euphoria", "bittersweet_romance", "authentic_real"],
       "A Dublin busker and Czech immigrant make music and fall for each other briefly.",
       ["intimate", "real", "Oscar-winning songs", "low budget"]),

    _m("Bohemian Rhapsody", 2018, ["Drama", "Music"],
       ["musical_euphoria", "underdog_triumph"],
       "The story of Freddie Mercury and Queen's meteoric rise to rock immortality.",
       ["Queen", "Live Aid", "iconic", "Freddie"]),

    _m("Inside Llewyn Davis", 2013, ["Drama", "Music"],
       ["musical_euphoria", "beautiful_ache", "late_night_solitude"],
       "A struggling folk singer navigates 1961 Greenwich Village with only his guitar and a cat.",
       ["folk music", "failure", "Coen Brothers", "melancholy"]),

    _m("That Thing You Do!", 1996, ["Comedy", "Drama", "Music"],
       ["musical_euphoria", "nostalgic_coming_of_age", "warm_comfort"],
       "A small-town band has a one-hit wonder that catapults them into 1960s stardom.",
       ["60s", "one-hit wonder", "Tom Hanks", "joyful"]),

    _m("Rocketman", 2019, ["Drama", "Music"],
       ["musical_euphoria", "cathartic_cry"],
       "A fantastical retelling of Elton John's breakthrough years.",
       ["Elton John", "musical fantasy", "addiction", "self-acceptance"]),

    # ═══════════════════════════════════════════════════
    # COSMIC WONDER
    # ═══════════════════════════════════════════════════
    _m("Interstellar", 2014, ["Sci-Fi", "Drama", "Adventure"],
       ["cosmic_wonder", "cathartic_cry", "adrenaline_epic"],
       "A pilot travels through a wormhole to find humanity a new home as Earth dies.",
       ["space", "time", "fatherhood", "awe-inspiring"]),

    _m("Arrival", 2016, ["Sci-Fi", "Drama"],
       ["cosmic_wonder", "mind_bending", "beautiful_ache"],
       "A linguist deciphers alien language and discovers it changes how she perceives time.",
       ["language", "non-linear time", "grief", "profound"]),

    _m("Contact", 1997, ["Sci-Fi", "Drama"],
       ["cosmic_wonder", "underdog_triumph"],
       "A SETI scientist detects a signal from deep space with plans for a mysterious machine.",
       ["faith vs science", "first contact", "Jodie Foster", "thoughtful"]),

    _m("2001: A Space Odyssey", 1968, ["Sci-Fi"],
       ["cosmic_wonder", "surreal_dreamlike", "late_night_solitude"],
       "Humanity encounters mysterious monoliths guiding evolution across millions of years.",
       ["Kubrick", "HAL", "transcendence", "visionary"]),

    _m("Ex Machina", 2014, ["Sci-Fi", "Drama", "Thriller"],
       ["cosmic_wonder", "psychological_thriller", "creeping_dread"],
       "A programmer is invited to evaluate whether an AI has true consciousness.",
       ["AI", "consciousness", "manipulation", "claustrophobic"]),

    _m("The Martian", 2015, ["Sci-Fi", "Adventure"],
       ["cosmic_wonder", "underdog_triumph", "warm_comfort"],
       "A botanist stranded on Mars must science his way to survival.",
       ["survival", "humor", "science", "hopeful"]),

    _m("Ad Astra", 2019, ["Sci-Fi", "Drama"],
       ["cosmic_wonder", "late_night_solitude", "beautiful_ache"],
       "An astronaut travels to Neptune to find his missing father and confront his loneliness.",
       ["father-son", "isolation", "introspective", "gorgeous"]),

    _m("Gravity", 2013, ["Sci-Fi", "Thriller"],
       ["cosmic_wonder", "adrenaline_epic"],
       "An astronaut fights for survival after debris destroys her shuttle in orbit.",
       ["survival", "immersive", "tension", "rebirth"]),

    # ═══════════════════════════════════════════════════
    # GLORIOUS BRAIN-OFF SPECTACLE
    # ═══════════════════════════════════════════════════
    _m("Pacific Rim", 2013, ["Sci-Fi", "Action"],
       ["spectacle_fun", "adrenaline_epic", "found_family"],
       "Giant robots piloted by mind-linked humans fight colossal alien monsters.",
       ["giant robots", "del Toro", "epic scale", "pure fun"]),

    _m("Independence Day", 1996, ["Sci-Fi", "Action"],
       ["spectacle_fun", "adrenaline_epic"],
       "Humanity fights back when massive alien ships appear over every major city.",
       ["alien invasion", "Will Smith", "90s", "iconic"]),

    _m("Jurassic World", 2015, ["Sci-Fi", "Action", "Adventure"],
       ["spectacle_fun", "adrenaline_epic"],
       "A fully operational dinosaur theme park goes predictably wrong.",
       ["dinosaurs", "theme park", "CGI", "fun"]),

    _m("Kong: Skull Island", 2017, ["Action", "Adventure", "Fantasy"],
       ["spectacle_fun", "adrenaline_epic"],
       "A team of explorers discovers a mythical island ruled by a giant ape.",
       ["giant monster", "70s aesthetic", "fun", "John C. Reilly"]),

    _m("Godzilla: King of the Monsters", 2019, ["Sci-Fi", "Action"],
       ["spectacle_fun", "adrenaline_epic"],
       "Ancient titans rise and humanity must rely on Godzilla to restore balance.",
       ["kaiju", "epic scale", "CGI spectacle", "titans"]),

    _m("Armageddon", 1998, ["Sci-Fi", "Action"],
       ["spectacle_fun", "cathartic_cry"],
       "Oil drillers are sent to destroy an asteroid before it annihilates Earth.",
       ["Bruce Willis", "Aerosmith", "ridiculous", "emotional"]),

    _m("San Andreas", 2015, ["Action", "Thriller"],
       ["spectacle_fun", "adrenaline_epic"],
       "A rescue helicopter pilot navigates the most devastating earthquake in history.",
       ["disaster", "The Rock", "destruction", "family"]),

    _m("Battleship", 2012, ["Action", "Sci-Fi"],
       ["spectacle_fun", "raunchy_fun"],
       "Naval forces battle an alien invasion at sea in a film based on a board game.",
       ["navy", "aliens", "board game movie", "guilty pleasure"]),

    # ═══════════════════════════════════════════════════
    # TV SERIES — Across All Vibes
    # ═══════════════════════════════════════════════════
    _m("Fleabag", 2016, ["Comedy", "Drama"],
       ["authentic_real", "chaos_energy", "cathartic_cry"],
       "A sharp, self-destructive woman navigates grief, family, and desire in London.",
       ["fourth wall", "raw", "feminist", "devastating"], "series"),

    _m("Breaking Bad", 2008, ["Crime", "Drama", "Thriller"],
       ["dark_gritty", "psychological_thriller", "anti_establishment"],
       "A chemistry teacher turned meth kingpin descends into moral oblivion.",
       ["transformation", "tension", "iconic", "Heisenberg"], "series"),

    _m("Stranger Things", 2016, ["Sci-Fi", "Horror", "Drama"],
       ["nostalgic_coming_of_age", "found_family", "adrenaline_epic"],
       "Kids in 1980s Indiana confront supernatural forces from a parallel dimension.",
       ["80s nostalgia", "friendship", "D&D", "Upside Down"], "series"),

    _m("The Office (US)", 2005, ["Comedy"],
       ["warm_comfort", "authentic_real", "raunchy_fun"],
       "The mundane lives of office employees at a Scranton paper company.",
       ["mockumentary", "cringe comedy", "wholesome", "rewatchable"], "series"),

    _m("Black Mirror", 2011, ["Sci-Fi", "Drama", "Thriller"],
       ["mind_bending", "creeping_dread", "cosmic_wonder"],
       "Anthology series exploring technology's dark impact on modern society.",
       ["dystopian", "technology", "anthology", "unsettling"], "series"),

    _m("Euphoria", 2019, ["Drama"],
       ["nostalgic_coming_of_age", "dark_gritty", "surreal_dreamlike"],
       "Teenagers navigate drugs, trauma, identity, and love in raw unflinching detail.",
       ["gen z", "visual", "raw", "Zendaya"], "series"),

    _m("Ted Lasso", 2020, ["Comedy", "Drama", "Sport"],
       ["warm_comfort", "found_family", "underdog_triumph"],
       "An optimistic American football coach takes over a struggling English soccer team.",
       ["wholesome", "kindness", "British", "feel-good"], "series"),

    _m("Mr. Robot", 2015, ["Crime", "Drama", "Thriller"],
       ["anti_establishment", "mind_bending", "late_night_solitude"],
       "A cybersecurity engineer and hacker is recruited to destroy corporate America.",
       ["hacking", "mental illness", "society", "unreliable narrator"], "series"),

    _m("Normal People", 2020, ["Romance", "Drama"],
       ["bittersweet_romance", "authentic_real", "beautiful_ache"],
       "Two Irish teens circle each other through years of intimate, complicated connection.",
       ["intimacy", "class", "communication", "devastating"], "series"),

    _m("The Bear", 2022, ["Comedy", "Drama"],
       ["authentic_real", "chaos_energy", "found_family"],
       "A fine-dining chef returns home to run his dead brother's chaotic sandwich shop.",
       ["kitchen chaos", "grief", "excellence", "intense"], "series"),

    _m("Severance", 2022, ["Sci-Fi", "Drama", "Thriller"],
       ["mind_bending", "creeping_dread", "anti_establishment"],
       "Employees surgically divide their memories between work and personal lives.",
       ["corporate horror", "identity", "mystery", "unsettling"], "series"),

    _m("Dark", 2017, ["Sci-Fi", "Drama", "Thriller"],
       ["mind_bending", "creeping_dread", "cosmic_wonder"],
       "Children's disappearances unravel a time-travel conspiracy spanning generations.",
       ["German", "time travel", "complex", "dark"], "series"),

    _m("Atlanta", 2016, ["Comedy", "Drama"],
       ["quirky_indie", "authentic_real", "surreal_dreamlike"],
       "A Princeton dropout manages his rapper cousin in Atlanta's music scene.",
       ["surreal", "Black experience", "genre-fluid", "Donald Glover"], "series"),

    _m("Arcane", 2021, ["Animation", "Action", "Adventure"],
       ["adrenaline_epic", "found_family", "surreal_dreamlike"],
       "Two sisters clash on opposite sides of a war between utopian and underground cities.",
       ["League of Legends", "stunning animation", "sisterhood", "steampunk"], "series"),

    _m("The Last of Us", 2023, ["Drama", "Action", "Horror"],
       ["cathartic_cry", "found_family", "dark_gritty"],
       "A smuggler escorts a teenage girl across post-apocalyptic America.",
       ["pandemic", "father-daughter", "devastating", "survival"], "series"),

    _m("Succession", 2018, ["Drama"],
       ["psychological_thriller", "dark_gritty", "authentic_real"],
       "The dysfunctional Roy family battles for control of a global media empire.",
       ["power", "family", "sharp writing", "toxic"], "series"),

    _m("Better Call Saul", 2015, ["Crime", "Drama"],
       ["authentic_real", "dark_gritty", "psychological_thriller"],
       "A small-time lawyer's moral descent into becoming a criminal attorney.",
       ["slow burn", "character study", "prequel", "masterful"], "series"),

    _m("Bojack Horseman", 2014, ["Animation", "Comedy", "Drama"],
       ["beautiful_ache", "authentic_real", "chaos_energy"],
       "A washed-up 90s sitcom star (who's a horse) battles depression and self-destruction.",
       ["depression", "Hollywood", "funny-sad", "profound"], "series"),

    _m("The Mandalorian", 2019, ["Sci-Fi", "Action", "Adventure"],
       ["adrenaline_epic", "found_family", "wanderlust"],
       "A lone bounty hunter protects a mysterious alien child across the galaxy.",
       ["Star Wars", "Western", "Baby Yoda", "adventure"], "series"),

    _m("Mindhunter", 2017, ["Crime", "Drama", "Thriller"],
       ["psychological_thriller", "dark_gritty", "authentic_real"],
       "FBI agents pioneer criminal profiling by interviewing imprisoned serial killers.",
       ["serial killers", "Fincher", "psychological", "meticulous"], "series"),

    _m("Chernobyl", 2019, ["Drama", "History", "Thriller"],
       ["dark_gritty", "creeping_dread", "anti_establishment"],
       "The story of the 1986 nuclear disaster and the heroes who contained it.",
       ["true story", "cover-up", "devastating", "radiation"], "series"),

    _m("Peaky Blinders", 2013, ["Crime", "Drama"],
       ["stylish_crime", "dark_gritty", "adrenaline_epic"],
       "A gangster family rises to power in post-WWI Birmingham, England.",
       ["gangster", "period", "stylish", "Cillian Murphy"], "series"),

    _m("Yellowjackets", 2021, ["Drama", "Horror", "Thriller"],
       ["creeping_dread", "psychological_thriller", "found_family"],
       "A girls' soccer team survives a plane crash — what they did to stay alive haunts them.",
       ["survival", "dual timeline", "Lord of the Flies", "dark"], "series"),

    _m("Beef", 2023, ["Comedy", "Drama"],
       ["authentic_real", "chaos_energy", "dark_gritty"],
       "A road rage incident between two strangers spirals into obsessive mutual destruction.",
       ["rage", "Asian American", "escalation", "darkly funny"], "series"),

    _m("Shogun", 2024, ["Drama", "History", "War"],
       ["adrenaline_epic", "dark_gritty", "beautiful_ache"],
       "An English navigator is shipwrecked in feudal Japan amid political power struggles.",
       ["feudal Japan", "epic", "political intrigue", "beautiful"], "series"),

    _m("The OA", 2016, ["Sci-Fi", "Drama", "Fantasy"],
       ["mind_bending", "surreal_dreamlike", "found_family"],
       "A blind woman returns after years missing with sight restored and a mysterious mission.",
       ["movements", "NDE", "dimension jumping", "cult following"], "series"),

    _m("Band of Brothers", 2001, ["Drama", "War", "History"],
       ["cathartic_cry", "found_family", "dark_gritty"],
       "Easy Company's journey from training through the end of WWII in Europe.",
       ["WWII", "brotherhood", "Spielberg", "definitive"], "series"),
]


# ─────────────────────────────────────────────────────────
# MOOD QUIZ — 6 Questions with Weighted Vibe Mapping
# ─────────────────────────────────────────────────────────

QUIZ_QUESTIONS = [
    {
        "question": "Right now, emotionally I feel...",
        "options": [
            ("Restless — I need excitement and energy",
             {"adrenaline_epic": 3, "chaos_energy": 2, "spectacle_fun": 1}),
            ("Lonely or disconnected — I want to feel understood",
             {"late_night_solitude": 3, "beautiful_ache": 2, "authentic_real": 1}),
            ("Happy and cozy — I want to keep the warmth going",
             {"warm_comfort": 3, "found_family": 2, "musical_euphoria": 1}),
            ("Frustrated or angry — at the world, at life, at everything",
             {"anti_establishment": 3, "dark_gritty": 2, "adrenaline_epic": 1}),
            ("Numb — I want to feel SOMETHING, anything",
             {"cathartic_cry": 3, "bittersweet_romance": 2, "beautiful_ache": 1}),
            ("Curious and cerebral — I want my brain engaged",
             {"mind_bending": 3, "cosmic_wonder": 2, "psychological_thriller": 1}),
            ("Goofy and carefree — zero seriousness please",
             {"raunchy_fun": 3, "chaos_energy": 2, "teen_nostalgia": 1}),
        ]
    },
    {
        "question": "I want a movie/show that feels...",
        "options": [
            ("Like a warm blanket — safe, comforting, predictable in the best way",
             {"warm_comfort": 3, "found_family": 2}),
            ("Like a punch in the gut — raw, intense, no safety net",
             {"dark_gritty": 3, "authentic_real": 2}),
            ("Like a fever dream — strange, beautiful, otherworldly",
             {"surreal_dreamlike": 3, "chaos_energy": 2}),
            ("Like hanging out with real people — authentic and grounded",
             {"authentic_real": 3, "nostalgic_coming_of_age": 2}),
            ("Like a puzzle I need to solve — complex and layered",
             {"mind_bending": 3, "psychological_thriller": 2}),
            ("Like a rollercoaster — thrilling, fast, exhilarating",
             {"adrenaline_epic": 3, "spectacle_fun": 2}),
        ]
    },
    {
        "question": "After watching, I want to feel...",
        "options": [
            ("Inspired and fired up — like I can take on the world",
             {"underdog_triumph": 3, "adrenaline_epic": 2, "musical_euphoria": 1}),
            ("Emotionally cleansed — like I had a good cry and feel lighter",
             {"cathartic_cry": 3, "bittersweet_romance": 2}),
            ("Mind-blown — thinking about it for days",
             {"mind_bending": 3, "cosmic_wonder": 2, "psychological_thriller": 1}),
            ("Warm and content — smiling and at peace",
             {"warm_comfort": 3, "found_family": 2, "quirky_indie": 1}),
            ("Unsettled — in a good, thought-provoking way",
             {"creeping_dread": 3, "dark_gritty": 2, "anti_establishment": 1}),
            ("Nothing — just entertained. Don't want to think.",
             {"spectacle_fun": 3, "raunchy_fun": 2}),
        ]
    },
    {
        "question": "Pick the setting that calls to you right now:",
        "options": [
            ("Neon-lit city at night — rain on windows, empty streets",
             {"late_night_solitude": 3, "dark_gritty": 2, "stylish_crime": 1}),
            ("Sunlit countryside or coast — warmth and open space",
             {"wanderlust": 3, "warm_comfort": 2, "nostalgic_coming_of_age": 1}),
            ("Someone's messy apartment — real life, real conversations",
             {"authentic_real": 3, "quirky_indie": 2}),
            ("An alien world or impossible landscape",
             {"cosmic_wonder": 3, "surreal_dreamlike": 2, "adrenaline_epic": 1}),
            ("A high school or college campus",
             {"teen_nostalgia": 3, "nostalgic_coming_of_age": 2, "raunchy_fun": 1}),
            ("Underground hideout or rebel base",
             {"anti_establishment": 3, "adrenaline_epic": 2}),
        ]
    },
    {
        "question": "Pick a word:",
        "options": [
            ("Escape", {"wanderlust": 2, "adrenaline_epic": 2, "surreal_dreamlike": 2}),
            ("Reflect", {"beautiful_ache": 2, "authentic_real": 2, "late_night_solitude": 2}),
            ("Laugh", {"raunchy_fun": 2, "chaos_energy": 2, "quirky_indie": 2}),
            ("Cry", {"cathartic_cry": 3, "bittersweet_romance": 2}),
            ("Think", {"mind_bending": 2, "cosmic_wonder": 2, "psychological_thriller": 2}),
            ("Fight", {"underdog_triumph": 2, "anti_establishment": 2, "adrenaline_epic": 2}),
            ("Love", {"bittersweet_romance": 2, "warm_comfort": 2, "found_family": 2}),
            ("Chill", {"warm_comfort": 2, "spectacle_fun": 2, "raunchy_fun": 1}),
        ]
    },
    {
        "question": "How much emotional risk are you willing to take?",
        "options": [
            ("None — protect me at all costs. Happy endings only.",
             {"warm_comfort": 3, "spectacle_fun": 2, "underdog_triumph": 1}),
            ("A little — bittersweet is okay, just don't destroy me",
             {"bittersweet_romance": 2, "nostalgic_coming_of_age": 2,
              "quirky_indie": 1}),
            ("Bring it on — I want to FEEL things deeply",
             {"cathartic_cry": 3, "beautiful_ache": 2, "dark_gritty": 1}),
            ("Wreck me — I want to stare at the ceiling afterward",
             {"creeping_dread": 2, "beautiful_ache": 2,
              "bittersweet_romance": 2, "dark_gritty": 2}),
        ]
    },
]


# ─────────────────────────────────────────────────────────
# HELPER — Get all unique genres and vibe IDs
# ─────────────────────────────────────────────────────────

def get_all_genres():
    genres = set()
    for m in MOVIES:
        genres.update(m["genres"])
    return sorted(genres)

def get_vibe_ids():
    return list(VIBES.keys())

def get_movies_by_vibe(vibe_id):
    return [m for m in MOVIES if vibe_id in m["vibes"]]

def get_movies_by_title(title):
    title_lower = title.lower()
    return [m for m in MOVIES if title_lower in m["title"].lower()]