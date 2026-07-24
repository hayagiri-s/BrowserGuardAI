from browser.browser_detector import BrowserDetector
from browser.history_extractor import HistoryExtractor

detector = BrowserDetector()
browsers = detector.detect()

extractor = HistoryExtractor()

print("\nCopying Browser History...\n")

for browser, path in browsers.items():

    if path:

        copied_file = extractor.copy_history(browser, path)

        print(f"[SUCCESS] {browser}")

        print(f"Original : {path}")

        print(f"Copied   : {copied_file}\n")

    else:

        print(f"[SKIPPED] {browser} not found.\n")