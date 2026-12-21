"""Environment-driven settings. Defaults are Sauce Demo's public demo values."""

import os

BASE_URL = os.environ.get("BASE_URL") or "https://www.saucedemo.com"

# name -> (environment variable, public demo fallback)
CREDENTIALS = {
    "standard": ("SAUCE_STANDARD_USER", "standard_user"),
    "locked": ("SAUCE_LOCKED_USER", "locked_out_user"),
    "problem": ("SAUCE_PROBLEM_USER", "problem_user"),
    "glitch": ("SAUCE_GLITCH_USER", "performance_glitch_user"),
    "error": ("SAUCE_ERROR_USER", "error_user"),
    "visual": ("SAUCE_VISUAL_USER", "visual_user"),
    "password": ("SAUCE_PASSWORD", "secret_sauce"),
}
