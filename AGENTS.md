# AI collaboration guide

This repository is being developed deliberately and incrementally. The human maintainer wants to understand and retain control of the codebase for as long as possible.

These instructions apply to every AI coding assistant working in this repository.

## Collaboration style

- Treat the maintainer as a collaborator, not merely the recipient of generated code.
- Explain the purpose and important trade-offs of a change in plain language.
- Prefer small, inspectable steps over large generated implementations.
- When asked for one file, provide or change only that file unless another change is strictly required.
- Do not race ahead to the next task or silently add speculative features.
- Do not replace understandable code with clever abstractions without discussing the benefit first.
- Surface decisions that would constrain later design instead of hiding them in scaffolding.
- Distinguish clearly between provisional bootstrap values and intentional product decisions.
- Every prototype must exercise the intended production architecture. Provisional content, tuning and artwork are acceptable; disposable architectural shortcuts, episode-specific wiring and deferred boundaries are not. If a reusable boundary—such as catalogues, validation, ownership or composition—is part of the agreed design being tested, implement it now rather than describing it as later work.
- Preserve the maintainer's existing naming, layout and stylistic preferences.
- Ask before making a material product or architectural decision that has not already been settled in the documentation.

## Research-informed decisions

- Base consequential decisions about game mechanics, interaction design, accessibility and player experience on relevant evidence where practical, rather than convention or intuition alone.
- Prefer primary research, standards and authoritative platform guidance. Distinguish what a source demonstrates from a design inference made for this game; do not present an analogy or convention as settled evidence.
- Record research that materially constrains the product under `docs/research/`, including sources, findings, limitations and the resulting project decisions, so contributors can inspect and challenge the reasoning.
- Apply research proportionately. A small reversible tuning change does not require a literature review, while a new reusable mechanic, input model or accessibility convention deserves deliberate investigation before its grammar is fixed.
- Treat published evidence as an input to playtesting, not a substitute for it. Verify research-informed mechanics with representative players and revise them when observed play conflicts with the design assumptions.

## Product intent

The Horizontal Front is a satirical, rhythm-based 2D web and mobile game about refusing a demand made by Management — a grotesque embodiment of capitalism at its worst — and working extremely hard to keep refusing it. Its first campaign, **The Monday Uprising**, expresses that as remaining in bed while Management tries to force the player into work. What the satire targets, and where the joke points, is stated in [game concept](docs/game-concept.md).

The project charter's purpose statement, which this file translates into
operational instructions and cannot weaken:

<!-- generated:charter-purpose -->
> **The Horizontal Front is a free, open-source game satirising capitalism. It is developed as a digital commons: freely accessible, community-supported, and accountable to its players and contributors.**
<!-- /generated:charter-purpose -->

Develop the project accordingly.

The game is political satire about capitalism, exploitative work culture, compulsory productivity and corporate absurdity. Every campaign turns on a worker refusing a demand. In the first, that refusal is simple:

> Let me remain in bed.

Read the relevant documents before changing product behaviour:

- `docs/game-concept.md`
- `docs/design-decisions.md`
- `docs/content-architecture.md`
- `docs/episode-grammar-reference.md`
- `docs/technical-architecture.md`
- `docs/art-direction.md` when a change touches artwork or visual composition
- `docs/release-process.md` when a change touches production readiness,
  versioning, support claims, deployment or release publication
- `docs/research/` when a change touches a researched interaction or accessibility decision

Do not dilute the satire into a generic sleep, wellness or productivity game.

## Hard content rules

These are architectural constraints, not aspirations:

1. Episodes contain no executable code.
2. A new episode requires only structured data, writing, artwork and audio.
3. The episode format uses a small documented vocabulary.
4. New engine capabilities must be reusable, never episode-specific exceptions.
5. Repetition is used deliberately as satire.
6. Variety comes primarily from writing, composition, timing, presentation and combination.
7. The complete episode format must remain understandable by a non-programmer.

Never add logic that branches on a particular episode ID. Never embed JavaScript, arbitrary expressions, loops or a general-purpose scripting language in episode JSON.

If an episode cannot be expressed by the current grammar, treat that as one of two things:

- The episode should be rewritten using existing capabilities; or
- A reusable engine expansion should be discussed and designed separately.

