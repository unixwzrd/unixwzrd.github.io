---
title: "WebReader Privacy Policy"
layout: page
permalink: /Policies/Privacy_WebReader/
image: /assets/images/default-og-image.png
excerpt: "How WebReader handles reading text, speech providers, voice profiles, and credentials."
published: true
---

# WebReader Privacy Policy

WebReader can generate speech on your Mac with installed macOS voices or a supported on-device model. You can also choose and authorize a remote speech provider. With a remote preset, your text leaves the Mac and the provider returns generated audio. The provider may retain submitted text, audio, or request records after playback.

## Text and audio

WebReader reads text you select, paste, open, or explicitly choose to play. In Safari, it reads the page you give it access to. If you enable Auto-read for a supported Replika tab, it reads new replies in that tab until you stop it or reload the page. macOS Services sends WebReader your selection. Paste to Speak reads the clipboard when you invoke it.

WebReader opens email only from selections you send or `.eml` files you choose. It extracts the body text locally, skips attachments and remote content, and keeps the message and its reading position in memory while it is open. If you choose a remote speech preset and click Read, its usual destination permission applies.

The optional Incoming API accepts text from authorized clients. It listens on this Mac by default. If you configure a private network address and TLS identity, authorized clients can also connect over your local network. WebReader uses the local voice preset you select. It can read the text aloud and return a confirmation, or send generated audio to the client if you enable audio return or streaming. The request text is used for the current reading and is not saved for replay. The API token is stored in Keychain, and you can change or disable access in **Connections → Incoming API**.

Downloading a managed model connects to Hugging Face and its download servers to retrieve the model files. Those requests do not include text to read or voice recordings.

## Other speech providers

When you allow a remote destination, WebReader sends the passages you ask it to read and the settings needed for synthesis. WebReader uses the API key or token for that destination when authentication is required. The service may also receive your IP address and request metadata. Voice and model discovery contacts the selected provider without sending a passage to read.

A speech gateway receives the text and preset requested by its client. The gateway can forward the request to the speech service configured for that preset. The selected service's endpoint, account settings, and terms determine whether it logs or retains submitted text, generated audio, or request metadata. See the data handling information for [OpenAI](https://developers.openai.com/api/docs/guides/your-data), [ElevenLabs](https://elevenlabs.io/docs/eleven-api/resources/zero-retention-mode), and [Microsoft Azure Speech](https://learn.microsoft.com/en-us/azure/foundry/responsible-ai/speech-service/text-to-speech/data-privacy-security).

Recordings and transcripts from local voice profiles stay on the Mac during on-device Qwen synthesis. WebReader can also keep derived voice features in a local cache so it can reuse them for later readings. WebReader has no advertising or tracking and sends no reading history to the developer.

The paired Codex companion forwards a completed answer to the app only after automatic reading is enabled for its chat. The option is held in memory while WebReader runs. The selected preset controls where the answer is spoken or sent for synthesis. The companion reads no conversation transcript files.

## What stays on your Mac

WebReader stores named presets, pronunciation dictionaries, model files, and document positions and bookmarks locally. Voice recordings and transcripts you import for a local profile can be stored in WebReader's configuration folder. Exporting a voice profile creates a copy of the selected profile data at the destination you choose. Use recordings that you have permission to use and keep exported profiles somewhere you control.

Provider credentials are stored in your Mac's Keychain. WebReader shares the available preset names and the local connection details with its Safari extension. A manual reading may stay in memory while the player can replay it. System selections sent through Services and Shortcuts and clipboard text read with Paste to Speak are used for the current reading without retaining a replay copy.

## Your choices

Use **Presets → Provider Connection → Revoke Text Permission** to stop future sends from a preset. Manage copies a service already holds through its account or privacy controls. Use **Remove Saved Key** or delete the preset to remove its saved provider key. You can revoke companion access in **Connections**.

In a preset linked to an imported profile, choose **Revoke Voice Profile Permission** on the **Voice** tab to stop WebReader and its updated local gateway from using that profile. Revocation preserves the recording and transcript. Exported copies remain under the control of whoever holds them. For copies already shared with a service, use that service's account or privacy controls.

For privacy questions, contact Distributed Thinking Systems LLC through the [contact page](https://unixwzrd.ai/contact/).

