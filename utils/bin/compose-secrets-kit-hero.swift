#!/usr/bin/env swift

import CoreGraphics
import Darwin
import Foundation
import ImageIO
import UniformTypeIdentifiers

func fail(_ message: String) -> Never {
    FileHandle.standardError.write(Data((message + "\n").utf8))
    exit(1)
}

func loadImage(_ url: URL) -> CGImage {
    guard let source = CGImageSourceCreateWithURL(url as CFURL, nil),
          let image = CGImageSourceCreateImageAtIndex(source, 0, nil) else {
        fail("Cannot load image: \(url.path)")
    }
    return image
}

guard CommandLine.arguments.count == 3 else {
    fail("Usage: swift utils/bin/compose-secrets-kit-hero.swift INPUT_HERO OUTPUT_PNG")
}

let root = URL(fileURLWithPath: #filePath).deletingLastPathComponent()
    .deletingLastPathComponent().deletingLastPathComponent()
let input = URL(fileURLWithPath: CommandLine.arguments[1]).standardizedFileURL
let output = URL(fileURLWithPath: CommandLine.arguments[2]).standardizedFileURL
guard input != output else { fail("Use a separate output path to preserve the input hero.") }

let hero = loadImage(input)
let original = loadImage(root.appendingPathComponent("html/assets/images/projects/Secrets-Kit-Banner.png"))
guard original.width == 1536 && original.height == 1024 else {
    fail("The original Secrets Kit banner dimensions changed; review the crop before compositing.")
}

// Trim only the banner's empty surround; all lettering, keys and terminal remain.
let crop = CGRect(x: 124, y: 108, width: 1344, height: 672)
guard let badge = original.cropping(to: crop) else { fail("Cannot crop original badge.") }
let scale = min(CGFloat(hero.width) / 1672, CGFloat(hero.height) / 941)
let frame = CGRect(
    x: CGFloat(hero.width) - (40 + 408) * scale,
    y: 32 * scale,
    width: 408 * scale,
    height: 176 * scale
)
let inner = frame.insetBy(dx: 4 * scale, dy: 4 * scale)
let fit = min(inner.width / CGFloat(badge.width), inner.height / CGFloat(badge.height))
let size = CGSize(width: CGFloat(badge.width) * fit, height: CGFloat(badge.height) * fit)
let artwork = CGRect(x: inner.midX - size.width / 2, y: inner.midY - size.height / 2, width: size.width, height: size.height)

guard let colorSpace = hero.colorSpace ?? CGColorSpace(name: CGColorSpace.sRGB),
      let context = CGContext(
        data: nil, width: hero.width, height: hero.height, bitsPerComponent: 8,
        bytesPerRow: hero.width * 4, space: colorSpace,
        bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue
      ) else { fail("Cannot create bitmap context.") }

context.setBlendMode(.copy)
context.draw(hero, in: CGRect(x: 0, y: 0, width: hero.width, height: hero.height))
context.setFillColor(CGColor(gray: 0, alpha: 1))
context.fill(frame)
context.setBlendMode(.normal)
context.interpolationQuality = .high
context.draw(badge, in: artwork)
let border = 2 * scale
context.setStrokeColor(CGColor(gray: 1, alpha: 1))
context.setLineWidth(border)
context.stroke(frame.insetBy(dx: border / 2, dy: border / 2))

guard let result = context.makeImage(),
      let destination = CGImageDestinationCreateWithURL(output as CFURL, UTType.png.identifier as CFString, 1, nil) else {
    fail("Cannot create output image: \(output.path)")
}
CGImageDestinationAddImage(destination, result, nil)
guard CGImageDestinationFinalize(destination) else { fail("Cannot write output image.") }
print("Saved \(hero.width)x\(hero.height) hero: \(output.path)")
print("Original artwork crop: 1344x672 (2:1), aspect-fit without stretching.")
print("Frame: \(frame.width)x\(frame.height); right margin: \(40 * scale); bottom margin: \(32 * scale).")