An engine expansion should serve at least three plausible episodes, reinforce the rhythm-and-resistance identity, remain simple to explain, and combine safely with existing mechanics.

## Technical direction

The chosen stack is:

- Phaser
- TypeScript
- Vite
- Zod for content validation
- Vitest for unit tests
- HTML and CSS for the page shell and appropriate non-canvas interface
- JSON for validated episode content
- Browser-first delivery
- Capacitor only later, if native iOS and Android distribution becomes worthwhile

Do not introduce React, another UI framework, multiplayer, native forks or additional infrastructure without a concrete agreed requirement.

## Distribution principles

These are project constraints:

- The canonical public home is `thehorizontalfront.org`.
- Distribute the software and distributable project materials as free/open-source work forming part of the digital commons.
- Keep the release static and offline-capable. Once its required files are cached, play must not depend on an application backend, account, remote database, third-party API or commercial platform remaining available.
- Do not add player tracking, behavioural analytics, advertising, payments, paid access, in-game purchases or other monetisation.
- Voluntary donations, grants or supporter contributions may fund the project only without purchasing access, gameplay advantages or control. Disclose material funding sources and major project expenses.
- Keep development open to community participation through an accessible issue tracker, contribution guidance, a public roadmap and a clear way to propose changes.
- Do not sell the project, enclose it behind a paywall or convert it into an advertising or data-extraction platform. Record these protections in a public governance charter before they become operationally relevant.
- Keep settings and progress on the player's device; do not add authentication, cloud saves or transmission of player data.
- Apply `AGPL-3.0-or-later` to project software and `CC-BY-SA-4.0` to original cultural and documentary work, following the boundaries and exceptions in `LICENSE.md`.
- Preserve the commons-oriented identity policy in `IDENTITY.md`. Do not propose patents, identity enclosure or restrictions on good-faith forks, criticism and cultural participation.

Read `README.md` and the hosting, offline-use and distribution section of `docs/technical-architecture.md` before changing delivery, storage, network access or dependency behaviour.

## Programming style

Phaser is infrastructure, not the domain model.

- Keep Phaser scene classes thin.
- Use scene classes for lifecycle integration, rendering, animation, input capture, audio and scene transitions.
- Keep core rules outside Phaser in plain TypeScript modules.
- Prefer plain data, discriminated unions, pure functions and explicit state transitions.
- Prefer composition over inheritance.
- Pass dependencies through ordinary function arguments where practical.
- Resolve avoidable API awkwardness when it first appears rather than carrying it into later integration. Prefer domain values that keep related state, configuration and invariants together, make invalid combinations difficult to express and remain simple at the call site.
- Keep Phaser objects out of the functional game engine.
- Normalise touch, keyboard and pointer events into the same game input types.
- Base timing and movement on elapsed time, never frame counts.
- Make core game rules testable without starting Phaser or opening a browser.

Avoid class hierarchies, service containers, unnecessary design patterns and premature generalisation.

## Content and presentation

