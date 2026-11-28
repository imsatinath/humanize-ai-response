# Humanize AI Response

Make AI responses sound natural while keeping the writer’s voice and the facts straight. **Humanize AI Response** is an agent skill for editing replies, emails, status updates, and longer drafts. Use it on an answer your assistant just wrote, or give it notes to draft from.

**Before**

> Great question! I’m happy to share an update. While the dashboard is ready, it’s worth noting that Friday remains our target, assuming QA signs off by Thursday. I hope this helps!

**After**

> We’re still aiming for Friday if QA signs off by Thursday. The dashboard is ready.

The edit puts the date first and removes the filler. Friday is still a target, and QA sign-off is still a condition.

## Install

### Codex, Claude Code, Cursor, and other coding agents

Run this from the project where you want to use the skill and choose your agent when prompted. Add `-g` to install across projects.

```sh
npx skills add imsatinath/humanize-ai-response --skill humanize-ai-response
```
or
```sh
npx  --registry=https://registry.npmjs.org/ skills add imsatinath/humanize-ai-response --skill humanize-ai-response

```

For a manual install, copy the whole skill folder into your agent’s skills directory. In Codex, the project path is `.agents/skills/humanize-ai-response/SKILL.md`. Keep the `references/` folder alongside `SKILL.md`.

```text
Use $humanize-ai-response to make this update sound natural. Keep the dates and commitments as written.
```

### ChatGPT and Claude

Get `humanize-ai-response.zip` from a release or build it using the command below. Upload the ZIP from **Plugins → Skills → Add skill** in ChatGPT, or from **Customize → Skills** in Claude. Upload availability depends on your account and workspace settings.

```text
Use Humanize AI Response to revise your last reply. Keep the facts and make it sound like something I’d actually send.
```

### Chat apps without skill support

Paste the contents of `PROMPT.md` into a chat, then give the assistant your draft or notes. The prompt includes the editing rules, so the chat app only needs to accept text. Paste it again when starting a new chat, or save it in reusable instructions if the app supports that.

### Build the release files

Run this from the repository root with Python 3.9 or newer.

```sh
python3 scripts/build-release.py
```

The script builds `dist/humanize-ai-response.zip` and `dist/PROMPT.md` from the same skill files. Attach both files to a GitHub release when publishing.

## What makes it different

These examples show the edits the skill is designed to make.

### It answers the part the draft missed

Someone asks if the export is ready and where to get it. The notes say it’s in **Billing → Exports**.

**Draft**

> Yes, the export is ready.

**Edited reply**

> Yes. You’ll find it under Billing → Exports.

The draft already sounds natural. The edit makes it useful by answering the second question. If the notes leave out the location, the skill flags the gap.

### It checks whether the reply claims too much

The support record shows that a ticket was filed and a response is still pending.

**Draft**

> We’ve resolved the issue and will send you an update tomorrow.

**Edited reply**

> We’ve filed a support ticket and are waiting for a reply.

The edited reply describes the action that actually happened and gives the current status.

### It can move the decision to the top

**Draft**

> We checked the staging logs and found no errors. The vendor’s next update is due at noon. Production still times out, so we’re holding the release.

**Edited reply**

> We’re holding the release because production still times out. Staging logs showed no errors, and the vendor’s next update is due at noon.

Each fact stays in the reply. The release decision comes first so teammates can see what to do.

### It can leave a good reply alone

**Draft and edited reply**

> yep, got it. give me 10 and i'll send the link.

For the right Slack thread, the reply already sounds like the sender and tells the reader what to expect. The casing and cadence serve that voice.

## Use it

| Task | Example prompt |
| --- | --- |
| Revise | “Use Humanize AI Response to edit this Slack reply. Keep my tone and give me a version I can paste.” |
| Audit | “Use Humanize AI Response to audit this update. Quote the lines you’d change and explain why.” |
| Draft | “Use Humanize AI Response to write a customer reply from these notes. Keep the timeline tentative.” |
| Create a voice profile | “Use Humanize AI Response to describe my writing style based on these three examples.” |

Ask for a **light edit** to clean up a few lines or a **structural edit** when the order of ideas is the problem. Include a writing sample from the same channel if you want the result to sound more like you. In Codex, name the file and ask for an in-place edit when you want changes on disk.

## How it works

1. Identify what the reader needs and what the user asked the reply to cover.
2. Track the source facts, claims, caveats, and commitments.
3. Make the smallest edit that solves the problem. Move ideas when their order gets in the way.
4. Compare the revision with the source and repair any changes in meaning.

The skill uses supplied writing samples to match cadence, formality, and word choice. For a long or sensitive edit, it tracks individual claims so that uncertainty, attribution, and conditions survive the rewrite. The bundle includes 34 editing rules with examples and exceptions.

## Evaluation

The repo includes 18 evaluation cases with pass criteria for incomplete answers, unsupported claims, unnecessary edits, and protected Markdown content. The examples above illustrate intended behavior. The repo has yet to publish a head-to-head comparison.
