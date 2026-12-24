import sys; sys.path.insert(0,"/home/claude/site/i18n")
import html, json, os
E=html.escape
# slug, title, role, client, year, size, cats, context, [fit], [label]
P=[
('mumbi', 'MUMBI', 'Director of animation &amp; VFX', 'Wangechi Mutu · Venice Biennale', '2026', 'wide', 'anim', ''),
('african-giant', 'African Giant', 'Illustration &amp; graphic design', 'Burna Boy · Atlantic Records', '2019', 'small', 'design', "Designed with Sajjad Musa: single release artwork, tour poster, CD case and booklet for Burna Boy's African Giant."),
('AWARD', 'Grammy-nominated album', 'Album art · African Giant · Burna Boy', '', '', 'small', ''),
('atiim', 'Atiim Boykin for Portland', 'Campaign design / 3D', 'Portland City Council', '2024 · 2026', 'small', 'design motion', "Full campaign identity for Atiim Boykin's City Council run: website, lawn signs, leaflets, social posts and reels, a newspaper ad and a 3D logo."),
('seed-people', 'Seed People', 'Visual language / Animation / Edit', 'Brotherhood of Elders Network · docuseries pilot', '2026', 'wide', 'anim edit', ''),
('betatron', 'Betatron', 'Visual direction / Motion', 'Betatron Venture Group', '2026', 'small', 'design motion', '', '', 'Style frame'),
('ignabu', 'IGNABU', 'Album art, motion, 3D', 'IGNABU', '2016 · 2026', 'small', 'design anim', 'Album art, show promos, music-driven 3D animation and a clothing-line logo for the musician Cinque Kemp.'),
('othello', 'Othello', 'Insignia design', 'Classical Theatre of Harlem', '2026', 'small', 'design', '', '', 'Digital rendering'),
('canopi', 'Canopi by INDI', 'Creative director', 'INDI', '2025 · 2026', 'large', 'design motion', 'Creative direction for INDI, an Indigenous-owned brand: packaging labels, promotional graphics and social-first motion.'),
('mundo-feliz', 'Mundo Feliz', 'Logo animation', 'Mundo Feliz', '2025', 'small', 'anim', 'A set of logo reveals for Mundo Feliz, the line-drawn face drawing itself on.'),
('netflix', 'Netflix', 'Video editor', 'Netflix · internal town hall', '2024', 'small', 'edit', ''),
('praise-this', "Praise This + Pa'lante", 'Video editor', 'Worthi · Peacock + HBO', '2023', 'small', 'edit', "Vertical social edits for Peacock's Praise This and HBO's Pa'lante."),
('ff-skoll-quilt', 'Digital quilt', 'Graphic design', 'For Freedoms x Skoll World Forum', '2024', 'medium', 'design art', ''),
('flex', 'FLEX', 'Graphic design', 'Lincoln Center Theater', '2023', 'medium', 'design', "Graphic design for Candrice Jones' play FLEX, directed by Lileana Blain-Cruz: the Lady Train logo, a retro logo and the team's basketball uniforms, through to fabrication files."),
('lot-bo', 'Lot Bó', 'Director / Animation', 'Jonathan Michel', '2023', 'large', 'motion anim', "Designed, animated and rendered a bilingual Haitian Creole and English lyric video for Jonathan Michel's composition, with vocals by Melanie Charles."),
('e-bom-sonhar', 'É Bom Sonhar', 'Single art, hand drawn', 'Roberto Menescal', '2023', 'small', 'design', 'Hand-drawn single art for Roberto Menescal.'),
('in-your-dreams-kid', 'In Your Dreams, Kid', 'Video editor / GFX', 'The Roots · Universal Music Group', '2021', 'small', 'edit motion', 'Finalized the cut and designed and animated graphics throughout the music video and short film.'),
('AWARD', 'Emmy-nominated film', 'Flight/Risk · final-hour VFX + closing montage', '', '', 'small', ''),
('act-so', 'NAACP ACT-SO', 'Video editor / GFX', 'NAACP', '2020', 'small', 'edit motion', "Editing and motion graphics for the NAACP's ACT-SO program."),
('destiny-manifest', 'Destiny Manifest', 'Design / Animation / Edit', 'Atiim Boykin Chenzira · Kennedy Center', '2020', 'medium', 'anim design edit', "Seven videos for a visual album, presented in The Kennedy Center's Arts Across America livestream."),
('pivot', 'PIVOT', 'Design / Animation', 'Vox Media', '2020', 'medium', 'design motion', 'Storyboards, animation and rendering for the PIVOT podcast intro, plus sound cards and graphics for the video podcast.'),
('my-cave-call', 'My Cave Call', 'Concept art / VFX animation', 'Wangechi Mutu · Legion of Honor', '2020', 'wide', 'anim', "Designed and animated the effects for Wangechi Mutu's short film: an arm transforming into a bull horn, flies, dragonflies, butterflies, moths, plants and smoke. Premiered in her exhibition I Am Speaking, Are You Listening? at the Legion of Honor, San Francisco."),
('weapons-of-mass-distraction', 'Weapons of Mass Distraction', 'Artist', 'For Freedoms · Awakening · Boston', '2020', 'wide', 'art motion', "For Freedoms' 2020 Awakening campaign, on a billboard that could move. The subject was the smartphone: big tech, the attention economy, surveillance capitalism.", 'fit'),
('missy', 'Missy Elliott tribute', 'Style frames / Title animation', 'MTV · VMAs', '2019', 'small', 'motion design', 'Graphics for the 2019 MTV VMAs tribute to Missy Elliott, the Video Vanguard honoree.'),
('the-franchise', 'The Franchise', 'Storyboards / Animation', 'Vee Bravo · Follow the Money', '2019', 'small', 'anim', 'Storyboards and animation for the sizzle reel of the docuseries The Franchise: Follow the Money. Hand-drawn elements animated in After Effects, 8 shots plus lower thirds.'),
('union-of-the-senses', 'ONE: Union of the Senses', 'Assistant editor / Title animation', 'José Parlá · BAM', '2016', 'small', 'edit anim', 'Film by José Parlá, premiered at the Brooklyn Academy of Music with a live orchestra.'),
('end-of-eating-everything', 'The End of Eating Everything', 'VFX artist', 'Wangechi Mutu · Sundance 2014', '2013', 'large', 'anim', 'An 8-minute short film by Wangechi Mutu, made with one other animator and compositor. Selected for Sundance Film Festival 2014, exhibited at the Nasher Museum of Art at Duke University and the Brooklyn Museum.'),
('AWARD', 'Sundance selection', 'The End of Eating Everything · 2014', '', '', 'small', ''),
]
A=[('2023', 'Didier masterclass', 'Motion graphics', 'didier'), ('2023', 'Snarky Elephant Productions', 'Logo animation', 'snarky-elephant'), ('2022', 'Copwatch Media', 'Motion graphics · community journalism', 'copwatch'), ('2022', 'ALL IN Festival', 'Festival graphics · Indianapolis', 'all-in'), ('2021', 'Flight/Risk', 'VFX + graphics · Amazon Studios · Emmy-nominated film', 'flight-risk'), ('2021', 'SUNY Downstate', 'Design + animation', 'cuny'), ('2020', 'US Census 2020 PSA', 'Design + animation · PCAM', ''), ('2020', 'Frozen', 'Motion graphics / Edit · I Self Devine x José Parlá', 'frozen'), ('2020', 'Flyscapes', 'Album art · J. Phoenix', 'flyscapes'), ('2020', 'NO ICE', '3D / AR · STOP 1', 'no-ice'), ('2020', 'Velvet', '3D loop + FX · Louis York', 'velvet'), ('2020', 'VMAs x Post-it', 'Motion graphics + edit · MTV', ''), ('2019', 'BET Hip Hop Awards', 'Red carpet graphics · BET', ''), ('2017', 'Future People', 'Animator / Editor · Derrick Adams', ''), ('2017', 'Roots', '96-page art book · José Parlá · Damiani', 'roots'), ('2015', 'The End of Carrying All', 'Art director · Wangechi Mutu · Venice Biennale', ''), ('2014', 'NGUVA', 'Animator / Editor · Wangechi Mutu', ''), ('2013', 'Power 20', 'App design + animation · 500,000+ downloads', '')]
Q=[("This is amazing! ...Thank you Joaquin.","Questlove","The Roots"),("...always transforms our crude ideas into stunning pieces - gems that we could never have imagined beforehand.","Shira Lee Katz","VP, Head of Content Strategy, Coursera"),("The term Motion Graphics designer does not fully describe what Joaquin Jutt does. He is a passionate artist, inspired designer and dedicated producer of compelling visuals.","Nicole Atkinson Roach","Director, LinkedIn Media Productions"),("I'd welcome him back anytime.","Tom Kennedy","Head of Production, California Academy of Sciences")]

