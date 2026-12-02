# Changelog

All notable changes to DroneVisualizer. Dates are UTC.

## 1.1.16 — 2026-12-02

- **A stuck connection to Telegram recovers by itself.** After 3 network
  failures in a row the t.me client is replaced: its kept-alive connections
  had gone dead and every fetch timed out for hours, until the add-on was
  restarted. Fetch warnings now name the error (a timeout's message is empty).

## 1.1.15 — 2026-10-30

- **Missiles leave the map sooner than drones.** A ballistic threat lives
  7 min (launch to hit is ~5), a cruise / guided missile 20 min (it's 250 km
  on by then) - was 45 and 90. Drones stay at 25 min. The same values hold a
  missile past a short period filter and keep the fast polling.

## 1.1.14 — 2026-10-20

Tuned on a replayed day (2026-10-19/20, 1487 posts, 8 channels): tracks
588 -> 552; one drone split over several tracks, across channels 36% -> 19%,
within a channel 25% -> 14%.

- **New drone or the known one moving on.** A bare next position continues
  the one open track that could have reached it (within 30 km; several ->
  the one whose position carried on along its course is nearest). Two tracks
  that a report fits equally well (two channels started the same drone) are
  joined - unless they were ever in two places at once (confirmed sightings,
  allowing 3 min for one channel posting later than another). A course is no
  longer derived from an oblast-level fix.
- **Each line uses its own region** ("на півдні Миколаївщини" was put in
  Chernihiv oblast); "🛵 Житомирщина" is a heading for the lines below it
  (region and type).
- **Fewer false places:** a typo match allows at most one ending letter
  ("Маневри" was Мена, "Трохи" Троєщина, "Бучмани" Буча); 14 villages added;
  Рембаза moved to the east bank.
- **Talk and status aren't sightings** in terse channels (sentences over 7
  words, "дорозвідка", "м.Київ - повітряна тривога!"); "буде відбій" /
  "пішла на Житомирщину" clear the city; a news / terse channel's first line
  is a report, not a heading for the next ones; "ще 1", "наступний", "нова
  партія" mean another drone.

## 1.1.13 — 2026-10-15

- **A stale destination is dropped.** "Від Вишеньок на Гнідин", then the
  drone turned and circled west of Kyiv - the track kept "→ Гнідин" (course,
  dashed line, a "~3 min to home" alert) from that one old report. A newer
  fix that is further from the destination than the previous one now clears
  it; course and danger follow the actual fixes.
- **"друга / інший / ще одна" is another drone.** "(це друга Герань)" and
  "Ще одна Герань-5 на Козин" start their own track instead of continuing the
  one the channel was following; "Жуляни далі ви, інший на Боярку" is two
  reports, and Боярка is no longer Жуляни's destination.
- **"острів" is not Остер.** "на Рибальський острів" put a drone 60 km north
  over Остер ("остр" + a case ending); the word "острів" no longer matches
  it, and Рибальський, Труханів and Долобецький islands were added.

## 1.1.12 — 2026-10-15

- **The period shows only that period of a drone track.** "5 min" used to
  pick the tracks active in the last 5 minutes and then draw each one's
  whole history (posts from 20 minutes before in the popup). A drone track
  now shows only its fixes, posts, post count and channels from the period;
  a longer period shows more of it. Course and speed still use the whole
  track. Cruise / ballistic missiles keep their whole story and their hold
  time, whatever the period.
- **Drone top speeds.** Shahed, recon and untyped sightings up to 300 km/h,
  jet UAVs up to 900 - what decides whether two reports can be one object
  (merging, the drawn path, reply-follow). ETAs still use cruise speed.

## 1.1.11 — 2026-10-15

- **One drone over the city is one track.** A bare position from a terse
  channel ("Оболонь", "Рожни реактив.") used to start a new track unless it
  named the very same place - one drone circling Kyiv left a ring per
  district. Untyped sightings now continue drone tracks (a track begun by
  them takes the type once a channel names it); they chain by distance and
  time like any drone report; and a bare new position from a channel already
  on a track is that channel's drone moving on, even after others joined.
- **Every merge is physically flyable.** A report joins a track only if the
  object could have got there since its last fix (faster type's speed x
  elapsed + 12 km slack) - also inside the 20 km "close by" radius, where
  18 km in one minute used to count as one Shahed.
- **"на Вінничині" with one "ч"** (kpszsu's spelling; also Хмельничина,
  Кропивничина, Донечина) is recognised as the region, so its homonyms
  ("Калинівка") resolve there and not near Kyiv.
- **Map: shorter credit line on phones**, sitting on the feed sheet: no
  "Leaflet" prefix, "© OpenStreetMap", smaller text; it no longer floats
  58 px above the sheet for the hidden history slider.

## 1.1.10 — 2026-10-15

- **An untyped missile from a launch area is ballistic.** "Курськ ракета" /
  "Ракета з Брянська" was a 750 km/h cruise missile - timed at ~42 min to
  Kyiv for what is a ~5 min Iskander / KN-23 flight. A bare "ракета" placed
  at Kursk / Bryansk / Belgorod / Voronezh / Crimea is now ballistic (colour,
  timing, fade, danger); named cruise types ("крилата", "Х-59") stay cruise.

## 1.1.9 — 2026-10-15