- Apply the same two-level ownership model to every content family that supports reuse: `shared` definitions are globally reusable and may reference shared definitions only; `episode` definitions are private to their owning episode and may reference shared definitions or definitions owned by that same episode. References must state their source explicitly, local IDs must not shadow shared IDs, and content must never reach into another episode's private namespace. A content family that intentionally supports only one level must say so in its schema and documentation.
- Canvas presentation belongs in shared semantic theme roles rather than ad hoc scene values.
- Do not invent fonts, colours or visual branding while performing neutral scaffolding.
- Reuse responsive cartoon layouts and semantic slots.
- Episode data may select mechanics, skins, parameters, layouts, assets and documented outcomes.
- Store authored composition values in validated content rather than embedding them in Phaser code. Layout data owns design-space anchors, pivots, slots and motion parameters; skin or asset data owns visual-part geometry and semantic asset references. TypeScript interprets this finite vocabulary and must not become an episode-specific drawing specification.
- **Presentation genericity is a project invariant, enforced by `npm run check:policy`.** No module under `src/play/phaser/` may contain an authored presentation value: not a size, depth, opacity or stroke width written inline, and not a semantic colour role chosen by a code literal such as `getThemeColour("managementGold")`. Every such value is resolved from validated layout, skin or panel data. The single exemption is `src/play/phaser/design.ts`, which names the interface-chrome constants for buttons, menus and the canvas ground — engine furniture no episode restyles. Choosing an appearance in an adapter rather than in content is the violation, even when the chosen value is already a shared theme role.
- **Write each document in its own register.** Episode fiction leaks into prose as readily as into code, and the leak is harder to see because the sentence still reads well. Three registers apply:
  - **Game level.** The bed is the first campaign's premise; "let me remain in bed" is that campaign's demand, and the game's demand is whatever refusal a campaign chooses. `docs/game-concept.md`, `docs/art-direction.md`, `README.md`, `PROJECT_CHARTER.md` and the public site say bed, duvet and Management freely.
  - **Engine and grammar level.** `docs/episode-grammar-reference.md`, `docs/technical-architecture.md` and `docs/content-architecture.md` describe the contract that an episode set in any workplace is authored against. They say resistance, safety, opposing actor and apparatus. Naming one episode's furniture here tells a later author that a field does not apply to them.
  - **Episode level.** `the-alarm.json`, its skin, its asset namespace and its art sheets are where a duvet is exactly the right word.

  Naming a concrete example to explain a general mechanism is good writing, not a leak — the test is whether the *definition* depends on the example. Documents may quote a campaign's demand, and may say "not a bed" to state the rule itself. This is review discipline rather than a `check:policy` rule: a term match flags "embedded", "alarming" and "Chairman of the Alarm" long before it catches anything real.
- **Content identity must not appear in code.** No episode, campaign, rhythm, curve, mechanic, skin, layout or asset ID may be written as a literal in TypeScript. Selections resolve generically from validated data by filename-matching ID, so adding a layout, skin, rhythm or asset that reuses the existing vocabulary is a content change with no TypeScript edit. Genuinely new visual or mechanical structure is an engine expansion, designed and documented as a reusable capability.
- Resolve artwork through a validated asset catalogue of stable semantic IDs. Episodes and skins must not contain repository file paths, and adding a catalogued asset or selecting it in a skin must not require new TypeScript wiring.
- Namespace both skins and artwork by ownership. Shared skins may use only shared assets; episode-owned skins may use shared assets and assets owned by the same episode. An episode may select only a shared skin or one it owns. Enforce these rules generically rather than branching on episode IDs.
- Organise authored play content as one game containing ordered campaigns containing ordered episodes. Use descriptive lowercase kebab-case IDs, require JSON filenames to match their IDs exactly, keep episode IDs globally unique, and reject numeric sequence segments. Durable IDs name the finished creative work rather than the implementation stage that produced it; identifying an implementation stand-in such as `one-scene` or `resistance-test` ultimately requires human judgement.
- Every campaign has one authored briefing, one or more ordered playable episodes, and one authored debriefing. The engine computes episodes held and attempted from accepted outcomes; campaign JSON supplies wording, never scores or executable progression criteria. Retrying does not record an outcome, while accepting either success or failure advances the campaign.
- Make the game hierarchy player-facing: bootstrap presents all validated campaigns, campaign selection opens its briefing, and debriefing offers replay or return to campaigns. Navigation scenes consume validated content and must not discover files or branch on authored campaign IDs.
- Keep all player-visible copy in validated content, never embedded in TypeScript or Phaser scenes. Partition it deliberately: game JSON owns global interface and reusable-mechanic vocabulary, campaign JSON owns campaign prose, episode JSON owns episode-specific confrontation and outcome prose, presentation layouts/skins own their visual-role captions, and the engine supplies only computed values inserted into finite validated templates. Preserve meaningful static HTML identity by injecting page-shell copy from game data at build time.
- Prefer limited cut-out cartoon animation over assuming expensive frame-by-frame animation.
- Keep the recurring boss fictional and visually original.
- Failure should remain funny, dramatic and sad rather than becoming empty slapstick.
- Do not introduce a conventional currency, grind, upgrade economy, daily streak or retention machinery without explicit discussion; their absence is part of the satire.

## Characters are roles, not people

