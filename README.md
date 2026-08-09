<h1 align="center">ScreenshotOCR</h1>

<p align="center">Select a screen region, OCR it with macOS Vision, and copy the recognised text to the clipboard</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white" alt="Python 3">
  <img src="https://img.shields.io/badge/platform-macOS-000000?logo=apple" alt="macOS">
  <img src="https://img.shields.io/badge/version-1.0-6f42c1" alt="Version 1.0">
  <img src="https://img.shields.io/badge/license-MIT-blue" alt="MIT license">
</p>

> ⚠️ **v1.0 — written but not yet verified on-device.** Test on your machine before relying on it.

Select a screen region, OCR it with macOS Vision, and copy the recognised text to the clipboard. Requires pyobjc Vision + Quartz frameworks: python3 -m pip install --user pyobjc-framework-Vision pyobjc-framework-Quartz

## Screenshot

<!-- Add a screenshot at docs/screenshot.png, then uncomment:
<p align="center"><img src="docs/screenshot.png" alt="ScreenshotOCR screenshot" width="640"></p>
-->
_Screenshot coming soon._

## Installation

Clone the private repository, then run the documented commands from its root. Install any dependencies listed under Requirements.

```bash
git clone https://github.com/SUDARSHANCHAUDHARI/ScreenshotOCR.git
cd ScreenshotOCR
```

## Usage

```bash
python3 screenshot_ocr.py            # drag a region → text on clipboard
python3 screenshot_ocr.py --about
```

## Requirements

- pyobjc Vision/Quartz — `python3 -m pip install --user pyobjc-framework-Vision pyobjc-framework-Quartz`

## Tools catalog

Part of the private [SudarshanTechLabs Tools Catalog](https://github.com/SUDARSHANCHAUDHARI/ToolsCatalog), which tracks related utilities and portfolio readiness.

## About

**ScreenshotOCR** v1.0 — part of the SudarshanTechLabs Tools collection.

Author: Sudarshan Chaudhari · Company: SudarshanTechLabs  
© 2026 SudarshanTechLabs. All rights reserved.  
[sunny.sudarshan@gmail.com](mailto:sunny.sudarshan@gmail.com)

Licensed under the [MIT License](LICENSE).
