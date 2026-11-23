#!/usr/bin/env python3
"""
screenshot_ocr.py — ScreenshotOCR (SudarshanTechLabs)   [UNVERIFIED — needs pyobjc Vision]

Select a screen region, OCR it with macOS Vision, and copy the recognised text to the
clipboard. Requires pyobjc Vision + Quartz frameworks:
  python3 -m pip install --user pyobjc-framework-Vision pyobjc-framework-Quartz

Usage:
  python3 screenshot_ocr.py            # drag a region → text on clipboard
  python3 screenshot_ocr.py --about
"""
import sys
import subprocess
import tempfile
from pathlib import Path

ABOUT = ("\n  ScreenshotOCR v1.0\n  Author:  Sudarshan Chaudhari\n  Company: SudarshanTechLabs\n"
         "  © 2026 SudarshanTechLabs. All rights reserved.\n  sunny.sudarshan@gmail.com\n")


def ocr(path: str) -> str:
    import Vision
    import Quartz
    from Foundation import NSURL
    url = NSURL.fileURLWithPath_(path)
    src = Quartz.CGImageSourceCreateWithURL(url, None)
    cg = Quartz.CGImageSourceCreateImageAtIndex(src, 0, None) if src else None
    if cg is None:
        print(f"could not read image: {path}", file=sys.stderr)
        return ""
    req = Vision.VNRecognizeTextRequest.alloc().init()
    # the constant is 0; a literal 1 selected Fast
    req.setRecognitionLevel_(Vision.VNRequestTextRecognitionLevelAccurate)
    handler = Vision.VNImageRequestHandler.alloc().initWithCGImage_options_(cg, None)
    ok, err = handler.performRequests_error_([req], None)
    if not ok:
        print(f"Vision request failed: {err}", file=sys.stderr)
        return ""
    lines = []
    for obs in req.results() or []:
        cand = obs.topCandidates_(1)
        if cand:
            lines.append(cand[0].string())
    return "\n".join(lines)


def main():
    if "--about" in sys.argv:
        print(ABOUT); return
    try:
        import Vision  # noqa
    except ImportError:
        print("Needs Vision framework bindings:")
        print("  python3 -m pip install --user pyobjc-framework-Vision pyobjc-framework-Quartz")
        sys.exit(1)
    # TemporaryDirectory so the screenshot cannot outlive the run, even if OCR raises
    with tempfile.TemporaryDirectory() as d:
        tmp = Path(d) / "region.png"
        subprocess.run(["screencapture", "-i", str(tmp)], check=False)
        if not tmp.exists() or tmp.stat().st_size == 0:
            return  # cancelled
        text = ocr(str(tmp))
    if text:
        subprocess.run(["pbcopy"], input=text, text=True)
        subprocess.run(["osascript", "-e",
                        'display notification "Text copied to clipboard" with title "ScreenshotOCR"'],
                       check=False)
        print(text)
    else:
        print("no text recognised")


if __name__ == "__main__":
    main()