POS={"canopi":' style="object-position:50% 7%"'}
AP={
"teoca":dict(title="The End of Carrying All",role="Art director",client="Wangechi Mutu · Venice Biennale",year="2015",shape="campaign",nohero=True,
 summary="A three-screen animated film by Wangechi Mutu for the 56th Venice Biennale in 2015, a sequel to The End of Eating Everything. A woman gathers more with every step until the weight engulfs her and she erupts like lava, a warning about unchecked consumption.",
 roletext="Art director, working under Wangechi Mutu as director.",
 gallery=[["vimeo:130380193","One-minute preview","wide"],["vimeo:130380192","Breakdown","wide"]],
 credits=[["Director","Wangechi Mutu"],["Art director","Joaquín Esteban Jutt"]]),
"future-people":dict(title="Future People",role="Animator / Editor",client="Derrick Adams",year="2017",shape="campaign",nohero=True,
 summary="Animation and editing for Future People, Derrick Adams' solo exhibition at Stony Island Arts Bank in Chicago, later shown at MCA Denver. A DJ platform built like a starship bridge faced a looping projection of objects drifting through a galaxy, with scrolling words from Black visionaries such as Desmond Tutu and Mae Jemison.",
 gallery=[["vimeo:245791840","The galaxy projection","wide"],["vimeo:249466901","The bridge, in the gallery","wide"]],
 credits=[["Artist","Derrick Adams"],["Animation and edit","Joaquín Esteban Jutt"]]),
"flight-risk":dict(title="Flight/Risk",role="VFX + graphics",client="Amazon Studios",year="2021",shape="campaign",nohero=True,
 summary="Flight/Risk, the Amazon Studios documentary about the two Boeing 737 MAX crashes, later nominated for an Emmy. I was brought in for the final hour of post-production, a small role with a lot riding on it.",
 roletext="Closed out key VFX shots, composited footage onto TV screens, designed audio graphics and captions, tested animated graphic ideas for the ending, and built the closing video and text montage, the film's dedication to the 346 lives lost.",
 gallery=[["closing.mp4","The closing montage, dedicated to the 346 lives lost","wide"]],
 credits=[["Studio","Amazon Studios"],["VFX, motion graphics and compositing","Joaquín Esteban Jutt"]]),
"census-psa":dict(title="US Census 2020 PSA",role="Design + animation",client="PCAM",year="2020",shape="campaign",nohero=True,
 summary="A public service spot encouraging people to fill out the 2020 US Census, designed and animated in Photoshop and After Effects.",
 gallery=[["vimeo:396333768","The PSA","wide"]],
 credits=[["Design and animation","Joaquín Esteban Jutt"]]),
}
AP_BY_TITLE={v["title"]:k for k,v in AP.items()}

