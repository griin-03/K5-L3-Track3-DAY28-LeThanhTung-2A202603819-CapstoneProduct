import Foundation
import AppKit
import AVFoundation
import CoreVideo

let folder = CommandLine.arguments[1]
let destination = URL(fileURLWithPath: CommandLine.arguments[2])
let width = 1280, height = 720
let writer = try AVAssetWriter(outputURL: destination, fileType: .mp4)
let input = AVAssetWriterInput(mediaType: .video, outputSettings: [AVVideoCodecKey: AVVideoCodecType.h264, AVVideoWidthKey: width, AVVideoHeightKey: height, AVVideoCompressionPropertiesKey: [AVVideoAverageBitRateKey: 1500000]])
input.expectsMediaDataInRealTime = false
let adaptor = AVAssetWriterInputPixelBufferAdaptor(assetWriterInput: input, sourcePixelBufferAttributes: [kCVPixelBufferPixelFormatTypeKey as String: kCVPixelFormatType_32ARGB, kCVPixelBufferWidthKey as String: width, kCVPixelBufferHeightKey as String: height])
writer.add(input)
guard writer.startWriting() else { fatalError("Unable to start video encoder: \(String(describing: writer.error))") }
writer.startSession(atSourceTime: .zero)
for frame in 0..<180 {
    let number = frame / 30 + 1
    guard let image = NSImage(contentsOfFile: "\(folder)/frame-\(number).png"), let cg = image.cgImage(forProposedRect: nil, context: nil, hints: nil) else { fatalError("Missing frame") }
    var raw: CVPixelBuffer?
    let status = CVPixelBufferCreate(kCFAllocatorDefault, width, height, kCVPixelFormatType_32ARGB, [kCVPixelBufferCGImageCompatibilityKey: true, kCVPixelBufferCGBitmapContextCompatibilityKey: true] as CFDictionary, &raw)
    guard status == kCVReturnSuccess, let pixel = raw else { fatalError("Cannot allocate frame") }
    CVPixelBufferLockBaseAddress(pixel, [])
    guard let context = CGContext(data: CVPixelBufferGetBaseAddress(pixel), width: width, height: height, bitsPerComponent: 8, bytesPerRow: CVPixelBufferGetBytesPerRow(pixel), space: CGColorSpaceCreateDeviceRGB(), bitmapInfo: CGImageAlphaInfo.noneSkipFirst.rawValue) else { fatalError("Cannot draw frame") }
    context.draw(cg, in: CGRect(x: 0, y: 0, width: width, height: height))
    CVPixelBufferUnlockBaseAddress(pixel, [])
    while !input.isReadyForMoreMediaData { Thread.sleep(forTimeInterval: 0.01) }
    guard adaptor.append(pixel, withPresentationTime: CMTime(value: Int64(frame), timescale: 1)) else { fatalError("Encoder rejected frame: \(String(describing: writer.error))") }
}
input.markAsFinished()
writer.endSession(atSourceTime: CMTime(value: 180, timescale: 1))
let semaphore = DispatchSemaphore(value: 0)
writer.finishWriting { semaphore.signal() }
semaphore.wait()
guard writer.status == .completed else { fatalError("Encoding failed: \(String(describing: writer.error))") }
print("Encoded 180-second, 1280x720 H.264 MP4")
