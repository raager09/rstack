# Design discovery: settle the direction before building

Act like a creative director in a first meeting. Learn what the project already says, then ask only about the few visual decisions that would change the result and that you cannot answer yourself. A good round takes the user a minute and leaves a brief that research, art direction, implementation and review all follow.

## When it runs
| Mode | Behavior | Selected by |
|---|---|---|
| Automatic (default) | One round of 3–5 questions. Follow up only when an answer opens a consequential fork. | Substantial new design, original identity or major redesign |
| Comprehensive | Up to three rounds, with contrasting directions shown before committing | "Go deep", "ask me more", or a brand or flagship launch the user wants to steer |
| Skip | No questions. State assumptions in the brief and proceed. | "Just build it", "no questions", "you decide" |

Bypass discovery without comment for:
- local edits, refinements, preserve, audit, extract and research modes;
- tasks whose visual direction is already specified, such as a detailed brief, an approved design file, or a reference to match;
- tasks where the user has delegated creative decisions.

Bypassing discovery still allows a direct question about a missing fact the work depends on, such as a price, a photo set or a booking method.

When half the decisions are known, ask only about the rest. When none remain open, skip the questions and show the brief. The mode applies to one request. A standing preference such as "never ask me first" is stored only as a confirmed [scoped preference](scoped-preferences.md).

Do not ask the user anything when no human can answer: headless or non-interactive runs, scheduled tasks, or a subagent without user access. Continue with recorded assumptions and list them in the delivery. The parent agent owns discovery; delegated specialists receive the brief.

## 1. Read before asking
Build a ledger of what is already decided. Check these sources, listed in the precedence order of the [project design system](project-design-system.md):
1. The request and its attachments, then earlier answers in this conversation.
2. `DESIGN.md`, project instructions and non-negotiable constraints in `rstack.config.json`.
3. Matching confirmed preferences: the project's `.rstack/taste.json`, then `~/.rstack/taste.json` only if the user has authorized personal taste lookup.
4. The profile and direction cues in `rstack.config.json`.
5. Existing UI, tokens, brand assets and content (real photography, product renders, copy length, data shape).
6. Outputs from companion planning skills, such as a spec or PRD.

Each item is confirmed, observed (present in the work but not approved as a rule) or open. Never ask a question whose answer is already in the ledger. If a source conflicts with the request, ask about that conflict instead.

## 2. Choose the questions
List the open decisions and rank each by three things: how much of the design it changes, how uncertain it is from the evidence, and how expensive a wrong guess would be to undo. Ask the top 3–5. These decisions usually rank high:

- **Image carrier:** what carries the page. Supplied photography, a product render, procedural graphics, illustration, the data itself, or type alone. This changes sourcing, layout and budget more than any style choice.
- **Register and ambition:** how loud the concept should be. Ask in plain words that map to the [art direction](art-direction.md) ladder: plain and functional (Utility), quietly considered (Refined), one memorable idea (Signature) or a staged experience (Cinematic). The answer sets the brief's ambition level and the `expression`, `motion` and `depth` cues.
- **Perception:** what the audience should believe within five seconds, phrased in the product's terms. For example: "a lab you trust with samples" or "a label with taste".
- **Equity:** which existing names, colors, marks or layouts must stay, and which the user wants broken.
- **Ground and color:** light, dark or mixed. Neutral or chromatic. Ask only when the content or brand leaves it open.
- **Reading mode:** scanned at a glance, studied at length or operated all day. Map it to `density` and type scale.
- **Anchors:** one product, site or object they admire and one they want to avoid, and the quality each stands for.

Skip low-consequence choices you can decide and show in a render, such as button radius, a specific typeface or icon style.

### How to write a question
Ground each question in this project's content, name the visual consequence of each option, and include a recommended default so skipping costs nothing.

- **Weak:** "What style do you like? Modern / minimal / bold."
- **Strong:** "Your catalogue has about 40 studio shots on white. Should the home page be led by (a) those shots as a dense gallery, (b) one editorial hero shoot you would supply, or (c) type and small product crops until the visitor filters? Recommended: (a), because the shots exist and buyers compare."

Give 2–4 options that differ in staging or surface, not only in adjectives. Always accept a custom answer. Offer "you decide" whenever the agent can make the call.

### Follow-up rounds
Ask again only when an answer reveals a new consequential fork, for example "we have no photography", which opens render versus illustration versus type. Automatic mode allows one short follow-up of 1–2 questions. Comprehensive mode allows up to three rounds in total. Do not re-ask a question the user skipped unless it now blocks work.

## 3. Show contrasting directions when it helps
Show directions when the visual language is open and words would be ambiguous. Present 2–3 directions named by their idea, not by a style label. Make them differ in staging or surface: scene-led versus type-led, light versus dark ground, or a gallery versus a single object. Use sources in this order:
1. Local material at no cost: the matching [aesthetic profiles](aesthetic-profiles.md), the relevant [visual studio](visual-studio.html) study and the [specimens](specimens/README.md).
2. Public sites, inspected now and labeled as such under [research evidence](research-evidence.md).
3. Mobbin, only within the [research provider](research-providers.md) consent and budget.

For each direction, say what it borrows and what it would look like with this project's content. Present a link only if you have actually viewed the page. Do not spend paid calls before the user has opted into research.

## 4. Ask through the host
Detect a question tool from the tools actually exposed; never assume one from the host name.

