---
layout: page
title: "Extract Chat for macOS"
permalink: /projects/extract-chat/macos/
image: /assets/images/projects/extract-chat-banner.png
hide_banner_image: true
support_project: extract-chat
excerpt: "See Extract Chat for macOS in action: convert local conversation exports, retain available artifacts, process batches, and customize HTML styling."
---

[Extract Chat overview](/projects/extract-chat/) · [Source and usage documentation](https://github.com/unixwzrd/extract-chat#readme) · [Get help](#project-help)

Extract Chat turns downloaded conversations into a local record you can read, search, and reuse. The native macOS app puts file selection, conversion options, progress, and results in one window, without requiring a separate Python installation. It accepts supported ChatGPT, ChatGPT Work, Dots, and Hermes Desktop exports as JSON or supported archives, including LogGPT's ZIP-compatible `.lgpt` files.

The native app targets **Apple silicon Macs running macOS 14 or later** and is not yet available on the App Store. It opens files that you saved with a tool such as the [LogGPT Safari extension](/projects/LogGPT/); it does not capture the open Safari conversation. These screenshots show the Mac app. Select an image to open it at full size.

## Choose files and output

Drag files from Finder into the selection box, use **Add Files**, or open a supported file with Extract Chat. Choose Markdown, HTML, or both, then select **OK** to start. Each input gets its own result folder beside the original by default; **Choose Folder** lets you send the results to a common destination instead. Original input files are not modified.

To open an iPad export on your Mac, locate it in Finder under **iCloud Drive**, or share the file from Files to the Mac with AirDrop. Open the saved JSON or `.lgpt` archive, rather than trying to reopen the original conversation in Extract Chat.

<figure class="project-screenshot">
  <a href="{{ '/assets/images/projects/extract-chat/macos-conversion.webp' | relative_url }}" target="_blank" rel="noopener noreferrer">
    <img src="{{ '/assets/images/projects/extract-chat/macos-conversion.webp' | relative_url }}" width="2560" height="1600" loading="lazy" decoding="async" alt="Extract Chat for macOS with conversation archives selected and both Markdown and HTML output enabled.">
  </a>
  <figcaption>Choose the files, output format, destination, and optional conversation index in one window.</figcaption>
</figure>

## Keep the conversation and its available files together

An exported conversation often makes more sense with the images, documents, and other files that accompanied it. Extract Chat organizes available artifacts and links the readable transcript to the local copies. It processes what is present in the export; it does not sign in to ChatGPT or download missing attachments.

<figure class="project-screenshot">
  <a href="{{ '/assets/images/projects/extract-chat/macos-artifacts.webp' | relative_url }}" target="_blank" rel="noopener noreferrer">
    <img src="{{ '/assets/images/projects/extract-chat/macos-artifacts.webp' | relative_url }}" width="2560" height="1600" loading="lazy" decoding="async" alt="A converted HTML conversation with an inline generated image beside its organized uploaded and generated artifact folders in Finder.">
  </a>
  <figcaption>Read the conversation with its captured images and file references, rather than a transcript detached from its supporting material.</figcaption>
</figure>

The results retain the original conversation JSON alongside the requested transcripts and available supporting files. The optional conversation index helps navigate longer histories. You can reprocess the retained JSON with different settings without replacing the original archive.

<figure class="project-screenshot">
  <a href="{{ '/assets/images/projects/extract-chat/macos-transcript.webp' | relative_url }}" target="_blank" rel="noopener noreferrer">
    <img src="{{ '/assets/images/projects/extract-chat/macos-transcript.webp' | relative_url }}" width="2560" height="1600" loading="lazy" decoding="async" alt="An HTML transcript showing conversation metadata, a collapsible conversation index, and distinct user and assistant turns beside the preserved source files.">
  </a>
  <figcaption>Readable output and retained source JSON serve different purposes; Extract Chat keeps both.</figcaption>
</figure>

## Inspect exported agent activity

Supported Hermes Desktop exports can include tool calls, results, and system context as well as dialogue. Extract Chat presents that exported material in readable sections, with tool details available for inspection. Commands and tool payloads are displayed as text, not executed. The result reflects the records present in the export rather than inventing activity that was not captured.

<figure class="project-screenshot">
  <a href="{{ '/assets/images/projects/extract-chat/macos-hermes.webp' | relative_url }}" target="_blank" rel="noopener noreferrer">
    <img src="{{ '/assets/images/projects/extract-chat/macos-hermes.webp' | relative_url }}" width="2560" height="1600" loading="lazy" decoding="async" alt="A converted Hermes Desktop conversation showing system context, dialogue, and expandable tool-call arguments and raw JSON.">
  </a>
  <figcaption>Inspect the agent's exported tool activity without running the commands it recorded.</figcaption>
</figure>

## Convert a batch and prepare continuity chunks

Add several conversations to the queue and convert them in one batch. Progress is shown for the individual files and the overall job, and you can cancel an active conversion. Results from files already completed remain available. **Show Results** opens successful output locations, while diagnostics help identify a file that could not be processed.

For a conversation that needs to move into another working context, optional continuity chunks split the output into manageable pieces. Advanced options include byte, line, and token limits, overlap, and files per upload batch, so the handoff can fit the destination rather than becoming another oversized document.

Basic JSON is enough for Markdown continuity chunks. Plus adds selected available files to the source archive, but the chunks only reference local files. Reattach any file the receiving conversation needs.

<figure class="project-screenshot">
  <a href="{{ '/assets/images/projects/extract-chat/macos-batch.webp' | relative_url }}" target="_blank" rel="noopener noreferrer">
    <img src="{{ '/assets/images/projects/extract-chat/macos-batch.webp' | relative_url }}" width="2560" height="1600" loading="lazy" decoding="async" alt="Extract Chat converting a queue of four conversations, with per-file status, overall progress, cancellation, and advanced continuity-chunk settings.">
  </a>
  <figcaption>Batch processing and chunking options support larger archives and continued work in another conversation.</figcaption>
</figure>

## Customize the HTML stylesheet

Select **HTML** or both formats. Under **Advanced options > HTML Styling**, choose **View CSS** to open the stylesheet currently in use: the bundled default when custom styling is off, or your selected stylesheet when it is on. The viewer is read-only; use **Save As** to save a UTF-8 copy.

Edit that copy in your preferred editor, enable **Custom HTML styling**, and select it with **Choose CSS** before converting again. You can adjust fonts, colors, spacing, and the presentation of code and tool output without changing the conversation itself. Saving a stylesheet does not automatically select it; choose the edited file when you are ready to use it. Custom CSS affects HTML output, not Markdown.

## Can I save a PDF?

LogGPT does not export PDFs directly. Convert the JSON or `.lgpt` archive to HTML in Extract Chat, then open the result in Safari. Expand any sections you want printed and choose **File > Print**. Check page breaks, long code or tables, images, and charts in the preview. Use **PDF > Save as PDF** to save a static copy. Keep the original HTML and its matching artifact folder together for local file links and interactive features.

{% if jekyll.environment == 'development' and site.unpublished == true %}
## Review the new reading view

**Release preview.** In the candidate, open the converted HTML and check the model label and conversation navigation. Compare CSV previews, image thumbnails, and supported interactive charts with their source files. Some references point outside the archive, so local conversion does not mean every external image is available offline. A numbered source note may link back to its reference; a direct CSV link opens the file instead.

{% endif %}

## Use the command line when it suits the job

The app shows equivalent commands for the selected conversion, which you can copy for repeatable work. **Install CLI** saves a small launcher that uses the app's bundled conversion engine. Keep the app at its installed location; the launcher does not require a separate Python installation. The separately installed Python command-line package remains another option for existing workflows.

See the [macOS usage guide](https://github.com/unixwzrd/extract-chat/blob/main/macos/README.md) for file permissions and command-line setup, or return to the [Extract Chat overview and project updates](/projects/extract-chat/).

[Privacy Policy](/Policies/Privacy_Extract_Chat/) · [Terms of Use](/Policies/Terms_Extract_Chat/) · [Report an issue](https://github.com/unixwzrd/extract-chat/issues)



