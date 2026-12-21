
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    for device in p.devices:
        print(device)