- **A bare "водосховище" is the nearby reservoir.** It was always the Kyiv
  reservoir; now it is the one nearest the places on the same line (else in
  the post, else the viewer's area), within 100 km - or no position at all.
  Added the Kremenchuk, Kamianske, Pechenihy, Oskil and Dnister reservoirs.
- **District alert levels aren't sightings.** "Вишгородський район жовта
  тривога (дронова небезпека)!" (and orange / red) no longer becomes a
  Shahed over the district's town.

## 1.1.8 — 2026-10-15

- **New channels parsed properly.** eradarrua is read as terse (a bare
  district name is a sighting); kyiv_golovne is a news channel whose news
  posts (signed "Київ Головне") are skipped; horizon_of_war_official's
  district siren-status posts no longer become drones. chyste_nebo has its
  web preview disabled and can't be read via t.me/s.
- **Parsing.** "Герань-5" is the jet UAV, "ударний" a Shahed; a surname
  ("Зеленський") is no longer typo-matched to a village; 28 Chernihiv /
  Kyiv-oblast villages added; "на Добрянку /Любеч /…" is one forward route;
  a short reply "Здох" / "Впала" / "По ньому все" ends the quoted drone.
- **Tracks fade out.** Each track has a "life": full strength for a while
  after its last report, then fading, gone after ~25 min for a drone (longer
  for circling ones, cruise missiles, aircraft) - no more ghosts sitting on
  the last spot.
- **Tracks are physically flyable.** A track is drawn (and its heading /
  speed estimated) only through fixes the object could have flown between:
  speed x time plus 12 km for town-centre / posting slack, anchored on the
  newest report. Another channel's off-route fix stays in the feed but no
  longer draws a jump there and back.

## 1.1.7 — 2026-10-11

- **Map: edge marks sit on their trajectory.** The mark for an off-screen
  launch area / target is placed where its drawn line leaves the screen,
  arrow along the line - before it sat on the ray from the view's centre, so
  marks and lines didn't line up.
- **Map: readable distance / time labels.** Several missiles on one target
  stack their "≈413 км · ~4 хв" labels; the dark box was on the container, so
  the second one slid out onto the bare map. Each label has its own box now.

## 1.1.6 — 2026-10-11

- **Map: a launch-area threat with no target named** ("Загроза ОТРК,
  Брянськ") no longer draws a trajectory onto your home - it's a threat to
  the whole region until a channel says where it's going. The map shows the
  launch area with "загроза, ціль невідома · ~4 хв"; the line appears once a
  target is reported. Its flight time is counted to the big city near you
  (within 60 km), not to your house.

## 1.1.5 — 2026-10-11

- **New blueprint: DroneVisualizer critical notification**
  (`blueprints/automation/dronevis_critical_notification.yaml`). One push per
  track from `event.dronevis_detected`: pick the phone from a list, the threat
  types, and optionally "only when the danger to home is medium/high" or "only
  within N km". Title = a one-line summary ("Jet UAV ×2 · Бровари → Київ ·
  12 km NE · ~6 min"), body = the channel's post, tap opens it on t.me. Each
  track has its own notification tag (an update replaces its previous alert);
  iOS critical / Android alarm channel; optional quiet time.
- **`event.dronevis_detected` fires again when a known track gets more
  dangerous**: new attribute `reason` = `new` / `escalated` (danger to home
  rose to medium/high - once per level) / `toward` (turned toward home,
  arriving within an hour - once). New attributes `summary`, `message`,
  `line`, `url`, `post_channel`, `cluster_id`, `passes_km`.
- **Air alarm blueprint rewritten**: phone picker instead of a typed notify
  service, any TTS engine / media player (no hard-coded Piper), iOS
  interruption-level + tag, clears the notification when the alarm ends.
  Re-import it and re-select the phone in existing automations.
- **Fix: a whole-oblast report ("Київська обл.") was "high danger"** when the
  oblast's centre happened to be near home. On its own it now caps at low
  (drones) / medium (missiles) - on the map and in HA alike.

## 1.1.4 — 2026-10-11

- **Map: tap a track leg** to see which posts drew it: from -> to, distance,
  minutes and implied speed, with both posts (channel, time linking to the
  post, text). Markers still win where they overlap a leg.
- **Map: 🏠 toggle** in the view control hides the home / location pin (for
  sharing screenshots); danger and ETA still use it.
- **Feed:** with 🗺️ on and nothing on the map, the feed says how many posts
  the filter hides (tap to show all) instead of looking wiped.

## 1.1.3 — 2026-10-11

- **Fix: impossible jumps from replies.** A reply to a post listing several
  drones (AerisRimor "Реактив на Бородянку / … / Очаків" ↩ "Блиставиця на
  Бучу") followed the first quoted track with no distance check - Очаків ->
  Буча, 448 km in 2 min; Одеса -> Донецька обл., 520 km in 1 min. A reply
  now continues the *nearest* quoted drone that could have got there, and
  its places resolve near that thread (Odesa's "Приморський район", not
  Donetsk's).
- **Fix: the Переяслав -> Вишгород line (again).** monitor_ukr writes one
  drone per line ("1 реактивний БпЛА з Чернігівщини на Київщину,
  Вишгородський район"); regions were taken per post, so a line lost its
  own origin (no direction to check) or took another line's. Each line now
  has its own origin and direction; only a header region ("Полтавщина:")
  applies to all lines. The same-place rule respects the direction check.
- **Map: smooth fading paths.** A track's path is a smooth curve through
  its reports (it passes through every fix) fading from the oldest leg to
  the newest, so you see how it moved instead of straight zigzags.

## 1.1.2 — 2026-10-11

- **Fix: lines across the map joining different drones.** kpszsu's
  "Київ: реактивний БпЛА на Теремки" was a fix on Kyiv's centre with the
  district as destination - every such post was the same coarse point that
  chained to anything around (a line from Kyiv to Вороньків / Переяслав).
  The district is now the position. And a report that states its own
  direction ("з Чернігівщини на Вишгородський район") no longer joins a
  track flying another way (headings > 90° apart) - the ~100 km Переяслав
  -> Вишгород line across Kyiv was two drones.
- **Fix: "Правий берег" was drawn in Mariupol** and "Лівий берег" near
  Dnipro (mislabelled GeoNames entries): Kyiv's banks added as districts.
- kievreal1: a place-only line must name a specific place - a bare "Київ" /
  "по області" is news ("Напруга зараз місцями по Києву та області").

## 1.1.1 — 2026-10-11

- "Close to home" for drones (and untyped sightings) is now **5 km**, not
  30 km: around a big city there's nearly always a drone within 30 km,
  which kept the danger amber all night. Missiles, КАБ and aviation keep
  30 km. Drones within 10 km are still "high" as before.

## 1.1.0 — 2026-10-11

### Missiles and ballistic threats
- **Launch areas** (Брянськ, Курськ, Бєлгород, Воронеж, Крим) with the
  regions each is typically used on. A threat at a launch area ("Загроза
  ОТРК, Курськ") now shows for an area it can target - it used to be
  filtered out as "in Russia", so a Kyiv map showed nothing.
- **Trajectory** launch area -> target as an arc, distance and flight time
  *next to the target* (≈421 km · ~4 min ballistic, ~6 min Zircon), dashed
  while it can change, solid once final; labels for one target stack.
  No launch area named ("Київ — спуск балістики"): faint arcs from the usual
  ones for that target.
- **One missile = one track**: one threat from several channels merges; a
  channel's next post ("… далі Київ") updates its missile instead of adding
  points; after "спуск" the trajectory is final and a further "спуск" is
  another missile; "Вибухи" closes the one that descended; a report from a
  launch area ("Вихід Циркону Курськ") is always a new missile.
- "Відбій" ends a threat (a reply to the threat post, or war_monitor's
  "⚪️ Відбій загрози балістики"); a launch-area threat with no follow-up
  for 10 min is marked "можлива хибна тривога".
- Missile threats stay on the map past a short window (ballistic 45 min,
  cruise 90 min after the last report) until resolved or they hit.
- Parser: ОТРК (Iskander), "спуск / спускається" (descending), "далі X"
  (destination), "вихід / виходи" (launch).

### Strategic aviation
- **Takeoff timer** for МіГ-31К, Ту-22М3, Ту-95МС / Ту-160 ("зліт",
  "в повітрі", "вилетіли"): a header chip counting from takeoff, red inside
  the type's usual launch window. Relocations ("перебазування",
  "передислокація", "перелетіли на аеродром") never start one and end a
  running one; landing / "відбій" / "скасовано" / "не підтверджується" end
  it; otherwise it times out (10 h strategic, 5 h Ту-22М3, 2 h МіГ-31К).

### Home, polling
- **Home from Home Assistant** (Settings -> General; add-on option
  `use_ha_home`, on): danger, ETA, alarm and trajectories are measured from
  your home, shown as 🏠. Within 30 km of home and not moving away is at
  least "medium" danger. The add-on now requests Home Assistant API access.
- **Adaptive polling**: every `poll_interval_seconds` (60) while quiet,
  every `poll_fast_interval_seconds` (15) while a threat is active (a
  report in the last 20 min, a held missile threat, bombers in the air);
  the page follows the server's pace.

### Map and feed
- Arrows on the map's edge to tracks outside the view - also both ends of
  a trajectory (launch hollow, target ringed); close ones merge; tap to jump
  there; 🧭 turns them on/off.
- ⌂ back to your default view, 📌 make the current view the default.
- 🗺️ feed filter: only posts behind a mark that's on the map now.
- Light theme for the whole UI (header, feed) on the same ☀/🌙 button.
- The history slider is hidden.

### Parsing and places
- 28 places and slang aliases from python-aerial-danger's location presets
  (Берестейська, Дорогожичі, КПІ, Нижні сади, Княжичі, Караваєві дачі /
  Кардачі, Шуля, Борік, Васік, академ, Лівобережжя…; OpenStreetMap
  coordinates).
- City-news outage posts ("в Києві ввели екстрені") are no longer sightings.

## 1.0.0 — 2026-10-11

First stable release: live map + feed of Ukrainian air-threat Telegram
channels (drones, missiles, КАБ, ballistic), tracks with course and danger to
you / your area, Home Assistant add-on with MQTT sensors and events, phone
layout for the HA companion app. From here on, config keys, HA entity names
and `/api/*` responses change only with a major version.

- **Fix: replies were saved as the message they quote.** t.me shows a
  reply's quoted text first and the scraper took it, so every reply (about
  half of kpszsu's posts) became a copy of an older report and its new one
  was lost - the main reason far fewer marks showed up. Each post now keeps
  its own text and the id of the post it replies to.
- **Replies continue the quoted track.** A channel replying to its own
  report means that drone moved on ("Вінниччина: … Козятина" ↩ "… через
  Хмельниччину у напрямку Рівненщини"), so the reply joins that track even
  where distance rules alone wouldn't; replies starting "Також…" / "Ще
  (один)…" add more drones and stay separate.
- **After the update the last ~12 pages of every channel are re-read once
  in the background**, stored posts with wrong (quoted) text are corrected,
  and the last 48 h are re-parsed.
- **Channel names in any form**: `kievreal1`, `@kievreal1`,
  `t.me/kievreal1`, `https://t.me/s/kievreal1` - anything but the bare name
  used to fetch an empty page silently. A channel with no posts at all now
  logs a warning.
- One wrong / broken channel never stops the others (covered by a test).

## 0.9.22 — 2026-10-10

- **New: city news channels (`parse.news_channels`, default `[kievreal1]`).**
  kievreal1 mixes drone tracking with news, aftermath, power outages,
  politics and ads. For these channels only short tracking posts are read:
  news/aftermath/ads are skipped (they stay in the feed), long articles are
  skipped, and bare places / short status lines count as sightings
  ("Вишгород", "Чабани зниження", "Іванків уважно"). On 235 real posts:
  135 give sightings, no news post produces a marker - previously an
  Ukrenergo article became an *all clear* for Kyiv and debris "у
  Дніпровському районі" landed on Dnipro city.
- **Every channel:** footers ("Надіслати новину @bot / 👉ПІДПИСАТИСЯ",
  "Дивитись ГРАФІКИ"), promo / support links and siren on/off lines are
  stripped before parsing - also inside a one-line edited post. "новину"
  used to match the village "Нове".
- **Fix: region words were typo-corrected into cities** ("з півночі
  Чернігівщини на північ Київщини" became a Чернігів → Київ track).
- **Fix: in a multi-line post the first report line was taken as a header**
  and became every later line's position.
- Gazetteer: Ворзель, Вишеньки, Проців, Мотижин, Ясногородка (Vyshhorod
  raion), Хотів, Страхолісся, Чубинське, Клавдієво-Тарасове (OpenStreetMap
  coordinates), typo "Наливайлівка"; generated villages "Нове" / "Сад" no
  longer match the everyday words.

## 0.9.21 — 2026-10-10

- **Fix: "на Київ з півночі" / "Київ: … в напрямку міста з півночі" put the
  drone on the city centre**, so the course prediction ran a cone on south
  past Kyiv ("0 км … віддаляється"). "The city" now means the header's city
  and it's the *destination*; a target + side of approach places the mark
  15 km out on that side ("Київ (з півночі)"), heading in. "Над містом"
  still means over the city.
- **No forecast cones for drones** (Shahed, jet, recon, and untyped
  war_monitor sightings): a place name every few minutes made the wedge
  mostly noise. The "probably here now" estimate goes with it. Missiles and
  КАБ keep their cones. Danger / ETA is still computed for drones.
- **No projection from a whole-city fix** (Київ, Харків, Одеса…): no cone,
  heading arrow or "now" mark - it only says "somewhere in the city".
  District fixes (Позняки, ДВРЗ…) are unaffected.

## 0.9.20 — 2026-10-09

- **Fix: the feed was empty with a short window.** 0.9.19 made the feed show
  only the map's window, so at "5 min" it was usually blank. Back to the
  original rule: the feed always covers at least the last 6 hours (longer
  windows widen it), whatever the map shows.

## 0.9.19 — 2026-10-09

Parser and gazetteer fixes from an analysis of ~4000 real posts (the last
~1000 of each channel). On that history: 17% fewer posts with no map event,
+217 located reports, +30% with a heading, more impacts / descents caught.

- **Fix: Zaporizhzhia (the city) could never be matched** — the oblast word
  pattern `запориж…` blocked the city's own name. Oblast words are now
  adjectives only.
- **Places the channels name but the gazetteer lacked:** villages are added
  only when the posts actually mention them (`build_gazetteer.py
  --add-seen posts.json`): Чорнобиль, Прип'ять, Теплик, Теплодар, Затока,
  Лісники, Круглик, Бобрик, Почайна, Наливайківка, Коблеве, Томашпіль,
  Кринички … (126 entries; homonyms resolve by the post's oblast, then
  proximity). Nicknames: Троя → Троєщина, Кроп → Кропивницький, Пуща,
  Заспа, Петрівці → Нові Петрівці; all case forms of Кривий Ріг.
- **Plural town names in the genitive**: "з Черкас", "біля Прилук",
  "Петрівців", "у Черкасах".
- **District adjectives → the district's centre town:** "у Миколаївському
  районі", "Броварський р-н", "Белоцерковском районе".
- **Oblast adjectives (uk + ru)** are the oblast, not its capital: "у
  Черкаській області", "в Сумской области", "на Полтавскую область".
- **Launch origins** give the direction of approach: Крим, Чорне / Азовське
  море, Каспій, Білорусь ("рб").
- **Directions:** "курс Теплик" (no "на"), "у північно-західному напрямку"
  (kpszsu's arrow lines), "в напрямку н.п. Теплик" / "смт …".
- **Statuses:** "приліт" was never seen as an impact (the folded text has no
  "і"); slang "жахнуло / влупило / бахнуло" = impact, "падає / впаде на" =
  descending, "Мінус" next to a place = all clear there.
- **Keyboard typos** — one neighbouring key, one extra letter or two swapped
  ("Ьориспіль", "Святощин", "Виноградао") — resolve when every reading points
  to one place near the area. A *missing* letter is never guessed (that is
  how "Лісники" would become a different village).
- ~~Feed follows the window~~ (reverted in 0.9.20 - it left the feed empty). It used to show at least 6 hours whatever the
  window, so switching to 5 minutes seemed to change nothing; the activity
  graph follows it too.
- Fix: a multi-line post's header ("Загальна по мопедам:") could become a
  phantom track at an oblast named further down.

## 0.9.18 — 2026-10-09

- **Course prediction** (`dronevis/predict.py`). Heading is a recency-weighted
  mean of the last three observed legs (one jittery town-centre fix no longer
  swings it), speed is the *observed* ground speed when the reports span
  enough time (clamped to a plausible band; jet UAVs may be believed up to
  900 km/h, their usual 400–600 stays the default), and the heading
  uncertainty is kept. A stated destination still wins.
- **Map: where it can be, and where it probably is now.** The fixed 28 km
  heading dash is replaced by a cone as wide as the heading is uncertain and
  as long as speed × a per-type horizon (never more than ~60 km), plus a
  dashed ring at the dead-reckoned position *now*. Live view only.
- **Danger to you (or the area centre).** Each track gets a closest-approach
  check against "my location" (sent only to the add-on's own server) or the
  area centre: popup says "⚠ toward you · ~7 min", "moving away" or "passes
  ~12 km" — the old popup ETA was straight-line distance ÷ speed, shown even
  for a target flying away. High / medium tracks get a red / amber ring, the
  header shows the most urgent one (tap to jump to it), and a track turning
  high beeps like a new one. Tracks with no report for `active_minutes`
  (30) and impacts are never a danger.
- **Altitude feeds danger:** a clear drop in reported altitude counts as
  descending even without "зниження"; descending within 25 km is high.
  Popup shows the trend (↓ / ↑).
- **HA:** `sensor.dronevis_threat_level` (none / low / medium / high) and
  `sensor.dronevis_eta` (minutes). Threat sensors and the alarm now also
  count a track outside the area that is on course to reach it within
  `alarm.predict_minutes` (new option, default 15; add-on:
  `alarm_predict_minutes`, 0 = off). Per-track `level` / `toward` /
  `eta_min` in attributes and in `event.dronevis_detected`.
- **Jet UAV top speed 900 km/h** in track chaining, so a fast dash isn't
  split into two tracks.
- **Resizable feed on a phone.** Drag the feed's handle to any height — it
  stays where you let go (remembered). Near the bottom it closes, near the
  top it goes fully up, a quick flick goes all the way; a tap still toggles
  peek ⇄ your last height. The posts at the end stay reachable at any height.
  The sheet now covers the map's zoom buttons instead of the other way
  round, and the attribution sits above the history slider.
- **Fix: a fresh install couldn't fetch anything.** selectolax 1.0 removed
  the parser backend we imported (`selectolax.parser`); switched to the
  Lexbor backend, same API on 0.3.x and 1.x.
- **Faster map redraws:** canvas renderer instead of one SVG node per
  marker / track / dot; the history slider redraws at most once per frame.
- **Lighter feed refresh:** one delegated click handler instead of two
  listeners per post; rows inserted in a single DOM operation.
- **DB index on `event.raw_message_id`:** the feed's event lookup on every
  poll and the cascade delete in prune / reparse were full table scans.
- Dedupe: the event's source post is looked up once per event, not once per
  candidate cluster.

## 0.9.17 — 2026-09-30

- **Search folds behind 🔍** to the right of the feed's activity graph. It
  opens focused; closing it clears the filter, so a hidden search never
  silently filters the feed.
- **⤒ keep the feed at the newest post** (on by default, remembered).
  Every refresh brings the feed back to the top, so scrolling down to read
  no longer means missing what arrived meanwhile. Off: the feed keeps your
  place. Paused while a marker's "show in feed" jump is active.

## 0.9.16 — 2026-09-28

- **Fix: attacks reported only with emoji never reached the map.** Channels
  often put the threat class *only* in a marker emoji — kpszsu
  "🏍 На Мінський масив!" (🏍 = jet UAV, 🛵 = drone), war_monitor
  "🅿️1х Троєщина", "🎮1х Совки 1,8км", "🔻Зниження Либідська",
  "🔄2х сектор Васильків". The emoji were stripped as decoration, the
  lines had no threat word left and were dropped — a whole evening attack
  on Kyiv produced 0 tracks. They're now read as the threat class (🔄 also
  as circling). Emoji that always come with the threat spelled out
  (💣, ☄️, 🛸, 🛫) need no mapping.
- **Target altitude and descent.** "Чайки 400м", "Теремки 3,2км",
  "на висоті 300 м" are parsed as altitude (a distance such as "за 10 км
  від Києва" is not); "зниження" / "снижается" sets a new `descending`
  status. Both are stored per report and per track, shown in the popup
  ("↓ знижується · висота 400 м") and in the feed tags. Status words are
  now translated.
- **Tracking one channel's fixes.** A channel's own consecutive fixes must
  be reachable at the threat's speed (5 km floor, `dedupe.same_channel_floor_km`);
  out of reach is a second object even inside the 20 km cross-channel
  radius, and two places in the same post are always two objects. A fix
  within reach sticks to that channel's own track.
- Gazetteer: Совки, Либідська, Проспект Науки, Биківня, Видубичі, Погреби
  (village), "Солома" for Солом'янка.
- After an update the last 48 h of stored posts are re-parsed once, so
  parser fixes reach the existing map.

## 0.9.15 — 2026-09-26

- **Fix: "show in feed →" on a phone slid the whole app up and stranded it**
  (header and sheet handle off-screen, nothing closable until switching HA
  pages). Two causes:
  - `scrollIntoView()` scrolls every ancestor; on iOS that includes the
    page, even with `overflow: hidden`. The feed list is now scrolled
    directly, and `#main`/`body` use `overflow: clip` so nothing can
    scroll the page (the sheet parked below the fold counted as scrollable
    overflow). A scroll listener snaps the page back as a last resort.
  - `#msgs` lacked `min-height: 0`, so a long post made the list outgrow
    the sheet instead of scrolling inside it.
- The feed keeps its place across polls: rebuilding the list used to throw
  the reader (and a "show in feed" jump) back to the top every refresh. At
  the very top it stays at the top, so new posts still show.

## 0.9.14 — 2026-09-26

- **Fix: phones kept running the broken 0.9.12 code after updating.** The
  HA app's WebView had cached the old `app.js`, and 0.9.13's `no-cache`
  header can't evict a copy cached before it existed. The page now links
  `app.js?v=<version>` / `style.css?v=<version>`, so every add-on update
  is a new URL the WebView must download; and if the running script is
  still older than the server (`/api/config` now reports `version`), the
  page reloads itself once.
- The popup's Sources fold no longer listens to the `toggle` event at all
  and never redraws the popup: the choice is saved from a tap on its
  summary. The 0.9.12 freeze (endless popup re-render, then no taps or
  panning) can't come back through this path.

## 0.9.13 — 2026-09-26

- **Fix (0.9.12 regression): on a phone, tapping a marker froze the page** —
  the popup couldn't be closed and nothing but map panning responded.
  Inserting the popup's open "Sources" `<details>` fires a `toggle` event;
  its handler called `popup.update()`, which rebuilt the lazy content,
  which fired `toggle` again — an endless re-render loop (~350/s). The
  handler now reacts only to a real fold/unfold by the user.
- The page's own files (html/js/css) are now served `Cache-Control:
  no-cache`, so browsers and the HA app revalidate them on every load and
  pick up an add-on update instead of running a stale `app.js`.

## 0.9.12 — 2026-09-26

- **Fix: Refresh/Fetch sometimes didn't show new marks** until the HA page
  was switched away and back. Causes fixed:
  - live mode hid clusters whose last post looked "in the future" to a
    device clock running slightly behind the server;
  - a manual Fetch during a background poll was silently skipped and
    returned "0 new" — it now waits for the poll and then ingests;
  - out-of-order responses (a slow poll finishing after a manual refresh)
    could overwrite newer data — stale responses are now dropped;
  - timers are frozen while the HA companion app is backgrounded — the page
    refreshes as soon as it becomes visible again if its data is >15 s old;
  - all `/api/` responses are sent `Cache-Control: no-store` and fetched
    with `cache: "no-store"`.
- An open popup now stays open (and pinned) across data updates instead of
  closing on every poll.
- Popup "Sources (N)" is foldable — folded by default on mobile, remembered
  per layout.
- Feed channel chips fold behind "Sources (N)" — folded by default on
  mobile; shows "(on/total)" while some channels are filtered out.
- Fetch button shows a busy state and reports how many new posts arrived.
- Popup content is built lazily on open (faster redraws with many tracks).

## 0.9.11 — 2026-09-22

- **New `event.dronevis_detected` sensor.** Fires once per newly-seen
  report, even while a `binary_sensor` is already on — the existing
  `binary_sensor.dronevis_alarm` only re-triggers on an off→on edge, so a
  second shahed group reported while the first is still active previously
  never refired anything. `event_type` is the threat slug; attributes
  carry place, count, destination, distance/bearing, sources and
  confidence. Silent on the first publish after a restart, so already-active
  threats don't all fire at once. Pattern borrowed from
  [ha-aerial-danger](https://github.com/denysdovhan/ha-aerial-danger)'s
  event entity.
- `compute_state()` now also returns per-cluster detail
  (`threats.<slug>.cluster_detail`), not just the type-level rollup.

## 0.9.10 — 2026-09-21

- **Stadia Maps setup help where you configure it.** Home Assistant add-on:
  every option now has a name and description in the Configuration tab
  (new `translations/en.yaml`), with step-by-step Stadia setup on
  `tile_url` / `tile_url_dark` - including "paste the whole URL, not just the
  key" and "restart the add-on afterwards". Standalone / Docker / macOS:
  new "Map tiles (Stadia Maps setup)" section in the README (config.yaml,
  `DRONEVIS_TILE_URL[_DARK]`, docker-compose).

## 0.9.9 — 2026-09-12

**Region picker: every oblast, not just Kyiv and Dnipro.** The area dropdown
now offers all 24 Ukrainian oblasts - Kyiv + oblast and Dnipro as before,
"All Ukraine", and every other oblast as "`<Oblast>` + nearby" with a 180 km
radius that reaches into its immediate neighbours (not just the oblast's
own borders).

- This ships as a **built-in fallback**, so it works for the Home Assistant
  add-on too: the add-on has no `config.yaml`/`config.example.yaml` in its
  container at all, so it previously only ever saw "All Ukraine" as an
  area unless you counted its own single custom one. `config.example.yaml`'s
  `areas:` block is now exactly what `dronevis/config.py` falls back to
  when nothing else defines one — editing your own `areas.defined` (in a
  standalone/Docker `config.yaml`) still fully overrides it as before.
- The add-on's `area_label`/`area_center_lat/lon`/`area_radius_km` options
  now add your own area **alongside** the built-in list instead of
  overwriting the "Kyiv + oblast" preset — so it stays selectable even if
  you've pointed your own area somewhere else. If your area exactly matches
  the "Kyiv + oblast" default (i.e. you haven't changed it), nothing extra
  is added.

## 0.9.8 — 2026-09-12

Parsing fixes for "summary-by-type" batch posts - one message with a header
declaring the threat type ("Загальна по мопедам:" / "Общая по мопедам:")
followed by many lines, one group per line, most with no threat word of
their own. A real 14-line report like this was only producing 7-8 correct
events before; now all of them come through correctly, in **both Ukrainian
and Russian**:

- **Lines inherit the header's threat type.** "3 курсом на Ковель" under
  "Загальна по мопедам:" now tags as `shahed` instead of `unknown`; a line
  that states its own type ("1 іскандер на Суми") still keeps that.
- **The header line itself no longer becomes a phantom event** — a bare
  threat-word mention with no count, place, source or destination is a
  section label, not a report.
- **New verbless positional phrasings recognised:** "в районі X" / "у
  районі X", "південніше/північніше/західніше/східніше X" (and the Russian
  "южнее/севернее/западнее/восточнее X"), "крутиться/кружляє/барражує" for
  circling, and a bare "курс західний/южный/etc." heading statement (mapped
  to the compass bearing directly, not inverted like "coming from X").
- **Gazetteer fixes:**
  - 4-letter vowel-ending place names ("Мена") now decline correctly - the
    engine required 5+ letters before.
  - Added the Russian *and* Ukrainian genitive/accusative forms for "Біла
    Церква" ("Белой Церкви" / "білої церкви") and a proper "Нова Одеса"
    entry (Mykolaiv obl.) with its own declined forms, which previously
    resolved to plain "Одеса" - a ~130 km location error.
  - Fixed a case-ending false positive: "південніше"/"північніше" (etc.)
    could get misread as the real village "Південне", stealing the line
    from whatever place was actually named. Also removed an overly short
    "Черкаси" alias that similarly hijacked "Черкаської області".

## 0.9.7 — 2026-09-12

- **Default map tiles switched from `tile.openstreetmap.org` to Stadia Maps.**
  OpenStreetMap's own tile server is for casual browser use only - its Tile
  Usage Policy blocks apps once traffic looks automated, and DroneVisualizer
  was getting 403'd ("Access blocked" tiles across the whole map). New
  installs need one free step: sign up at
  <https://client.stadiamaps.com/signup/>, grab an API key, and paste it over
  `YOUR_STADIA_API_KEY` in `tile_url` / `tile_url_dark` (`config.yaml`, the
  add-on options, or `DRONEVIS_TILE_URL[_DARK]`). Night mode now uses
  Stadia's own dark style by default instead of a CSS-inverted light map
  (still available by leaving `tile_url_dark` empty).

## 0.9.6 — 2026-08-31

- **Mobile: tapping a map marker no longer also raises the feed.** The marker
  popup already shows the report text, so shoving the feed sheet up on top of
  it was redundant. Now a marker tap just opens the popup; tapping the popup
  ("show in feed →") is what raises the feed and scrolls to that message.
  Source links in the popup keep opening Telegram as before. Desktop is
  unchanged — the always-visible feed still scrolls to the message on a
  marker tap.

## 0.9.5 — 2026-08-31

- **Add-on icon.** `dronevisualizer/icon.png` (the app's radar mark) now shows
  in the Home Assistant add-on store and on the add-on page.
- **Fixed: the feed sheet was impossible to close on a phone.** Tapping a map
  bubble raised the sheet to show that report; tapping again (on the handle)
  raised it *further* instead of closing. The sheet is now a simple two-state
  toggle — the handle opens and closes it, tapping the map closes it, and it
  leaves a strip of map visible so that target always exists.

## 0.9.4 — 2026-08-31

- **Desktop header fits one line again.** A collapsed "Threats" section no
  longer claims a full row — it only spreads out when you open it — so on a
  normal-width window the whole bar (filters + actions) sits on a single row.
- **New collapsible "Options" section** for the secondary buttons
  (my-location / alert-sound / language), mirroring "Threats". Collapsed by
  default; its state is remembered per browser.

## 0.9.3 — 2026-08-31

- **Legend folded into the threat filter.** The separate Legend panel only
  repeated the family groups already shown by the threat chips. It is gone;
  the colour-coded groups now double as the legend, wrapped in a collapsible
  "Threats" section (open/closed state remembered per browser).
- **Fixed a timer leak.** Toggling *Live* (or reconnecting after the server
  restarts) installed an extra "freshness" interval each time. It is now
  installed once and keeps ticking while *Live* is paused, so the freshness
  pill still ages to amber/red when polling is off.
- Minor: the feed-sheet label is localised on first paint; dropped a stray
  duplicate CSS comment.

## 0.9.2 — 2026-08-31

Mobile fixes for the 0.9.0 UI additions.

- **Top bar fits a phone again.** The freshness indicator is now a compact
  pill (`0s` / `2m` / `1.5h`, colour carries the meaning; full text on hover
  and on desktop), the "Live" label collapses to just its checkbox on narrow
  screens, and `📍 / 🔔 / language` moved into the filters drawer. The action
  row also scrolls horizontally as a last resort on very small screens, so it
  can never overflow the page.
- **The feed sheet is no longer a dead end.** Tapping the map steps a raised
  sheet back down (full → half → peek), and opening a marker no longer forces
  the sheet back up on the next poll after you have lowered it.

## 0.9.1 — 2026-08-31

- Home Assistant add-on config: drop keys that only restated HA defaults
  (`startup`, `ingress_port`, `ingress_entry`) and the unused `map: [config:rw]`
  mount — the add-on keeps its database in `/data` and takes all configuration
  via `DRONEVIS_*` env vars, so it never touches `/config`. Clears the
  add-on linter errors; no behaviour change.

## 0.9.0 — 2026-08-31

A large parsing / architecture / UI pass. Bundles what was developed as
Phases 1–4.

### Parsing & data
- **Threat sub-types.** The taxonomy moved to a single table in
  `dronevis/parse/threats.py`; cruise and ballistic families now resolve to
  specific types — `banderol`, `kalibr`, `x101`, `x22`, `cruise_missile`,
  `kinzhal`, `iskander`, `ballistic` — with a "specific beats generic within a
  family" rule. 14 filterable types in total.
- **Nationwide gazetteer.** `dronevis/geo/data/gazetteer.seed.json` is the
  curated source; `scripts/build_gazetteer.py` merges GeoNames (towns and
  raion centres, ~1,600 places) into the generated `gazetteer.json`. Cyrillic
  display names are picked by transliteration similarity; oblast is assigned
  by nearest seed centre. Added local street/district nicknames for Mykolaiv,
  Kharkiv and Zaporizhzhia.
- **All-clear handling.** "відбій / чисто / пролетів повз" near a place now
  resolves the open clusters there (`cluster.resolved_at`); resolved clusters
  drop off the map and sensors. `/api/clusters?include_resolved=1` to see them.
- **Summary-post filtering.** Daily-digest / recap posts no longer spawn
  dozens of phantom events.
- **Area by destination.** A threat counts as "in your area" if its position
  **or** its stated destination is inside the area.

### Home Assistant sensors (MQTT discovery)
- A `DroneVisualizer` device is published over MQTT discovery (auto-detects
  the Mosquitto broker add-on, or set `mqtt.host`):
  - `binary_sensor.dronevis_<type>` — one per threat type, on when a cluster
    of that type has its position or destination in your area. Attributes:
    `count`, `nearest_km`, `nearest_bearing`, `nearest_place`, `heading_to`,
    `sources`, `confidence`, `updated`.
  - `binary_sensor.dronevis_danger` — any threat type on.
  - `binary_sensor.dronevis_alarm` — on **only** for the threat types you list
    in `alarm_threats` (default `ballistic`, which expands to Kinzhal +
    Iskander + ballistic) above `alarm_min_confidence`. Attribute `message` is
    a ready-to-speak string.
  - `sensor.dronevis_active`, `sensor.dronevis_nearest_km`,
    `sensor.dronevis_last_update`.
- `blueprints/automation/dronevis_alert.yaml` — a critical-push / TTS
  automation driven by the alarm sensor.
- `GET /api/ha` returns the same snapshot as JSON.

### Architecture & code health
- **Retention.** Raw posts and clusters older than `retain_days` (default 14)
  are pruned every 6 h; SQLite `VACUUM` runs on the `vacuum_days` cadence
  (default 7).
- **`GET /api/health`.** status (`ok` / `degraded`), version, ingest lag, last
  error, DB size, row counts, MQTT connection state.
- **Incremental reparse.** `POST /api/reparse?since_hours=N` (and
  `dronevis reparse --since-hours N`) rebuilds only the recent window instead
  of wiping everything; clusters straddling the cutoff are rebuilt in full so
  trajectory chains stay intact.
- **Structured logging.** `log_format: json` emits one JSON object per line.
- **Packaging.** `pyproject.toml` now derives its version from
  `dronevis.__version__` (single source of truth). `[test]` extra added.
- **CI.** `.github/workflows/ci.yml` — pytest on Python 3.11 / 3.12 plus the
  Home Assistant add-on linter.

### Web UI / UX
- Threat chips grouped by family; a family label toggles the whole group.
- Collapsible colour **legend** in the filters drawer.
- **Freshness pill** — "updated Ns ago", turning amber then red as data goes
  stale.
- **New-threat alert** — map pulse, screen flash and an optional beep
  (🔔 / 🔇 toggle, remembered) when a new cluster appears between polls.
- **"My location"** pin (📍, geolocation, remembered); popups show distance
  and a rough ETA derived from the threat's speed.
- **Marker ↔ feed link** — clicking a map marker highlights and scrolls to its
  feed messages.
- Low-confidence clusters render dimmer; confidence shown in the popup.
- **Activity sparkline** (message volume) above the feed.
- **3-state bottom sheet** — peek → mid → open.
- **Ukrainian / English** UI toggle (EN / UK button), remembered.

### Config / options
New keys (all also settable as `DRONEVIS_*` env vars and as add-on options):
`alarm.threats`, `alarm.min_confidence`, `alarm.in_area_only`,
`alarm.active_minutes`, `mqtt.*`, `database.retain_days`,
`database.vacuum_days`, `log_format`.

### Upgrade notes
- The add-on now installs the app from the **`v0.9.0` git tag**
  (`DRONEVIS_REF` in `dronevisualizer/build.yaml`); HA will offer a rebuild.
- The SQLite schema migrates in place (adds `cluster.resolved_at`).
- MQTT sensors appear automatically once the Mosquitto broker add-on is
  installed; otherwise everything works exactly as before.