X={
"in-your-dreams-kid":dict(shape="flagship", ctx="", heroimg="g-tubman.jpg", herowide=True, still=False,
 summary="The Roots' In Your Dreams, Kid, a music video and short film directed by Wildcat Ebony Brown, released through Universal Music Group.",
 roletext="Senior video editor and graphics. I finalized the cut, then designed and animated the graphics that run through the whole film.",
 craft="The graphics pull from protest ephemera, like a 1963 Freedom Parade ticket and buttons, alongside hand-lettered titles and bold retro type, built to sit inside the footage rather than on top of it.",
 gallery=[["g-gfx-reel.mp4","GFX breakdown","wide sm"],["g-tribe.jpg","Still","half"],["g-fisheye.jpg","Still","half"],["g-silent.jpg","Still","half"],["still2.jpg","Still","half"]],
 outcome=["\u201cThis is amazing! ...Thank you Joaquin.\u201d Questlove, The Roots"],
 credits=[["Artist","The Roots"],["Label","Universal Music Group"],["Director","Wildcat Ebony Brown"],["Senior video editor and GFX","Joaquín Esteban Jutt"]]),
"lot-bo":dict(shape="flagship", ctx="", still=False,
 summary="A lyric video for Lot Bó, Jonathan Michel's composition sung by Melanie Charles, with the Haitian Creole lyrics and their English translation set inside a living cosmos.",
 roletext="Director and animator. I designed, animated and rendered every frame of the 3:36 video.",
 gallery=[["g-70.jpg","Still","half"],["g-100.jpg","Still","half"],["g-130.jpg","Still","third"],["g-175.jpg","Still","third"],["cover.jpg","Still","third"]],
 credits=[["Composer","Jonathan Michel"],["Vocals","Melanie Charles"],["Direction and animation","Joaquín Esteban Jutt"]]),
"pivot":dict(shape="campaign", ctx="", still=False,
 summary="The intro and video-podcast graphics for PIVOT, Vox Media's podcast with Kara Swisher and Scott Galloway.",
 roletext="Designer and animator. Storyboards, animation and rendering for the show's intro, plus sound cards and graphics for the video podcast, including the Listener Mail segment.",
 gallery=[["vimeo:396211926","Listener Mail graphics","wide"],["cover.jpg","Intro","half"],["still2.jpg","Intro","half"]],
 credits=[["Client","Vox Media"],["Design and animation","Joaquín Esteban Jutt"]]),
"the-franchise":dict(shape="campaign", ctx="", still=False,
 summary="Storyboards and animation for the sizzle reel of The Franchise: Follow the Money, a docuseries from Vee Bravo.",
 roletext="Storyboard artist and animator. Eight shots plus lower thirds and the title animation.",
 craft="Hand-drawn elements, scanned and animated in After Effects, so the numbers and maps feel drawn by a person rather than generated.",
 gallery=[["vimeo:352845711","Title animation","wide"],["cover.jpg","Still","half"],["still2.jpg","Still","half"]],
 credits=[["Creator","Vee Bravo"],["Storyboards and animation","Joaquín Esteban Jutt"]]),
"destiny-manifest":dict(shape="institution", ctx="", still=False,
 summary="A visual album of poems by Atiim Boykin Chenzira, made to represent Maine in The Kennedy Center's Arts Across America, its program uplifting artists from communities across the country.",
 spec=[["Artist","Atiim Boykin Chenzira"],["Presented by","The Kennedy Center, Arts Across America"]],
 roletext="Designer, animator and editor across all seven videos, turning Atiim's poems into a visual album.",
 craft="The project began with the killing of George Floyd on May 25, 2020, which moved Atiim to write two poems, Too Two and The Sky Has Fallen, first published on Instagram that June. That August, Indigo Arts Alliance co-founder Marcia Minter invited him to represent Maine in Arts Across America. The work also carries a land acknowledgment of Wabanaki territory.",
 gallery=[["youtube:xu25nmwee8g","Destiny Manifest","wide"],["cover.jpg","Still","half"],["still2.jpg","Still","half"]],
 credits=[["Poet and artist","Atiim Boykin Chenzira"],["Invited by","Marcia Minter, Indigo Arts Alliance"],["Presented by","The Kennedy Center, Arts Across America"],["Design, animation and edit","Joaquín Esteban Jutt"]],
 next="atiim"),
"end-of-eating-everything":dict(shape="award", ctx="", still=False,
 summary="Wangechi Mutu's first animated film, an 8-minute video featuring Santigold as a flying, planet-like creature, commissioned by the Nasher Museum of Art at Duke University for Wangechi Mutu: A Fantastic Journey.",
 roletext="VFX artist, one of a two-person animation and compositing team.",
 outcome=["Selected for the Sundance Film Festival, 2014","Shown at the Nasher Museum of Art, the Brooklyn Museum and the Block Museum, among others"],
 gallery=[["cover.jpg","Still","half"],["still2.jpg","Still","half"]],
 credits=[["Artist","Wangechi Mutu"],["Featuring","Santigold"],["Commissioned by","Nasher Museum of Art at Duke University"],["VFX","Joaquín Esteban Jutt"]]),
"missy":dict(shape="flagship", ctx="",
 summary="Shots for MTV's tribute video to Missy Elliott at the 2019 Video Music Awards, the night she received the Michael Jackson Video Vanguard Award. The tribute features Justin Timberlake, Lizzo, Timbaland and others.",
 roletext="I designed and animated a few of the tribute's shots, and composited Lil' Kim into a provided background plate.",
 still=False, heroimg="g-hat.jpg", herowide=True,
 gallery=[["youtube:pjDz-B-m0Vw","The tribute","wide"],["loop.mp4","Tribute graphics, in motion","wide sm"]],
 outcome=["Aired on the 2019 MTV Video Music Awards, Prudential Center, Newark"],
 credits=[["Network","MTV"],["Honoree","Missy Elliott"],["Design, animation and compositing","Joaquín Esteban Jutt"]]),
"flex":dict(shape="institution",
 summary="Team identity and basketball uniforms for FLEX, Candrice Jones' play about the Lady Train, a girls' high school basketball team in 1990s Arkansas, in its New York premiere at Lincoln Center Theater.",
 spec=[["Client","Lincoln Center Theater"],["Director","Lileana Blain-Cruz"]],
 ctx="FLEX ran at Lincoln Center Theater's Mitzi E. Newhouse Theater from June 23 to August 20, 2023, opening July 20. The audience sat courtside around Matt Saunders' gym set.",
 roletext="Costume designer Mika Eubanks hired me and directed the work. I designed the Lady Train team logo, a retro logo and the graphics on the team's basketball uniforms, then took them through to fabrication files.",
 craft="It started on paper, crossing a locomotive with a basketball. The team logo borrows the slant and stars of 1990s sportswear, the retro Plainnole mark looks like a well-worn gym shirt, and the home and away kits carry both down to the shorts.",
 nohero=False, heroimg="g-stage.jpg", still=False,
 gallery=[["g-uniforms.jpg","Home and away uniforms, final design","wide"],["g-sketch-train.jpg","First sketches, train meets basketball","third"],["g-sketch-ball.jpg","Sketch, with notes","third"],["g-sketch-kit.jpg","Uniform sketch","third"],["g-logo.jpg","Lady Train, team logo","third"],["g-lt.jpg","LT, short mark for the shorts","third"],["g-retro.jpg","Plainnole Lady Train, retro logo","third"],["g-promo.mp4","Social promo, in motion","third"],["g-promo-card.jpg","Social promo, title card","third"],["still2.jpg","Social promo, Ball as one","third"],["g-cocktail.jpg","Opening night, The Lady Train cocktail card","half"],["g-designers.jpg","Opening night, the designers' table","half"]],
 outcome=["New York premiere, Lincoln Center Theater, summer 2023","Uniforms worn on stage by the cast","Four-star review, New York Theatre Guide"],
 credits=[["Playwright","Candrice Jones"],["Director","Lileana Blain-Cruz"],["Costume design","Mika Eubanks"],["Set design","Matt Saunders"],["Graphic design","Joaquín Esteban Jutt"]]),
"ff-skoll-quilt":dict(shape="institution",
 summary="A digital quilt of 54 portraits for For Freedoms at the Skoll World Forum in 2024. Each guest finished the thought: freedom to, freedom for, freedom from.",
 spec=[["Client","For Freedoms"],["Event","Skoll World Forum, 2024"],["Format","54 portrait tiles, one quilt"]],
 roletext="Graphic designer. I edited and toned the portraits, set each guest's words, name and city, and stitched the tiles into one quilt.",
 craft="Every portrait works on its own as a post. Together, the colors move from pink to violet, so 54 people read as one piece of cloth.",
 nohero=False, still=False,
 gallery=[["g-quilt.jpg","The full quilt, 54 portraits","wide"]],
 credits=[["Client","For Freedoms"],["Event","Skoll World Forum"],["Graphic design","Joaquín Esteban Jutt"]]),
"e-bom-sonhar":dict(shape="campaign", ctx="", nohero=True,
 summary="Hand-drawn single art for É Bom Sonhar, by Roberto Menescal with Wesley Amorim, Luiz Simas and Nova, released in 2023.",
 roletext="Illustrator and designer. I drew the band portraits by hand, then laid out the type for the single release.",
 still=False,
 gallery=[["cover.jpg","Single art","half"],["still2.jpg","Line drawing, Roberto Menescal","half"]],
 links=[["Watch the music video","https://www.youtube.com/watch?v=GrTkTJiKVFE"]],
 credits=[["Artist","Roberto Menescal"],["With","Wesley Amorim, Luiz Simas, Nova"],["Illustration and design","Joaquín Esteban Jutt"]]),
"praise-this":dict(shape="campaign", ctx="", nohero=True,
 summary="Social-first vertical edits for two streaming releases, Peacock's Praise This and HBO's Pa'lante, made at Worthi.",
 roletext="Video editor. I cut short vertical videos for YouTube Shorts and social: pulling the strongest moments, timing captions and type to the beat, and keeping each one on brand for the network.",
 still=False,
 gallery=[["g-reel.mp4","Worthi reel, Praise This and Pa'lante","third"],["g-palante.jpg","Pa'lante, HBO","third"],["g-video.jpg","Short-form edit, type over talent","third"]],
 credits=[["Studio","Worthi"],["Networks","Peacock, HBO"],["Video editor","Joaquín Esteban Jutt"]]),
"act-so":dict(shape="campaign", ctx="",
 summary="The 2020 recap for ACT-SO, the NAACP's yearlong achievement program for Black high school students, with 32 competitions across STEM, the humanities, business and the arts.",
 roletext="Video editor and motion designer. I cut the piece and designed and animated the graphics.",
 still=False,
 gallery=[["vimeo:450170157","ACT-SO 2020 recap","wide"],["cover.jpg","Title card","half"],["still2.jpg","Categories card","half"]],
 credits=[["Client","NAACP"],["Edit and motion graphics","Joaquín Esteban Jutt"]]),
"union-of-the-senses":dict(shape="institution", heroimg="cover.jpg",
 still=False,
 gallery=[["g-signature.mp4","Title animation, José Parlá's signature drawn across the skyline","half"],["still2.jpg","Still","half"]]),
"ignabu":dict(shape="flagship",
 summary="Ten years of work with IGNABU, the musician Cinque Kemp: album art, show promos, music-driven 3D animation and the logo for his clothing line, onevessel.",
 ctx="IGNABU is Cinque Kemp, a musician who also tours as Macklemore's drummer. We've worked together since 2016, when I designed the art for his solo album Semenarche.",
 roletext="Designer and animator. Album art for Semenarche, cover and hand-built lettering for The Lost Tapes, motion promos for his shows, 3D pieces cut to his tracks, and the onevessel mark and tank top.",
 craft="The 3D pieces are procedural, driven by the music, built in Blender and finished in After Effects, where the HUD and FX layers go on. Kissssssss sends a Honda CM400A through a purple wormhole, a nod to the Star Gate sequence in 2001.",
 gallery=[["g-semenarche.jpg","Semenarche, album art, 2016","third"],["g-lost-tapes.jpg","The Lost Tapes, cover","third"],["g-tlt-letters.jpg","The Lost Tapes, lettering","third"],["g-tlt-gold.jpg","Wordmark, gold","half"],["g-tlt-chrome.jpg","Wordmark, chrome","half"],["g-nublu.mp4","Show promo, Nublu","third"],["g-vinyl.mp4","Show promo, IGNABU Selects Vinyl","third"],["g-kiss.mp4","Kissssssss, 3D","third"],["g-biohemoth.mp4","Stainless Biohemoth, 3D with HUD","wide"],["g-vision.mp4","Vision, 3D","wide"],["g-ov-tank.jpg","onevessel tank top, mockup","third"],["g-ov-circle.jpg","onevessel logo","third"],["g-ov-collage.jpg","onevessel, collage","third"],["g-ov-icons.jpg","onevessel, logo and icon studies","half"],["g-ov-back.jpg","onevessel, back print","half"]],
 credits=[["Artist","IGNABU (Cinque Kemp)"],["The Lost Tapes","Melanie Charles × IGNABU × Paul Wilson Bae"],["Design and animation","Joaquín Esteban Jutt"]]),
"mundo-feliz":dict(shape="campaign",
 summary="Logo animation for Mundo Feliz. The line-drawn face draws itself on, hair, smile, then the wordmark.",
 ctx="",
 roletext="Animator. I built a set of reveals, five to eight seconds each, so the client could pick the one that fit.",
 gallery=[["g-anim4.mp4","Reveal, v4","wide"],["g-anim3.mp4","Reveal, v3","half"],["g-anim5.mp4","Reveal, v5","half"],["g-logo.jpg","Final mark","half"],["g-mj.mp4","Concept art, motion study","half"]],
 credits=[["Client","Mundo Feliz"],["Animation","Joaquín Esteban Jutt"]]),
"canopi":dict(shape="campaign",
 summary="Canopi, a botanical THC elixir from INDI, an Indigenous-owned company in New York.",
 spec=[["Client","INDI"]],
 ctx="",
 roletext="Creative director across two stints with INDI. I developed the product labels for print, posters and pop-up signage, event and convention graphics, branded clothing, social and website graphics, animated videos for social and for vendors' menus, and the drink recipe book. The second stint added the retail display box and new posters.",
 craft="Designed in Photoshop and animated in After Effects, with Canva for the recipe book and some of the menu videos.",
 nohero=True, still=False,
 gallery=[["g-poster-wheat.jpg","Wheatpaste poster","third"],["g-poster-2026.jpg","Poster, 2026","third"],["g-whos.jpg","Who's it for?","third"],["g-product.mp4","Product video","wide"],["g-label.jpg","Label, flat","half"],["g-display.jpg","Retail display, dieline","half"],["g-recipe-mule.jpg","Recipe card, Metro Mule","third"],["g-recipe-mojito.jpg","Recipe card, Mojito","third"],["g-schedule.jpg","Social, tasting schedule","third"]],
 credits=[["Client","INDI"],["Creative director","Joaquín Esteban Jutt"]]),
"othello":dict(shape="campaign",
 summary="An insignia for the Classical Theatre of Harlem's 2026 Uptown Shakespeare in the Park production of Othello, directed by Carl Cofield.",
 spec=[["Client","The Classical Theatre of Harlem"],["Director","Carl Cofield"],["Costume designer","Mika H. Eubanks"],["Applications","Military pin, patch, flag, projection"]],
 ctx="",
 roletext="Costume designer Mika H. Eubanks brought me on, with the initial sketch and the overall direction. From there I designed the production's insignia, a modern heraldic take on Venice's winged Lion of St. Mark, built to work as a military pin and patch on the costumes, as a flag, and as a projection on stage.",
 craft="Mika's starting point was the Venetian war flag. For this near-future, politically charged Othello, the lion stands on an atomic bomb, under an Art Deco halo. On the flag, the open book carries a Latin translation of the \"Ezekiel 25:17\" speech from Pulp Fiction, a version of which Pete Hegseth read at a Pentagon prayer service in April 2026. Generated in Higgsfield, then composited and finished in Photoshop through rounds of feedback.",
 heroimg="g-pin.jpg", still=False,
 gallery=[["g-live.mp4","Live, July 27, 2026: the insignia projected on stage","third"],["g-physical.jpg","The pin, fabricated","third"],["g-patch-red.jpg","Patch","third"],["g-flag-blue.jpg","Flag","half"],["g-flag-red.jpg","Flag, red field","half"],["g-patch-gray.jpg","Patch, gray field","third"],["g-explore-gold.jpg","Exploration, gold","third"],["g-explore-silver.jpg","Exploration, silver","third"]],
 outcome=["Uptown Shakespeare in the Park, Richard Rodgers Amphitheater, Marcus Garvey Park, Harlem, July 2026","Reviewed by The Wall Street Journal, TheaterMania and New York Stage Review"],
 credits=[["Presented by","The Classical Theatre of Harlem"],["Director","Carl Cofield"],["Costume design, initial sketch + direction","Mika H. Eubanks"],["Insignia design","Joaquín Esteban Jutt"]]),
"weapons-of-mass-distraction":dict(shape="institution",
 spec=[["Campaign","For Freedoms, 2020 Awakening"],["Format","Animated digital billboard"]],
 still=False,
 gallery=[["cover.jpg","Listen Up!, Boston","wide"],["g-speak.jpg","Speak Up!","half"],["g-wake.jpg","Wake Up!","half"],["g-anim.mp4","Billboard animation, no type","wide"],["g-alt.jpg","Alternate colorway","half"],["g-nyt.jpg","The New York Times, Arts, January 9, 2025: a critic's notebook on the For Freedoms billboard program (pictured: Eric Gottesman's billboard)","half"]],
 outcome=["Ran on a digital billboard in Boston for For Freedoms' 2020 Awakening campaign","For Freedoms' billboard program covered in The New York Times Arts section, January 9, 2025"],
 credits=[["Artist","Joaquín Esteban Jutt"],["Commissioned by","For Freedoms"]]),
"seed-people":dict(shape="flagship",
 summary="A 30-second 4K intro for Seed People, a docuseries pilot from the Brotherhood of Elders Network in Oakland, directed by Cheo Taylor.",
 spec=[["Client","Brotherhood of Elders Network"],["Director","Cheo Taylor"],["Format","30-second intro, 4K"]],
 ctx="",
 roletext="Cheo brought the storyboards. I designed the visual language and motif, then animated and edited the intro in After Effects, with AI-assisted plates to hit a short timeline.",
 craft="Torn-paper collage over real Oakland: elders walking Lake Merritt as painted cutouts in hard sunset light, closing on a drone shot of the lake for the title.",
 gallery=[["g-montage.mp4","Intro, collage montage","wide"],["g-collage.jpg","Style frame","wide"],["g-walking.jpg","Walking sequence","half"],["g-planting.jpg","Elders planting","half"],["g-lake.jpg","Transition design: Lake Merritt traced","third"],["g-africa.jpg","Transition design: the lake becomes Africa","third"],["g-cosmos.jpg","Transition design: into the stars","third"],["g-style-5.jpg","Style exploration","third"],["g-style-12.jpg","Style exploration","third"],["g-style-19.jpg","Style exploration","third"],["g-title.jpg","Title card","wide"]],
 outcome=["Oakland International Film Festival"],
 credits=[["Presented by","The Brotherhood of Elders Network"],["Director","Cheo Taylor"],["Visual language, animation + edit","Joaquín Esteban Jutt"]]),
"betatron":dict(shape="flagship",
 summary="Visual direction for an Asia-focused VC fund moving into video podcasting, plus two glossary shorts for LinkedIn.",
 spec=[["Client","Betatron Venture Group"],["Format","Visual direction deck, storyboards, 4:5 shorts"]],
 ctx="",
 roletext="Visual direction deck, two motion styles, storyboards, and two glossary shorts edited with graphics and captions: Singapore Washing and VC Licensing.",
 craft="The brief was institutional, closer to banking than startup, in black, white and purple. The Filing keeps the speaker on screen while hairline graphics annotate around him. The Blackout cuts to full-frame graphic takeovers.",
 heroimg="g-deck-4.jpg", herowide=True,
 gallery=[["g-filing.mp4","The Filing, Singapore Washing","half"],["g-blackout.mp4","The Blackout, VC Licensing","half"],["g-deck-6.jpg","Visual direction: lower thirds and transitions","half"],["g-deck-7.jpg","Visual direction: one system across the content plan","half"],["g-statement.jpg","Full-frame statement","third"],["g-two-screens.jpg","Two screens diagram","third"],["g-map.jpg","Regulator map","third"],["g-board-sw.jpg","Storyboard, Singapore Washing","half"],["g-board-vc.jpg","Storyboard, VC Licensing","half"]],
 credits=[["Client","Betatron Venture Group"],["Visual direction + motion","Joaquín Esteban Jutt"]]),
"atiim":dict(shape="campaign",
 summary="Two City Council campaigns for Atiim Boykin in Portland, Maine: District 2 in 2024, At-Large in 2026.",
 spec=[["Client","Atiim Boykin for Portland City Council"],["Campaigns","2024 District 2 · 2026 At-Large"]],
 ctx="",
 roletext="Full campaign design: the identity and 3D logo, lawn signs, door hangers, mailers, a newspaper half-page ad, social stories and an endorsement series, event flyers, video and email.",
 heroimg="g-logo.jpg", still=False,
 gallery=[["g-lawn.jpg","Lawn sign, 2026","wide"],["g-door-front.jpg","Door hanger, front","third"],["g-door-back.jpg","Door hanger, back","third"],["g-story.jpg","Instagram story","third"],["g-mailer.jpg","Mailer","half"],["g-endorse-mark.jpg","Mailer, endorsements","half"],["g-ad.jpg","Newspaper half-page ad","wide"],["g-logo360.mp4","3D logo, 360 spin","half"],["g-vote.mp4","Your Turn, vote reel","half"],["g-walk.jpg","Walk & Canvass flyer","third"],["g-election.jpg","Election night flyer","third"],["g-endorse.jpg","Endorsement series","third"]],
 credits=[["Candidate","Atiim Boykin"],["Campaign design","Joaquín Esteban Jutt"]]),
"mumbi":dict(shape="flagship",
 summary="The animated film inside Wangechi Mutu's In the End, Where All Began, EdEN at the 61st Venice Biennale. Kirinyaga, the Kikuyu name for Mount Kenya, wakes as the primordial mother and speaks.",
 spec=[["Artist","Wangechi Mutu"],["Installation","In the End, Where All Began, EdEN"],["Venue","Central Pavilion, Giardini · 61st Venice Biennale, In Minor Keys"]],
 ctx="Mutu's installation reimagines the Garden of Eden through the origin story of her Kikuyu ancestors. The film centers Kirinyaga, where Ngai is said to have created the first man and woman, and takes its name from Mumbi, mother of the nine clans. It plays in the room alongside the kinetic work Sweeper and the sculpture MothersMound.",
 outcome=["Central Pavilion, 61st Venice Biennale, In Minor Keys, curated by Koyo Kouoh, May 9 to November 22, 2026","Reviewed in Observer, covered by STIR, e-flux, The Art Newspaper and Art Monthly","Thanked by Wangechi in the film's credits: “to Andreas and Joaquin for the hard lift”"],
 roletext="A small team, mostly Wangechi, Andreas Berner and me. I sketched Wangechi's notes for her approval, animated and rendered the animals, and developed the mountain texture that moves with the actor's performance. I also composited the particle effects, did a lot of the look development, and designed and animated the opening, closing and credit sequences.",
 credits=[["Director + writer","Wangechi Mutu"],["Director of animation + visual effects","Joaquín Esteban Jutt"],["Lead visual artist + post-production supervisor","Andreas Berner"],["Edit + sound design","Andreas Berner"],["Performance","Wathira Lazzaroni"],["Studio director","Astrid Meek"],["Studio project manager","Marissa Mackey"],["Creative consultant","Joan Poggio"],["Produced by","Wangechi Mutu Studio"],["Curator","Koyo Kouoh"]],
 gallery=[["g-install.jpg","Installation view, Central Pavilion, 61st Venice Biennale","wide"],["g-turn.mp4","Work in progress: the land turns over","wide"],["g-sketch.jpg","Concept sketch, February 2026","wide"],["g-previz.jpg","Installation previz, SketchUp","half"],["g-mood.jpg","Mood reference, digital rendering","half"],["g-notes-1.jpg","VFX notes, February 2026","half"],["g-notes-2.jpg","VFX notes, February 2026","half"]],
 next="my-cave-call"),
"my-cave-call":dict(shape="institution",
 summary="A parable on wisdom seeking, filmed at Mount Suswa, a holy cave in Kenya's Rift Valley, with Wangechi Mutu as a horned mythic creature.",
 spec=[["Artist","Wangechi Mutu"],["Format","Single-channel video, 12:35"],["Venues","Legion of Honor, San Francisco (2021) · Saint Louis Art Museum (2024)"]],
 ctx="My Cave Call premiered in Wangechi Mutu: I Am Speaking, Are You Listening? at the Legion of Honor in San Francisco, then showed on its own in Gallery 301 at the Saint Louis Art Museum.",
 roletext="Wangechi brought me on to animate the transformations. I sketched the concept for the arm-to-horn sequence, then designed and animated the VFX: the arm becoming a bull horn, flies, dragonflies, butterflies, moths, plants and smoke.",
 craft="I started with research, how transformations happen in biology, down to the anatomy inside bones, then sketched the layers I'd build. Those layers animate on top of each other, evolving until they solidify into the final form, the real bull horns her arms fit into in another shot, with the camera locked off the whole time.",
 outcome=["Premiered at the Legion of Honor, San Francisco, in I Am Speaking, Are You Listening? (2021)","Solo presentation, Saint Louis Art Museum, Gallery 301, January 12 to March 31, 2024","Reviewed in CAA Reviews, covered by Aesthetica and The Art Newspaper"],
 credits=[["Artist / director","Wangechi Mutu"],["Concept art + VFX animation","Joaquín Esteban Jutt"],["Curator, Legion of Honor","Claudia Schmuckli"],["Curators, Saint Louis Art Museum","Charlie Farrell, Simon Kelly"]],
 next="mumbi"),
"african-giant":dict(shape="award",
 summary="Illustration and graphic design for Burna Boy's fourth studio album, a cover built as a banknote.",
 spec=[["Artist","Burna Boy"],["Art direction","Sajjad Musa (STOP 1), Ronami Ogulu"],["Label","Spaceship / Bad Habit / Atlantic / Warner"]],
 ctx="",
 roletext="Designed with Sajjad Musa: the album art, single release artwork, tour poster, CD, vinyl and booklet, plus the currency for the Burna Bank activation with Spotify.",
 still=False,
 heroimg="g-cover.jpg",
 gallery=[["g-inner-panel.jpg","Inner panel","wide"],["vimeo:396212197","Burna Boy x Spotify, illustrated and designed with Sajjad Musa","wide"],["g-bank.jpg","Burna Bank, a Spotify ATM that dispensed these notes","half"],["g-gold.jpg","Burna Boy with the gold plaque for On the Low, made with this artwork. Photo: Ronami Ogulu","half"],["g-note.jpg","African Giant note, full design","wide"],["g-cd.jpg","CD label, print file","half"],["g-booklet.jpg","Booklet, credits spread","half"],["g-vinyl-back.jpg","Vinyl, back cover","half"],["g-anybody.jpg","Anybody, single art","half"],["g-pull-up.jpg","Pull Up, single art","half"],["g-dangote.jpg","Dangote, single art","half"],["g-emblem.jpg","Detail, gorilla emblem","half"],["g-truck.jpg","Pull Up, illustration in progress","sm"],["g-car.jpg","Pull Up, illustration detail","sm"]],
 outcome=["Grammy nomination, Best World Music Album, 62nd Annual Grammy Awards","Album of the Year, 2019 All Africa Music Awards","On the Low certified gold in France (2020)","Debuted at No. 16 in the UK, the highest-ranking African album on that chart at the time, later certified gold","Debuted at No. 104 on the Billboard 200","Over 1 billion Spotify streams, the first African album of the 2010s to reach that mark (December 2024)"],
 credits=[["Artist","Burna Boy"],["Art direction","Sajjad Musa (STOP 1), Ronami Ogulu"],["Illustration + graphic design","Joaquín Esteban Jutt"]],
 next="no-limit"),
}

