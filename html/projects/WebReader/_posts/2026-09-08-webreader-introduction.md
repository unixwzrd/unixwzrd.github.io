---
short_link_basis: "/projects/WebReader/_posts/2026-09-08-webreader-introduction.md"
short_url: "https://unixwzrd.ai/s/9de0be2ea2/"
permalink_slug: "webreader-introduction"
legacy_project_permalink: "/projects/WebReader/2026/09/08/webreader-introduction/"
layout: post
title: "WebReader: From Safari Proofreading to a Mac Speech App"
date: 2026-12-14
last_modified_at: 2026-12-14
category: WebReader
categories: [technology]
content_type: introduction
tags: [tts, local-first, macos, developer-tools]
excerpt: "WebReader started as a Safari proofreading tool. It now reads documents and selected text, runs its own speech engine on the Mac, and can speak for other apps."
image:
  path: /assets/images/projects/WebReader/webreader-introduction-hero.jpg
  width: 1672
  height: 941
  alt: "A blue speech waveform runs between an open book and a laptop beside marked-up pages, with a small WebReader badge in the lower-right corner."
published: true
---

I did not set out to build another browser extension. I was proofreading a long technical article by listening to it through my local text-to-speech system, and the spoken version immediately exposed things I had stopped seeing on the page. A stray change from "I" to "we" sounded obvious. So did stiff paragraphs, repeated phrases, and sentences that looked acceptable but became exhausting when read aloud.

<!--more-->

The first helper worked only on my own site. That solved the immediate problem, but it also made the limitation hard to ignore. I read documentation, project pages, news, and long-form articles in the same browser. I wanted to select a passage on any of those pages, press Play, and hear it through the TTS system I was already operating.

That small detour became **WebReader**. Safari was the first place I needed it. Over the past couple of weeks, the app has grown into something I can use to read documents, listen to selected text from other Mac apps, and generate speech for another application.

## What Happens When You Press Play

Pressing the Safari toolbar button opens a small player on the page. Selected text comes first. I can also start near the cursor, choose a section, or let WebReader find the main article. Web pages can contain enough menus, ads, and footer material to turn a five-minute article into a recital of somebody's entire navigation system. WebReader uses Mozilla Readability and some additional filtering to pick out the prose. I can preview the text before playing it.

The first version handed that text to my existing speech setup. Now the extension hands it to the WebReader Mac app, which runs the voice I've selected and handles playback. The player stays on the page, and the app discards temporary audio after ordinary playback. On Replika, I can turn on automatic reading for new replies.

## A Voice I Can Use Offline

Installed Mac voices work offline. WebReader also has its own Swift speech engine, which runs Qwen3-TTS Base on Apple Silicon using Apple frameworks. Once the model is installed, I can clone a voice on the Mac from a reference recording, with or without a matching transcript. A named preset keeps the voice, tuning, and pronunciation dictionary together. That comes in handy when I want a familiar voice to pronounce names or technical terms a particular way.

I can also choose OpenAI, ElevenLabs, Azure Speech, or a compatible endpoint. WebReader asks for permission before sending text to a remote destination. When I choose a remote preset, the text goes to that provider and the audio comes back to WebReader.

## Reading Beyond Safari

I can paste a draft into WebReader, select a passage in Mail and use **Read Selection with WebReader**, or open a text file, text-bearing PDF, DRM-free EPUB, or exported email. For a longer document, I can follow the highlighted paragraph and come back to where I left off. It's the same player and the same set of voices I use in Safari.

The app can also expose a speech endpoint. A script or another app can send it text, ask WebReader to play through the Mac's speakers, or receive audio for its own player. That makes the voice useful in an application that knows how to send text but has its own ideas about how to play it. I can keep access on the Mac or explicitly enable it for the local network.

## Where It Stands

The Mac app and Safari extension are in release testing for Apple Silicon on macOS 14 or later. Native cloning works, and I'm still working on the pauses between passages during long Qwen readings. I also want the Connections screen to make it obvious how to turn on speech access and copy the address. The separately installed Codex companion is in testing.

The original proofreading test still holds up. When I hear an awkward sentence halfway through a draft, I want to be able to pause, fix it, and keep reading. That's what I want WebReader to get right whether the text came from a browser tab, a document, or another app.

[WebReader project page](/projects/WebReader/) · [Source and setup on GitHub](https://github.com/unixwzrd/WebReader)


