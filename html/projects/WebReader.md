---
layout: project
title: "WebReader for Safari"
category: WebReader
permalink: /projects/WebReader/
image: /assets/images/projects/WebReader/webreader-banner.png
excerpt: "Read web pages and documents aloud with WebReader, a Mac app and Safari extension with on-device voices and optional speech providers."
# show_support: false
---

## Listen to the Web With a Voice You Choose

**WebReader for Safari** reads selected text, a section, or a whole article aloud using a voice you choose in the Mac app. I built it because listening to technical writing exposes awkward sentences and changes in voice that my eyes can slide past. Once it worked on my own site, the obvious next question was why I could not use the same tool on everything else I read.

In Safari I can select a passage, start near the cursor, choose a section, or read the main article from the top. WebReader uses Mozilla Readability to find the prose and filters out things like menus, ads, and related links. The small player stays on the page, with a preview if I want to see what it picked up. On Replika, I can also turn on automatic reading for new replies.

## Choosing a Voice

The Mac app handles speech and playback. Installed Mac voices work offline. On Apple Silicon, WebReader's own Swift engine runs Qwen3-TTS Base on the Mac once the model is installed. It can clone a voice from a reference recording, with an optional transcript of the sample. A named preset keeps the voice, tuning, and pronunciation rules together. I can select the same preset in Safari or in the app.

Presets can also connect to OpenAI, ElevenLabs, Azure Speech, or a compatible endpoint you configure. WebReader asks for permission before sending text to a remote destination. With a remote preset, the text goes to that destination and the audio comes back to the app for playback. WebReader discards temporary audio after ordinary playback.

## Beyond Safari

I use the same player for text I paste in or select in a Mac app through **Read Selection with WebReader**. It can open text files, PDFs with selectable text, DRM-free EPUBs, and exported email messages. The document reader lets me pick up at a paragraph and follow along as it reads.

WebReader also has an optional incoming speech endpoint. A script or another app can send text and have WebReader speak it on the Mac, or request audio back for its own player. The endpoint is off until enabled, and access is limited to the Mac by default.

## Current State

The Mac app and Safari extension are in release testing for Apple Silicon Macs running macOS 14 or later. The on-device voice cloning path is working, and I'm still working on the pauses between passages in longer Qwen readings. The separately installed Codex companion is also in testing.

WebReader for Safari is still young. It began as a personal proofreading tool, and that practical scope remains useful: make a page speak, keep the controls simple, and leave no pile of generated audio behind after ordinary playback.

## Project Links

- [WebReader for Safari on GitHub](https://github.com/unixwzrd/WebReader)
- [Privacy Policy](/Policies/Privacy_WebReader/)
- [WebReader Support](/contact/)
- [WebReader: from Safari proofreading to a Mac speech app](/projects/WebReader/2026/12/14/webreader-introduction/)

Project updates appear below as the reader develops.