# ---- v5: prestige-first order, sizes by scope, small-role work to archive ----
_byslug={(p[0] if p[0]!='AWARD' else 'AWARD:'+p[1]):p for p in P}
def _sz(p,size): return p[:5]+(size,)+p[6:]
_YR={'2024 · 2026':'2024-26','2016 · 2026':'2016-26','2025 · 2026':'2025-26'}
def _fixyr(p): return p[:4]+(_YR.get(p[4],p[4]),)+p[5:]
BLUR=__import__("json").load(open("/home/claude/site/blur_uris.json"))
_ORDER=[('mumbi','wide'),('african-giant','small'),('in-your-dreams-kid','small'),('missy','small'),
 ('canopi','large'),('othello','small'),('my-cave-call','wide'),
 ('end-of-eating-everything','large'),('atiim','small'),('seed-people','wide'),('flex','medium'),('ff-skoll-quilt','medium'),
 ('weapons-of-mass-distraction','medium'),('pivot','medium')]
_MOVE=['mundo-feliz','e-bom-sonhar','act-so','the-franchise','union-of-the-senses','betatron','destiny-manifest','lot-bo','ignabu','praise-this']
if os.environ.get('DRAFT')=='1': exec(open('/home/claude/site/drafts_local.py').read())  # unpublished pages, never committed
assert set(k for k,_ in _ORDER)|set(_MOVE)==set(k for k in _byslug if not k.startswith('AWARD') and k!='netflix'), set(_byslug)^(set(k for k,_ in _ORDER)|set(_MOVE))
P=[_fixyr(_sz(_byslug[k],sz)) for k,sz in _ORDER]
P=[(p[:3]+('Wangechi Mutu · Sundance Film Festival','2013-14')+p[5:]) if p[0]=='end-of-eating-everything' else p for p in P]
from PIL import Image as _Im
for k in _MOVE:
    p=_fixyr(_byslug[k]); slug,title,role,client,year=p[:5]
    ap=dict(title=title,role=html.unescape(role),client=client,year=year,shape="campaign")
    ap.update(X.get(slug,{}))
    ap['loop']=os.path.exists(f"/home/claude/site/v4/media/{slug}/loop.mp4"); ap['still']=ap.get('still',os.path.exists(f"/home/claude/site/v4/media/{slug}/still2.jpg"))
    if len(p)>9: ap['label']=p[9]
    AP[slug]=ap
    th=f"/home/claude/site/v4/media/thumbs/{slug}.jpg"
    if not os.path.exists(th):
        im=_Im.open(f"/home/claude/site/v4/media/{slug}/cover.jpg").convert('RGB'); w,h=im.size; m=min(w,h)
        im.crop(((w-m)//2,(h-m)//2,(w-m)//2+m,(h-m)//2+m)).resize((440,440)).save(th,quality=82)
    A.append((year,title,html.unescape(role)+' · '+client,slug))
AP["life-a-cosmic-story"]=dict(title="LIFE: A Cosmic Story",role="3D modeling, texturing + render wrangling",client="California Academy of Sciences",year="2010",shape="campaign",nohero=True,
 summary="LIFE: A Cosmic Story, the California Academy of Sciences' planetarium film written and directed by Ryan Wyatt, projected by six projectors across the dome of the Morrison Planetarium, then the largest all-digital planetarium in the world.",
 roletext="Four months as a digital artist in the Academy's Viz Studio: 3D modeling, texturing and render wrangling on LIFE, plus animation and compositing for a winter holiday short made for the Academy's smaller indoor dome.",
 gallery=[["clip1.mp4","The redwood canopy","wide"],["clip2.mp4","Excerpt","half"],["clip3.mp4","Earth's deep history","half"],["clip4.mp4","The tree of life","wide"]],
 credits=[["Written and directed","Ryan Wyatt"],["Producer","Tom Kennedy"],["Senior technical director","Jeroen Lapre"],["Lead digital artist","Michael Schmitt"],["Sound design","Christopher Hedge"],["Digital artist","Joaquín Esteban Jutt"]])
AP["the-conspirator"]=dict(title="The Conspirator",role="Junior VFX artist",client="Slash FX / Reliance MediaWorks",year="2010",shape="campaign",nohero=True,
 summary="Robert Redford's The Conspirator, the story of Mary Surratt and the trial that followed Lincoln's assassination. I worked on it as a junior VFX artist at Slash FX in San Francisco, and was on set with Redford for reshoots.",
 roletext="Rotoscoping and speck and dust removal, the invisible work that keeps every other layer of an effect believable. On the same team I also worked on Percy Jackson & the Olympians: The Lightning Thief.",
 gallery=[["reel.mp4","VFX reel","wide"]],
 credits=[["Director","Robert Redford"],["VFX","Slash FX / Reliance MediaWorks"],["Junior VFX artist","Joaquín Esteban Jutt"]])
A.append(("2024","Netflix","Video editor · internal town hall · private","netflix"))
AP["capital-one"]=dict(title="Capital One",role="Animation + illustration",client="Charged Studios",year="2012-13",shape="campaign",nohero=True,
 summary="An internal employee video for Capital One, made with the team at Charged Studios in Brooklyn.",
 roletext="Animated in After Effects and illustrated in Photoshop.",
 gallery=[["vimeo:249470597","Internal employee video","wide"]],
 credits=[["Client","Capital One"],["Studio","Charged Studios"],["Animation + illustration","Joaquín Esteban Jutt"]])
AP["textures-of-memory"]=dict(title="José Parlá: Textures of Memory",role="Design lead",client="Parlá Studios",year="2019",shape="campaign",nohero=True,
 summary="A 280-page monograph for José Parlá's Hong Kong exhibition Textures of Memory, curated by Dieter Buchhart and shown across two venues, Ben Brown Fine Arts and the HOCA Foundation.",
 roletext="Design lead, from layout to press: bilingual English and Chinese pages, two gatefolds, varnish layers and CMYK proofing, produced with the printers in Hong Kong in 16 days.",
 gallery=[["cover.jpg","Inside the studio, full spread","wide"],["g-cover.jpg","The cover","half"],["g-quote.jpg","Bilingual opener, English and Chinese","half"],["g-gatefold.jpg","One of two gatefolds","wide"],["g-ack.jpg","Acknowledgements, with Parlá's calligraphy","half"],["g-credits.jpg","The printed credits","half"]],
 credits=[["Art director","José Parlá"],["Editor","Rey Parlá"],["Design lead","Joaquín Esteban Jutt"],["Graphic designer","Beatrix Pang"],["Curator","Dieter Buchhart"],["Published by","Ben Brown Fine Arts, HOCA Foundation"]])
A.append(("2019","José Parlá: Textures of Memory","Design lead · 280-page monograph · Hong Kong","textures-of-memory"))
AP["vinyl-installs"]=dict(title="For Freedoms Vinyl Installs",role="Graphic designer",client="For Freedoms",year="2018-19",shape="campaign",nohero=True,
 summary="Wall-sized vinyl installations for For Freedoms, shown at Art Basel Miami, the Sundance Film Festival and the International Center of Photography in New York.",
 roletext="Designed the walls and pre-visualized each one in its space, up to 20 by 10 feet. Visitors were handed Sharpies to finish the sentence themselves, in English and Spanish.",
 gallery=[["cover.jpg","International Center of Photography, New York, 2019","wide"],["g-notes.jpg","Filled in by visitors, in English and Spanish","half"],["g-hall.jpg","The full hallway at ICP","half"],["g-miami.jpg","Art Basel Miami, 2018","wide"],["g-cards.jpg","Blank cards, ready for Sharpies","half"],["g-billboards.jpg","A wall of For Freedoms billboards","half"],["g-previz.jpg","Sundance, pre-visualization","half"],["g-sundance.jpg","Sundance, installed, 2019","half"]],
 credits=[["Client","For Freedoms"],["Graphic designer","Joaquín Esteban Jutt"]])
A.append(("2018-19","For Freedoms Vinyl Installs","Graphic designer · Art Basel Miami, Sundance, ICP","vinyl-installs"))
AP["roots"]=dict(title="Roots",role="Graphic designer",client="Parlá Studios",year="2017",shape="campaign",nohero=True,
 summary="A 96-page hardcover for José Parlá: Roots, published with his exhibitions at National YoungArts in Miami and the SCAD Museum of Art in Savannah. It starts from a photograph of his grandfather Agustín Parlá, one of Cuba's first aviators.",
 gallery=[["cover.jpg","Inside the studio","wide"],["g-cover.jpg","The cover","half"],["g-chapter.jpg","Chapter opener","half"],["g-spread.jpg","Installation spread","wide"],["g-rocks.jpg","Painted sculptures","half"],["g-family.jpg","Family history pages","half"],["g-credits.jpg","The printed credits","half"]],
 credits=[["Art direction","José Parlá"],["Editor","Rey Parlá"],["Graphic design","Joaquín Esteban Jutt"],["Published by","Damiani, Bryce Wolkowitz Gallery"]])
AP["isthmus"]=dict(title="José Parlá: ISTHMUS",role="3D modeler",client="Parlá Studios",year="2019",shape="campaign",nohero=True,
 summary="A nine-foot sculpture for ISTHMUS, José Parlá's first exhibition in Turkey, shown at ISTANBUL'74 in September 2019 alongside the 16th Istanbul Biennial.",
 roletext="Modeled the form in 3D from Parlá's sketch and his earlier painted sculptures, then rendered it to scale from every side. It was fabricated in Istanbul and painted in person by the artist.",
 gallery=[["g-final.jpg","Finished, in the gallery","half"],["cover.jpg","The painted surface","half"],["g-turn.jpg","The model, from every side","wide"],["g-sketch.jpg","Sketch to 3D","half"],["g-paint.jpg","Painting it in Istanbul","half"],["g-size.jpg","Planned at 9 by 6 feet","half"],["g-render.jpg","Early color render","half"]],
 credits=[["Artist","José Parlá"],["3D modeling","Joaquín Esteban Jutt"]])
A.append(("2019","José Parlá: ISTHMUS","3D modeler · nine-foot sculpture · Istanbul","isthmus"))
AP["digital-footprint"]=dict(title="Digital Footprint",role="Design + animation",client="Common Sense Media",year="2009-11",shape="campaign",nohero=True,
 summary="An explainer on what we leave behind online, made in about two weeks during an unpaid internship at Common Sense Media in San Francisco. It is still my most-watched video, and student teachers have cited it in their coursework.",
 roletext="Made every asset in Photoshop, then animated, composited and added sound effects in After Effects. I went on to make more with Common Sense Media, including a 2011 anti-cyberbullying video.",
 gallery=[["vimeo:6709512","Digital Footprint Intro, 2009","wide"],["vimeo:41791595","Cyberbullying awareness, 2011","wide"]],
 outcome=["Worked on a series of 30 digital literacy videos used with a network of 14,000 K-12 teachers, per Shira Lee Katz, Common Sense Media"],
 credits=[["Client","Common Sense Media"],["Design + animation","Joaquín Esteban Jutt"],["Producer and director, cyberbullying video","Nicole Atkinson Roach"],["Photography and edit, cyberbullying video","Steve Goldberg"]])
A.append(("2009-11","Digital Footprint","Design + animation · Common Sense Media",""))
AP["money-play"]=dict(title="Money Play",role="Single art",client="Burna Boy",year="2019",shape="campaign",nohero=True,
 summary="Single art for Burna Boy's Money Play. After African Giant turned him into a banknote, this one minted him as a coin.",
 roletext="Designed the coin and built the relief from a concept by Sajjad Musa.",
 gallery=[["cover.jpg","The final coin","wide"],["g-side.jpg","Alternate angle","wide"],["g-flat.jpg","Flat design","half"],["g-relief.jpg","Relief map","half"],["g-early1.jpg","Early test","half"],["g-early2.jpg","Early test","half"]],
 credits=[["Artist","Burna Boy"],["Concept","Sajjad Musa (STOP 1)"],["Design","Joaquín Esteban Jutt"]])
A.append(("2019","Money Play","Single art · Burna Boy","money-play"))
AP["surviving-middle-school"]=dict(title="Surviving Middle School",role="Illustrator",client="Dave McGrail",year="2018",shape="campaign",nohero=True,
 summary="Cover and interior illustrations for Surviving Middle School: An Interactive Story for Boys, a book by Dave McGrail where the reader makes the choices and lives with the consequences.",
 roletext="Illustrated from pencil sketch to final ink and tone.",
 gallery=[["cover.jpg","The cover","half"],["g-returns.jpg","Interior illustration","half"],["g-sketch.jpg","The sketch","half"],["g-final.jpg","The final","half"],["g-fight.jpg","Interior illustration","half"],["g-dance.jpg","The school dance","half"]],
 credits=[["Author","Dave McGrail"],["Illustration","Joaquín Esteban Jutt"]])
A.append(("2018","Surviving Middle School","Illustrator · Dave McGrail","surviving-middle-school"))
AP["all-in"]=dict(title="ALL IN Festival",role="Graphic designer",client="ALL IN Music & Arts Festival",year="2022",shape="campaign",nohero=True,
 summary="Graphics for the first ALL IN Music & Arts Festival, two days over Labor Day weekend at the Indiana State Fairgrounds in Indianapolis.",
 roletext="Posters, on-site print banners, web banners, social assets and the festival map, plus adapting existing designs across every platform, all within the festival's style guide.",
 gallery=[["cover.jpg","The banner on site","half"],["g-social.jpg","Social, lineup post","half"],["g-lineup.jpg","The full lineup","wide"],["g-map.jpg","The festival map","half"],["g-coaster.jpg","Drink coaster, print file","half"],["g-crowd.jpg","The main stage at night","wide"]],
 credits=[["Client","ALL IN Music & Arts Festival"],["Graphic designer","Joaquín Esteban Jutt"]])
A.append(("2012-13","Capital One","Animation + illustration · Charged Studios",""))
A+= [("2010","LIFE: A Cosmic Story","3D modeling, texturing + render wrangling · California Academy of Sciences","life-a-cosmic-story"),
     ("2010","The Conspirator","Junior VFX artist · Slash FX · dir. Robert Redford","the-conspirator"),
     ("2010","Percy Jackson & the Lightning Thief","Junior VFX artist · Slash FX","")]
A.sort(key=lambda a:(-(int(a[0][:4]) if a[0] else 0)))
AP_BY_TITLE={v["title"]:k for k,v in AP.items()}
tiles=""; n=0; data=[]
for p in P:
    slug,title,role,client,year,size,cats=p[:7]
    if slug=="AWARD":
        _al={'Grammy-nominated album':'african-giant','Emmy-nominated film':'flight-risk','Sundance selection':'end-of-eating-everything'}.get(title)
        tiles+=(f'<a class="award sz-{size} rv" href="#p/{_al}">' if _al else f'<div class="award sz-{size} rv">')+f'<span class="atag">Recognition</span><div><h3 class="disp">{E(title)}</h3><p>{E(role)}</p></div>'+('</a>' if _al else '</div>')+'\n'; continue
    ctx=p[7]; fit=p[8] if len(p)>8 else ""; lab=p[9] if len(p)>9 else ""
    n+=1
    _lp=f"/home/claude/site/v4/media/{slug}/loop.mp4"; loop=f"loop.mp4?v={os.path.getsize(_lp)}" if os.path.exists(_lp) else False; st=os.path.exists(f"/home/claude/site/v4/media/{slug}/still2.jpg")
    dl=f' data-loop="media/{slug}/{loop}"' if loop else ""
    labh=f'<span class="lab">{E(lab)}</span>' if lab else ""
    if slug=="netflix":
        tiles+=f'<div class="tile priv sz-{size} rv" data-cat="{cats}" tabindex="0" aria-label="Netflix, private internal work"><div class="media" style="--bi:url({BLUR.get(slug,'')})"><img src="media/{slug}/cover.jpg" alt="" loading="lazy"><span class="privtag">Private · internal</span><i class="vg"></i></div><div class="meta"><span class="num">{n:02d}</span><span class="ttl disp">{E(title)}</span><span class="role">{role} · {E(client)} · {year}</span></div></div>\n'
        continue
    tiles+=f'<a class="tile sz-{size}{" fit" if fit else ""}{" lead" if slug in ("mumbi","pivot") else ""} rv" href="#p/{slug}" data-slug="{slug}" data-cat="{cats}"{dl}><div class="media" style="--bi:url({BLUR.get(slug,'')})"><img src="media/{slug}/cover.jpg" alt="{E(title)}, {E(client)}" loading="lazy"{POS.get(slug,"")}><i class="vg"></i>{labh}</div><div class="meta"><span class="num">{n:02d}</span><span class="ttl disp">{E(title)}</span><span class="role">{role} · {E(client)}{(' · '+year) if year else ''}</span></div></a>\n'
    d=dict(slug=slug,title=title,role=html.unescape(role),client=client,year=year,ctx=ctx,loop=loop,still=st,label=lab);d.update(X.get(slug,{}));data.append(d)
TOP10={"José Parlá: Textures of Memory","For Freedoms Vinyl Installs","Betatron","Netflix","Lot Bó","Praise This + Pa'lante","Flight/Risk","US Census 2020 PSA","Future People","ONE: Union of the Senses","The End of Carrying All"}
assert TOP10<={a[1] for a in A}, TOP10-{a[1] for a in A}
rows="".join(f'<li{"" if ti in TOP10 else " class=more"}{(" data-img=\"media/thumbs/"+t+".jpg\"") if t else ""}{(" data-page=\""+AP_BY_TITLE[ti]+"\" role=\"button\" tabindex=\"0\"") if ti in AP_BY_TITLE else ""}><span class="yr">{y}</span><span class="ttl disp">{E(ti)}</span><span class="role">{E(r)}{" <em class=\"pg\">View ↗</em>" if ti in AP_BY_TITLE else ""}</span></li>\n' for y,ti,r,t in A)
for slug,ap in AP.items():
    d=dict(slug=slug,archive=True,loop=False,still=False,ctx="",label="");d.update(ap);data.append(d)
quotes="".join(f'<figure class="q rv"><blockquote class="disp">“{E(q)}”</blockquote><figcaption><b>{E(a)}</b> · {E(w)}</figcaption></figure>\n' for q,a,w in Q)
NMORE=rows.count("class=more")
import html as _html

# --- Illustration / Sketchbook (from old jjutt.com) ---
import os as _os
ART=[]; _am='/home/claude/site/art/meta.json'
def _clean(d):
    import re as _re
    parts=[_re.sub(r'\s+',' ',x).strip() for x in d.split('|')]
    parts=[p for p in parts if p]
    if len(parts)>1: parts=[p for p in parts if len(p)>=30] or parts[:1]
    keep=[p for i,p in enumerate(parts) if not any(j!=i and (p in q) and (len(q)>len(p) or j<i) for j,q in enumerate(parts))]
    t=' '.join(keep).replace(' — ',' - ').replace('—','-').replace('–','-')
    if len(t)>420:
        cut=t[:420]; k=max(cut.rfind('. '),cut.rfind('! '),cut.rfind('? '),cut.rfind('." '))
        t=cut[:k+1] if k>120 else cut.rsplit(' ',1)[0]+'...'
    return t
if _os.path.exists(_am):
    _M=json.load(open(_am))
    for sec in ('il','sk'):
        for a in _M[sec]:
            if not a.get('files'): continue
            ART.append(dict(nsfw=a.get('nsfw',False),slug=a['slug'],sec=sec,title=a['title'].replace('—','-').replace('–','-'),desc=_clean(a.get('desc','')),files=a['files'],cover=a.get('cover',a['files'][0]),w=a.get('w',4),h=a.get('h',5)))
SERIES_SKIP={'invisible-dog-art-center-figure-drawing-082316','brasil-sketchbook-from-mom-dad'}
for a in ART:
    if a['sec']=='sk' and a['slug'] not in SERIES_SKIP: a['title']=a['title']+' Series'
def _tile(a):
    if a.get('nsfw'): im=f'<div class="im ns" style="aspect-ratio:{a["w"]}/{a["h"]}"><span>+18</span></div>'
    else: im=f'<div class="im"><img src="media/art/{a["slug"]}/{a["cover"]}" alt="{_html.escape(a["title"])}" width="{a["w"]}" height="{a["h"]}" loading="lazy" decoding="async"></div>'
    return f'<a href="#i/{a["slug"]}"{" data-ns" if a.get("nsfw") else ""}>{im}<b>{_html.escape(a["title"])}</b></a>'
ILLUS=''.join(_tile(a) for a in ART if a['sec']=='il'); SKETCH=''.join(_tile(a) for a in ART if a['sec']=='sk')
doc=open("/home/claude/site/v4_template.html").read().replace("%%TILES%%",tiles).replace("%%ILLUS%%",ILLUS).replace("%%SKETCH%%",SKETCH).replace("%%ART%%",json.dumps(ART,ensure_ascii=False).replace("</","<\\/")).replace("%%ROWS%%",rows).replace("%%NMORE%%",str(NMORE)).replace("%%N%%",str(n)).replace("%%QUOTES%%",quotes).replace("%%I18N%%",__import__("json").dumps({"map":__import__("json").load(open("/home/claude/site/i18n/es_map.json")),"bio":__import__("es_static",fromlist=["x"]).BIO_ES},ensure_ascii=False).replace("</","<\\/")).replace("%%DATA%%",json.dumps(data,ensure_ascii=False).replace("</","<\\/"))
assert "—" not in doc and "–" not in doc, "dash"
open("/home/claude/site/v4/index.html","w").write(doc); print(n,len(doc))
