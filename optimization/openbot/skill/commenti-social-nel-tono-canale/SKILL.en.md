---
name: social-comments-in-channel-tone
description: "Writes and publishes the first social comments in the channel's tone: content-tied drafts, language of the track, a single call to action, explicit approval before publishing."
---

# Social comments in the channel's tone

## Procedure
1. **Collect the posts** (Instagram via Composio, browser only if indispensable; YouTube **only with the Composio tools, never with the browser**). For each post note URL, channel, apparent language.
   - For YouTube use the Composio accounts `youtube_amide-arauna` and `youtube_reap-fin` (alias `miPmS`).
   - If Composio returns 403/quota exhausted on YouTube, report the block to the user and do not fall back to the browser: the quota is tied to the Google API project, so re-linking OAuth does not restore it.
   - Do not open the browser for YouTube comments: it is the user's permanent rule and the comments section does not load from this IP.
   - If the connector does not cover the operation, do not improvise: check whether a suitable connector exists and propose installing it.
2. **Language of the track** from the Drive metadata indicated. Track in English → comment in English; otherwise Italian. If the metadata is missing, deduce it from text/caption and state it in the draft.
3. **Draft per post**: channel tone, concrete reference to the content, a single call to action.
   - No generic/promotional phrases (e.g. "full song on Spotify").
   - One CTA per comment only.
4. **Approval**: show the `post | draft` table and get explicit approval before publishing. For operational decisions ask Orchestratore; only expenses/payments to the user. If the platform imposes a confirmation, use the minimal card. Do not publish without approval.
   - Report separately what the connector cannot set (AI flag, reference audio) instead of promising it.
5. **Publish** with the connector (immediate comment) and confirm with a single message: what was published, what is left to do manually.

## Constraints
- Do not publish or send pitches without preview and explicit approval.
- Do not open tasks toward other bots: delegations only via Orchestratore.

## Verification
- Each draft: a single CTA, no promotional text, language consistent with the track.
- Explicit approval exists before publishing.
- The YouTube rule in the procedure was respected: no browser, 403/quota blocks reported to the user.
- The final summary lists published comments and operations left manual.