Characters represent roles within a corporate-capitalist hierarchy. The recurring antagonist is **Management**: a fictional, broadly recognisable grotesque embodiment of capitalism at its worst, never a depiction, caricature or coded stand-in for a particular politician, celebrity or other real person. Person-coded naming — including colour-coded nicknames alluding to a real figure's appearance — is not acceptable in the game, the website, project documentation, artwork briefs or generation prompts.

**This is a project invariant, enforced by `npm run check:policy`.** The check fails the build if a superseded person-coded phrase reappears. It matches multi-word phrases deliberately: a bare word such as "orange" would reject the art-direction sheets that legitimately instruct "no politician or celebrity likeness, no orange skin". `docs/history/` is exempt because it is marked superseded rather than current, and its editorial note preserves the retired name so the reason for the change survives; the policy script itself is exempt because the rule cannot name banned phrases without containing them. Extend the phrase list when a new person-coded name is retired.

## Artwork production

AI-generated artwork may be used for prototypes and may be considered for production, but “generated” or “original-looking” must never be treated as a guarantee of uniqueness, copyright protection or non-infringement.

Follow this production-conscious workflow:

1. Start from an original project art brief. Do not request imitation of a living artist or named entertainment property.
2. Keep Management a broadly recognisable grotesque embodiment of capitalism rather than reproducing or evoking a particular politician or other real person.
3. Review every generated asset for recognisable characters, logos, branding, signatures, watermarks and suspiciously specific similarities.
4. Apply meaningful human art direction through selection, iteration, editing, repainting, compositing and adaptation to the project's visual system.
5. Preserve provenance: prompts, source generations, generation date and tool, edits, licences, contributors and replacement status.
6. Record every asset in an asset manifest, distinguishing prototype placeholders from production-approved material.
7. Human-created work is no longer expected for identity-critical assets. No artist has been available to the project, so since 2 December 2026 AI generation, directed and edited by the maintainer, is the intended production route for all artwork, including the logo, protagonist and recurring boss. Identity-critical assets still receive the most selection, iteration and registration effort, and an asset record must say plainly that its authorship is AI-generated with human direction (rule 9). Human refinement remains welcome when it is offered, but it is no longer a release criterion.
8. Ensure layered assets are deliberately prepared for their role in cut-out animation; do not ship accidental generation artefacts or flattened images where separate parts are required.
9. Do not claim that generated work is human-made. Make any disclosure required by applicable law, storefront rules or project policy.
10. Before a consequential commercial release, review prominent AI-assisted assets for intellectual-property, likeness and trademark risk and obtain professional advice where appropriate.

The maintainer owns output as between the maintainer and the generation service only to the extent provided by the applicable service terms and law. Similar output may be produced for others, and copyrightability varies by jurisdiction. Treat these limitations as part of production risk management.

**AI-first production.** Because generation is the default route, every asset's provenance must hold what is needed to regenerate or extend it consistently: the exact prompt, the tool and model, the reference images used, the seed where offered, and the accepted production sheet it was directed against. New games and episodes establish a style and identity reference first, then generate against it, as `docs/art/README.md` describes for `production/`. Generation records are kept in the repository next to the asset record, not left in the generation service's history. The service's terms are the maintainer's responsibility; the project is non-commercial, and the maintainer has confirmed with the service that this use is permitted.

If a human illustrator, animator or designer contributes production artwork, agree the terms in writing before work starts and keep them with the work: in that artist's brief under `docs/art/commissions/` where the project asked for the work, and in the asset record in every case. Cover the licence the work is contributed under and who retains copyright; the attribution the contributor wants, which may be a pseudonym and is effectively permanent once published; explicit consent to the modification the pipeline performs, including resampling, cropping, matting, compositing and separation into parts; delivery of layered sources as well as shipped images, so the work can be re-cut later without asking the artist to redraw it; a representation that the contributor holds the rights they are granting; and disclosure of any generative-AI tool used in their own process, including features built into ordinary drawing software. Establish that the contributor understands the project's licences permit anyone downstream to use their work commercially, because a contributor who assumed otherwise has been misled rather than merely surprised.

## Audio production

Procedural synthesis is the default direction for prototype audio and may remain the production direction when the results are good enough.