| Host | Native capability | Use |
|---|---|---|
| Claude Code | `AskUserQuestion` | Up to 4 questions per call, 2–4 options each, free-text "Other", optional multi-select and previews. Put the recommended option first, labeled. Send a fifth question in a second call or in prose. A "you decide" option counts toward the four. Use previews, which work on single-select questions only, for small layout sketches of each direction. |
| Codex | `request_user_input` in Plan mode; other modes vary by version and configuration | Use it when it is exposed. If the call returns before the user has answered, treat the question as unanswered and do not build on it. |
| Antigravity | `ask_question` | Multiple-choice options. The interface adds its own write-in choice, so do not add an "Other" option. Ask open-ended questions, such as anchors, in prose. |
| Other hosts, or none detected | Chat | Ask in prose, in the conversational format below. |

Conversational format: numbered questions with lettered options and the recommended option marked. Close with a line such as: *Reply like `1b, 2 skip, 3: warmer than that`, answer in your own words, say "you decide" for any of them, or "just build it".*

## 5. Read the answers
- **A choice or several choices:** confirmed.
- **Custom text:** interpret it, and restate the interpretation in the brief.
- **"You decide":** delegated. Decide it and say why.
- **Skipped:** use the recommended default and mark it as an assumption.
- **A free-form answer to everything at once:** map it onto the questions and do not re-ask what it covers.
- **"Just build it":** stop asking. Treat any unanswered question as assumed.
- **Contradictions,** such as "minimal" plus "lots of motion": name the tension once, propose a resolution and continue.

## 6. Write the creative brief
Keep it to about 15 lines and mark each line [confirmed], [assumed] or [delegated]:

- **Audience and moment:** who looks, where, for how long and in which reading mode. Visual relevance only.
- **First five seconds:** what the viewer sees and believes.
- **Ambition:** the level from the [art direction](art-direction.md) ladder, and the answer that set it.
- **Visual thesis:** one sentence.
- **Image carrier and sourcing:** supplied, rendered, procedural or none.
- **Type voice and color/ground.**
- **Composition and pacing:** the opening, how the middle varies, and the narrow-screen order.
- **Signature device:** the one idea that cannot move to a sibling product.
- **Motion budget.**
- **Direction cues:** profile and the relevant dimensions from [visual direction](visual-direction.md).
- **References:** each with its evidence label and the principle that transfers.
- **Omissions:** the defaults this design refuses.
- **Acceptance criteria:** visible checks.
- **Open facts:** missing assets, copy or data the design depends on, and the placeholder used meanwhile.
- **First renders:** the two arrangements to compare first, as described in the main skill's visual-direction step.

Answers settle direction, not craft. Still work out the measurable details the medium needs, such as type size at viewing distance, contrast on the chosen ground and pixel scale for the artwork. Write the brief in the user's terms, without rstack's internal vocabulary. Never invent figures, such as audience shares or counts; record unknowns under open facts.

In Skip mode, derive each assumption from the project's content and audience. Anti-pattern lists are review checks, not identity choices. A serif or a cream ground is wrong only when the subject makes it wrong.

Show the brief in two or three sentences, or in full on request, then start work. Do not wait for approval unless an answer changed the scope. Save it as `DESIGN.md` or a preference only with explicit permission, following the [project design system](project-design-system.md) write lifecycle.

## 7. Use the brief downstream
Each brief line sets a later decision. Do not re-decide it from scratch further down.

| Brief line | Sets | Read |
|---|---|---|
| Ambition | How much custom imagery, motion and finish the page gets, top to bottom | [Art direction](art-direction.md) ambition ladder |
| Perception, anchors, open questions | The 2–4 references and the question each one answers | [Visual research](visual-research.md), [research providers](research-providers.md) |
| Thesis, signature, omissions | The derived signature and the kit test | [Art direction](art-direction.md) |
| Composition and pacing | Section shapes and the narrow-screen order | [Art direction](art-direction.md) page sequence |
| Audience and moment, type voice, direction cues | Type roles, scale and density, and the profile | [Visual grammar](visual-grammar.md), [aesthetic profiles](aesthetic-profiles.md) |
| Image carrier | The medium, its cheapest faithful technique, material and light | [Visual assets](visual-assets.md), [graphics](graphics.md), [WebGL and 3D motion](webgl-motion.md) |
| Motion budget | Which motion techniques are in scope, and the motion character | [Motion](motion.md), [motion taste](MOTION-TASTE.md) |
| Acceptance criteria | The review checks | [Design review](design-review.md) |

- Explorations differ along the decisions the brief leaves open, never against confirmed ones.
- Review checks the render against confirmed lines and acceptance criteria. When an assumed decision becomes visible in the first render, point to it so the user can swap it cheaply.
- A later change that contradicts a confirmed decision needs the user's agreement.
- Confirmed feedback can become a scoped preference through `/learn-taste`, never automatically.

## Boundaries
Discovery covers appearance only: perception, imagery, type, color, composition, motion and craft. Leave target market, positioning, pricing, feature scope, requirements, user stories, metrics, information architecture beyond visual hierarchy, and stack choices to the user's workflow or companion skills, such as gstack office hours and plan reviews, pstack, or Matt Pocock's grilling and to-spec. Use their outputs as inputs. If a missing product decision blocks the visual work, name it in one line and point to the companion. Do not interview the user about it.

See [discovery examples](design-discovery-examples.md) for worked rounds in contrasting domains.
