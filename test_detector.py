from browser.browser_detector import BrowserDetector

detector = BrowserDetector()

browsers = detector.detect()

print("\nDetected Browsers:\n")

for name, path in browsers.items():

    if path:
        print(f"[FOUND] {name}")
        print(path)
    else:
        print(f"[NOT FOUND] {name}")