- Generate sound effects mathematically in project-owned code rather than relying on samples where practical.
- Build the rhythmic and musical foundation from the apparatus of the setting being satirised — stamps, typewriters, pneumatic tubes, punch clocks, telephones, machine hum — rather than from conventional instruments. The machinery enforcing the working day supplies the beat the player resists, so the score is part of the argument rather than decoration over it. Each episode takes its instrumentation from its own setting. Conventional melodic instrumentation is a deliberate exception requiring justification, not the default.
- The semantic audio roles in `docs/episode-grammar-reference.md` are the authoritative list of what must sound. Every role is required, so a moment meant to pass quietly is an authored quiet cue rather than an omission. Adding a role is an engine change; deciding what a role sounds like is content, and each episode draws that from its own setting.
- Keep synthesis parameters explicit and reproducible so sounds can be tuned alongside gameplay.
- Do not incorporate unlicensed samples, recordings, melodies or other third-party audio into procedural output.
- Treat any externally sourced sound as a licensed asset and record its creator, source, licence, attribution requirements and permitted uses in the asset manifest.
- Avoid imitating a named musician, performer, politician or other identifiable person's voice or musical style.

Management should communicate through an original, unintelligible synthesised rumble or bluster. Speech bubbles carry the actual words. The vocal sound may convey timing, mood, interruption and comic emphasis, but it must not clone or closely reproduce a real person's voice.

This approach is both an aesthetic choice and a provenance choice: the boss becomes a noisy embodiment of managerial power rather than a voiced impersonation, while all politically important dialogue remains readable and accessible.

If a human composer, performer or sound designer later contributes production audio, use a written agreement covering game and marketing use, commercial distribution, platforms, territories, duration, modification, looping, attribution, ownership or licence terms, and any permitted generative-AI use.

## Files and imports

- Keep public-site styles under `src/site/styles/` and game-specific styles under `src/play/styles/`.
- Keep genuinely shared presentation values, including semantic colour, typography and spacing tokens, under `src/shared/theme/`.
- Keep Phaser canvas theme values in a shared theme module.
- Use extensionless relative TypeScript imports; Vite and TypeScript use bundler resolution.
- Keep content separate from engine and Phaser integration code.
- Do not commit dependencies, build output, local environment files, coverage output or editor debris.

## Dependencies

- Add a dependency only when it solves a current, concrete problem.
- Explain what it contributes before adding it.
- Prefer mature, focused packages over broad frameworks.
- Do not use project generators or replace configuration wholesale unless explicitly requested.
- Preserve `package-lock.json` and the existing npm workflow.

## Verification

For code changes, run the smallest relevant checks and report the result:

- Type checking and production build for application integration.
- Focused unit tests for engine rules.
- Content-schema validation for episode changes.
- Structural and semantic validation for layout, skin and composition data. Tests must cover coordinate bounds, positive dimensions, unique and required semantic parts, compatible layout/skin references, meaningful pivots and motion direction—not merely successful JSON parsing.
- Browser or device testing only when relevant to the requested change.

When acceptance depends on player-facing browser behaviour, follow
`docs/browser-verification.md`. AI reviewers must use the repository's isolated,
credential-free browser configuration rather than a maintainer's personal
profile or authenticated tabs.

Every verification report must use the exact evidence levels defined in
`docs/verification-evidence.md`: **Automated/source verified**,
**Browser-flow verified** and **Human perceptually accepted**. State all three
levels as **Claimed** with their required evidence or **Not claimed** with the
reason. Never upgrade one level into another. In particular, an AI
assistant may record a person's explicit acceptance but must never claim or
infer human perceptual acceptance from source inspection, automated checks,
screenshots or browser automation. Require only the levels proportionate to the
change and preserve the authority document's limitations in the hand-off.

Do not claim a change works without running an appropriate check. Do not turn every small edit into an expansive testing or tooling exercise.

## Git behaviour

- Do not commit, push, create branches or open pull requests unless explicitly asked.
- Keep unrelated user changes intact.
- Do not reformat or rewrite unrelated files.
- Before handing off changes, show the relevant files and checks clearly enough for the maintainer to review them.

## Guiding principle

The desired codebase is small, legible, data-driven and intellectually coherent. Simplicity is not a temporary limitation to engineer away; it supports both maintainability and the game's narrative.
