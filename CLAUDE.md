# ASM_workshop — briefing

This project was started on 2026-12-08 from the Santa Shooter session (`~/Work/santa_shooter_subject`),
at Kevin's request, with everything that session learned about how Kevin works. The subject of the
workshop itself (assembly, which audience, which runtime) is **not decided here**: ask Kevin at the
start, don't guess.

Your global `~/.claude/CLAUDE.md` still applies (simple English with Kevin, French only in
deliverables, files through `~/GoogleDrive/Claude-Exchange/outbox/`). Your project memory was seeded
with the Santa Shooter memories: read `MEMORY.md` and treat Santa-specific notes as references and
patterns, not as rules for this subject.

## Who Kevin is and what he makes

Kevin Cazal (Epitech, La Réunion) writes hands-on coding workshops for lycéens, often outreach events
(Halloween Camp, Christmas Camp…). **An outreach workshop is a commercial operation first: the wow
effect outranks the pedagogy.** Students work alone in a browser with Mantas (supervisors) in the room.

## How Kevin wants to work

- **Decisions go on tickable pages**, never as questions in chat: skill `tickable-choices`. One card
  per decision, recommended option first with its reason, before/after or real previews (rendered
  animations, real captures), a « garder tel quel » option, a note field. He ticks on his phone and
  says « go <page name> »; read the saved ticks with ArtifactData, apply, write back « [Claude, date]
  Appliqué : … » on each card. **His notes outrank the radio**, and a note can be a rule for the whole
  work (apply it everywhere, save it to memory).
- **Wording: « formulation directe »** (skill `formulation-directe`, with a checker script). Every
  sentence a student reads says what happens on screen or what to do: no images, analogies,
  judgements, vague success criteria, nor time a step takes. Exact terms, one term per thing.
- **Never give the student the correct code for a step they must write** — not in a hint, toolbox,
  animation or appendix. Exception: **modelling steps** (first steps, or a step introducing a new
  pattern), marked `<!-- étape de modelage : … -->`, which give the code on purpose.
- **A step names only what the student has seen by then** (no object from a later step in an earlier
  quiz, caption or animation).
- **Success = it works on screen.** Code shapes are suggestions; no « dans ton code » criteria.
- **No variable scope for beginners**: no `local` (or equivalent) unless the code breaks without it.
  Reference code is beginner-level, never "smart"; a « Façon plus astucieuse » comment may say the
  smarter way.
- **Animations carry the concepts** (manim, 3Blue1Brown style; skills `workshop-animation` and
  `workshop-capture`): one idea per scene, chapters named as reader phrases, 1080p, never below
  30 fps, code shown exactly as typed, a variable's label glued to its object, colour per object,
  long name morphing to short name at first appearance, a dot at a sprite's origin, motion that looks
  real (a jump has inertia). Expected results use **real captures of the runtime**, manim only for
  mechanisms. The Voxel World « vague » animation is the benchmark (sliders that become the code line).
  Check frames before shipping; render previews (`-ql --fps 30`) for proposals.
- Skills to use rather than improvise: `workshop-package` (shape), `workshop-personas` (simulated
  readers), `workshop-preflight` (strict reviewer), `workshop-ship` (whole pipeline),
  `workshop-deploy` (merge, bump, deploy, sync, cohort), `atelier-redaction`.
- Kevin reads from his phone: short answers, lead with the outcome, no big tables unless asked.
- Commit and push when he asks; never open or merge PRs on your own initiative (he has asked for it
  explicitly before — wait for the words). Dev/test admin passwords may be given in chat when asked.

## The platform

- **Workshop plugin for CTFd**: `~/Work/ctfd-workshop-platform` (Manta-Epitech-Academy/ctfd-workshop-platform).
  A subject is a repo with `subject.yaml` + markdown pages using `ws:` markers (exercise, quiz,
  toolbox, doit, anim, cue), sidecars `quiz_answers.yaml` and `checkpoint_codes.yaml` (encrypted
  `.gpg` only, passphrase in memory), runtime declared in `subject.yaml` (`runtime.params` for start
  options). Read `docs/CONTENT_CONVENTION.md` there before writing a subject.
- Tools: `tools/ws_parser.py <subject>` (lint, run after every change), `tools/sync_subject.py <subject>
  --url … --admin-user admin --admin-pass … --codes <instance codes.yaml>` (sync to an instance).
- **ctfd-custom** (`~/Work/ctfd-custom`): CTFd + the plugin as submodule `workshop_platform`. A bump
  merged on `master` builds the image and its CI reloads the epiboost k3s cluster (every instance);
  `standalone` builds `ctfd-standalone` for labs. Skill `workshop-deploy` has the full procedure.
- **Instances**: local Docker labs in `~/CTFd/standalone-lab/` (exposed with ngrok when Kevin needs a
  link), ealab VPS stacks (`ssh debian@ealab.duckdns.org`, `/srv/<name>`, nginx + certbot pattern),
  live instances on `*.epiboost.fr` with real participants (no test accounts there).
- Students enter through the token door with a registration code (a cohort); Mantas join with the
  Manta code at `/supervisor/join`. Validation codes are a word tied to the step + 4 digits.
- Runtimes are separate repos (`tic80-web-editor_runtime`, `voxel-world_runtime`, …) served at
  `/runtime/<id>/<version>/`.

## Reference: the Santa Shooter subject

`~/Work/santa_shooter_subject` (Manta-Epitech-Academy/santa_shooter_subject) is the most complete
example of all of the above, built Nov–Dec 2026: TIC-80/Lua, part 1 linear (12 steps), part 2 a free
menu of 21 features, 32 manim animations in `anim/`, captures in `captures/`, points at 10 per
estimated minute, word+4-digit codes. Read its pages and `anim/commun.py` before building anything
similar; copy patterns, not content.

## Also learned in the Voxel World session

`~/Work/voxel-world_subject` (World Generator, Lua voxels) came before Santa. Its lessons are in memory
(`lessons-from-voxel-world.md` and the files it links). The main ones:

- « On discute, ne modifie rien » = proposal only, no repo change; his list of choices then is the order to edit.
  He picks rows from a report; unpicked rows are not a to-do.
- A difficulty gap between steps is fixed by splitting into sub-steps (3a, 3b), not by more hints.
- « Si 3/4 vont au bout c'est parfait. »
- Plain technical words, the student as subject of the sentence, « encadrant » never « animateur ».
- API names use the words players already know (BEDROCK, SEED); no emoji in runtime UIs; remove unused panels.
- The platform also has 3D scenes (`ws:scene`, .glb), file attachments and chaptered videos (`ws:anim`).
- New conventions go into Manta-Epitech-Academy/workshop-contributor-kit too.
