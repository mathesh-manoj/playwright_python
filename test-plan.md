# Test Plan: Sauce Demo Login

## 1. Overview

- **Target URL:** https://www.saucedemo.com/
- **Date:** 2026-12-21
- **Scope:** Login, login validation and error messages, logout, session handling, access to protected pages without a session.
- **Out of scope:** Catalog, cart, checkout and sorting behaviour (except as evidence of login state), visual regression, load testing, the "About", "Dynamic Catalog" and footer links.

**Evidence labels used below**
- **Observed:** seen on the live site with Playwright MCP.
- **Observed (JS):** seen live, but inputs were set and the button clicked from page JavaScript instead of real Playwright fill/click.
- **Assumed:** not exercised; confirm on first run.

## 2. Environment and assumptions

- **Browser used for exploration:** Playwright MCP default browser only. Firefox and WebKit were not explored.
- **Framework:** Playwright for Python (sync API) with Pytest.
- **Base URL:** `https://www.saucedemo.com`
- **Viewport:** 1280x720 (set in `conftest.py`).
- **Preconditions:** public network access; a fresh browser context per test (default `page` fixture).
- **Credentials:** demo accounts published on the login page. None of the variables below is currently defined by the project. Supply them by environment variable; if unset, the tests may read the values from the on-page credential panel (`login-credentials`, `login-password`) or use a conftest default.

| Variable | Account |
|---|---|
| `SAUCE_STANDARD_USER` | normal account |
| `SAUCE_LOCKED_USER` | locked-out account |
| `SAUCE_PROBLEM_USER` | account with broken images |
| `SAUCE_GLITCH_USER` | slow login account |
| `SAUCE_ERROR_USER` | error account |
| `SAUCE_VISUAL_USER` | visual-defect account |
| `SAUCE_PASSWORD` | shared password for all accounts |

### Reusable project items (do not need rewriting)

| Item | Notes |
|---|---|
| `pages/login_page.py` `Login_page` | `login(username, password)` and `get_error()`. Uses `#user-name`, `#password`, `#login-button`, `[data-test='error']`, all confirmed unique. |
| `pages/base_page.py` `Base_page` | `navigation(url)`, `click(selector)`, `fill(selector, value)`. It imports `Page` from `playwright.async_api` although the project is sync (type hint only). |
| `conftest.py` | `browser_context_args` sets viewport, scale factor and light colour scheme. No login, base URL or credential fixtures. |
| `pytest.ini` | `testpaths = tests`; HTML report `reports/report.html`, JUnit, Allure, screenshot/video/trace on failure. No custom markers registered and no `base_url`. |
| Existing tests | `test_mobile.py::test_login` and `test_inventory.py` log in inline; `test_reporting.py::test_login_button` and `::test_page_title` check the login page. There is no dedicated negative login, logout or session coverage. `tests/test_login.py` exists only as a stale `__pycache__` file. |

Suggested new test file: `tests/test_login.py`. Suggested markers: `smoke`, `positive`, `negative`, `edge`, `session`, `security` (register them to avoid warnings).

## 3. Features and workflows

1. **Login form:** Username, Password, Login button (submit by click or Enter). Success goes to `/inventory.html`.
2. **Validation and errors:** a single error banner (`role=alert`) with a dismiss button; both inputs get CSS class `error` and an error icon.
3. **Logout:** inventory page, "Open Menu", "Logout"; returns to `/`.
4. **Session:** client-side cookie `session-username=<name>`, path `/`, SameSite Lax, not Secure, expiry about 10 minutes after login.
5. **Route protection:** protected URLs without a valid session show the login page with a path-specific error.

### Exact messages (observed)

| Key | Text |
|---|---|
| USER_REQUIRED | `Epic sadface: Username is required` |
| PASS_REQUIRED | `Epic sadface: Password is required` |
| MISMATCH | `Epic sadface: Username and password do not match any user in this service` |
| LOCKED | `Epic sadface: Sorry, this user has been locked out.` |
| PROTECTED | `Epic sadface: You can only access '<path>' when you are logged in.` |

`<path>` is the pathname without the query string (for example `/inventory-item.html` when `?id=4` was requested).

## 4. Locators

"Verified" means the locator resolved to exactly one element: either by a strict-mode Playwright action, or by a DOM count of the equivalent CSS selector. "Inferred" means it follows from the accessibility snapshot or DOM but was not executed as written.

`get_by_test_id` only works here after `playwright.selectors.set_test_id_attribute("data-test")`. Without that, use the CSS form `page.locator('[data-test="..."]')`.

### Login page (`/`)

| Element | Python locator | Verified |
|---|---|---|
| Username | `page.get_by_role("textbox", name="Username")` | yes |
| Password | `page.get_by_role("textbox", name="Password")` | yes |
| Username (alt) | `page.get_by_placeholder("Username")` | yes |
| Password (alt) | `page.get_by_placeholder("Password")` | yes |
| Login button | `page.get_by_role("button", name="Login")` | yes |
| Username / Password / button (CSS) | `page.locator("#user-name")`, `page.locator("#password")`, `page.locator("#login-button")` | yes |
| Error banner | `page.locator('[data-test="error"]')` | yes (DOM count) |
| Error banner (alt) | `page.get_by_role("alert")` | yes (DOM count) |
| Dismiss error | `page.get_by_role("button", name="Dismiss error")` | yes |
| Accepted usernames panel | `page.locator('[data-test="login-credentials"]')` | yes (DOM count) |
| Password panel | `page.locator('[data-test="login-password"]')` | yes (DOM count) |
| Login form | `page.get_by_role("form", name="Login")` | inferred |

### Inventory page (`/inventory.html`)

| Element | Python locator | Verified |
|---|---|---|
| Open menu | `page.get_by_role("button", name="Open Menu")` | yes |
| Logout | `page.get_by_role("button", name="Logout")` | yes |
| Page title "Products" | `page.locator('[data-test="title"]')` | inferred |
| Product cards | `page.locator('[data-test="inventory-item"]')` | yes (6 found) |
| Cart link | `page.locator('[data-test="shopping-cart-link"]')` | inferred |
| Cart badge | `page.locator('[data-test="shopping-cart-badge"]')` | inferred |
| Add backpack | `page.locator('[data-test="add-to-cart-sauce-labs-backpack"]')` | yes |

Note: the old burger button id `#react-burger-menu-btn` and `[data-test=logout-sidebar-link]` also worked, but prefer the role locators.

## 5. Test scenarios

Common precondition unless stated: fresh context, on `/`. "Stays on login" means URL is exactly `https://www.saucedemo.com/`, the Login button is visible and no `session-username` cookie exists (except TC-LOGIN-107).

### 5.1 Page and positive login

**TC-LOGIN-001: Login page renders** (positive, P2)
- Steps: 1. Open `/`.
- Data: none.
- Expected: title `Swag Labs`; Username, Password (type `password`) and Login visible; both inputs empty; no alert; credential panels visible. (Observed)
- Function: `test_login_page_renders` (`positive`)

**TC-LOGIN-002: Standard user logs in by click** (positive, P1)
- Steps: 1. Fill username. 2. Fill password. 3. Click Login.
- Data: `SAUCE_STANDARD_USER`, `SAUCE_PASSWORD`.
- Expected: URL `/inventory.html`; title element reads `Products`; 6 inventory items; cookie `session-username` equals the username. (Observed)
- Function: `test_standard_user_login_success` (`smoke`, `positive`)

**TC-LOGIN-003: Submit with Enter key** (positive, P2)
- Steps: 1. Fill both fields. 2. Press Enter in Password.
- Data: as TC-LOGIN-002.
- Expected: URL `/inventory.html`. (Observed)
- Function: `test_login_with_enter_key` (`positive`)

**TC-LOGIN-004: Other valid accounts can log in** (positive, P2, parametrized)
- Steps: 1. Log in with each account.
- Data: `SAUCE_PROBLEM_USER`, `SAUCE_ERROR_USER`, `SAUCE_VISUAL_USER` with `SAUCE_PASSWORD`.
- Expected: URL `/inventory.html`, 6 items, cookie value equals the username. (Observed (JS)) Do not assert images or layout for these accounts; they are intentionally faulty.
- Function: `test_other_accounts_login_success` (`positive`)

**TC-LOGIN-005: Slow account logs in** (edge, P2)
- Steps: 1. Log in. 2. Wait for inventory with a timeout of at least 15 s.
- Data: `SAUCE_GLITCH_USER`, `SAUCE_PASSWORD`.
- Expected: URL `/inventory.html`, 6 items. Observed duration about 5.0 s (other accounts under 0.2 s). Do not assert an upper bound tighter than the timeout and do not use fixed sleeps. (Observed (JS))
- Function: `test_performance_glitch_user_login` (`edge`)

**TC-LOGIN-006: Keyboard tab order** (positive, P3)
- Steps: 1. Click Username. 2. Press Tab. 3. Press Tab.
- Expected: focus moves to Password, then to the Login button. (Observed)
- Function: `test_login_keyboard_tab_order` (`positive`)

### 5.2 Negative login

For all cases below: fill the data, click Login, expect the listed message in the error banner and "stays on login".

| ID | Title | Priority | Username | Password | Expected message | Evidence | Function |
|---|---|---|---|---|---|---|---|
| TC-LOGIN-101 | Both empty | P1 | empty | empty | USER_REQUIRED | Observed | `test_login_empty_fields` |
| TC-LOGIN-102 | Password empty | P1 | `SAUCE_STANDARD_USER` | empty | PASS_REQUIRED | Observed (JS) | `test_login_missing_password` |
| TC-LOGIN-103 | Username empty | P1 | empty | `SAUCE_PASSWORD` | USER_REQUIRED | Observed (JS) | `test_login_missing_username` |
| TC-LOGIN-104 | Wrong password | P1 | `SAUCE_STANDARD_USER` | literal `wrong` | MISMATCH | Observed (JS) | `test_login_wrong_password` |
| TC-LOGIN-105 | Unknown user | P1 | literal `bad_user` | `SAUCE_PASSWORD` | MISMATCH | Observed (JS) | `test_login_unknown_user` |
| TC-LOGIN-106 | Locked-out user | P1 | `SAUCE_LOCKED_USER` | `SAUCE_PASSWORD` | LOCKED | Observed | `test_locked_out_user_cannot_login` |
| TC-LOGIN-108 | Locked user, wrong password | P2 | `SAUCE_LOCKED_USER` | literal `wrong` | MISMATCH (lock state not disclosed) | Observed (JS) | `test_locked_user_wrong_password` |

Type: negative. Markers: `negative`. Precondition: common. Steps: fill, click, assert.

**TC-LOGIN-107: Locked-out user gets no access** (negative, security, P1)
- Steps: 1. Attempt login as locked user. 2. Navigate to `/inventory.html`.
- Data: `SAUCE_LOCKED_USER`, `SAUCE_PASSWORD`.
- Expected: after step 1, LOCKED. After step 2, URL `/`, message PROTECTED with `/inventory.html`, 0 inventory items. (Observed)
- Note: the app writes `session-username=<locked user>` even though login is refused (see Observations). Do not assert "no cookie" here unless deliberately reporting that defect.
- Function: `test_locked_out_user_has_no_access` (`negative`, `security`)

### 5.3 Edge cases

All expect MISMATCH and "stays on login", with no JavaScript dialog. Priority P2 unless stated. Evidence: Observed (JS). Precondition: common. Steps: fill, click Login, assert.

| ID | Title | Username | Password | Function |
|---|---|---|---|---|
| TC-LOGIN-201 | Username is case-sensitive | `SAUCE_STANDARD_USER` upper-cased | `SAUCE_PASSWORD` | `test_username_is_case_sensitive` |
| TC-LOGIN-202 | Password is case-sensitive | `SAUCE_STANDARD_USER` | `SAUCE_PASSWORD` upper-cased | `test_password_is_case_sensitive` |
| TC-LOGIN-203 | Leading space in username | space + standard user | `SAUCE_PASSWORD` | `test_username_leading_space_rejected` |
| TC-LOGIN-204 | Trailing space in username | standard user + space | `SAUCE_PASSWORD` | `test_username_trailing_space_rejected` |
| TC-LOGIN-205 | Trailing space in password | `SAUCE_STANDARD_USER` | password + space | `test_password_trailing_space_rejected` |
| TC-LOGIN-206 | Whitespace-only fields (not treated as empty) | three spaces | three spaces | `test_whitespace_only_credentials` |
| TC-LOGIN-207 | SQL-injection string | `' OR '1'='1` | `' OR '1'='1` | `test_sql_injection_rejected` |
| TC-LOGIN-208 | Script string (P2) | `<script>alert(1)</script>` | `x` | `test_script_input_not_executed` |
| TC-LOGIN-209 | 5000-character inputs (P3) | `a` x 5000 | `b` x 5000 | `test_very_long_input` |
| TC-LOGIN-210 | Unicode username (P3) | `usér_ü_测试` | `SAUCE_PASSWORD` | `test_unicode_username` |

Markers: `edge`, `negative`; add `security` for 207 and 208. For 209, the fields have no `maxlength` and keep all 5000 characters.

### 5.4 Error banner behaviour

**TC-LOGIN-301: Dismiss error** (positive, P2)
- Steps: 1. Click Login with empty fields. 2. Click "Dismiss error".
- Expected: banner count 0; inputs no longer have class `error`; error icons removed. (Observed)
- Function: `test_dismiss_login_error` (`positive`)

**TC-LOGIN-302: Error highlighting** (negative, P3)
- Steps: 1. Click Login with empty fields.
- Expected: both inputs have class `error`; two `.error_icon` elements (CSS only; no accessible alternative). (Observed)
- Function: `test_error_highlights_inputs` (`negative`)

**TC-LOGIN-303: Typing does not clear the error** (edge, P3)
- Steps: 1. Trigger USER_REQUIRED. 2. Type in Username.
- Expected: banner still present. (Observed (JS))
- Function: `test_error_persists_while_typing` (`edge`)

**TC-LOGIN-304: Error message updates on resubmit** (edge, P3)
- Steps: 1. Submit empty. 2. Fill username only and submit. 3. Fill a wrong password and submit.
- Data: `SAUCE_STANDARD_USER`, literal `wrong`.
- Expected: USER_REQUIRED, then PASS_REQUIRED, then MISMATCH; one banner at a time. (Observed (JS))
- Function: `test_error_message_updates` (`edge`)

**TC-LOGIN-305: Successful login after a failure** (edge, P2)
- Steps: 1. Submit a wrong password. 2. Correct it and submit.
- Expected: URL `/inventory.html`. (Assumed as a combined flow; the parts were observed)
- Function: `test_login_succeeds_after_failed_attempt` (`edge`)

### 5.5 Logout and session

Precondition for this group: logged in as the standard user unless stated.

**TC-SESSION-001: Logout** (positive, P1)
- Steps: 1. Open menu. 2. Click Logout.
- Expected: URL `/`; both fields empty; no error banner; `session-username` cookie removed. (Observed)
- Function: `test_logout` (`smoke`, `session`)

**TC-SESSION-002: Browser Back after logout** (negative, P1)
- Steps: 1. Log out. 2. `page.go_back()`.
- Expected: URL `/`; PROTECTED with `/inventory.html`; 0 inventory items. (Observed)
- Function: `test_back_after_logout_blocked` (`negative`, `session`, `security`)

**TC-SESSION-003: Direct URL after logout** (negative, P1)
- Steps: 1. Log out. 2. Go to `/inventory.html`.
- Expected: URL `/`; PROTECTED with `/inventory.html`. (Observed)
- Function: `test_protected_page_after_logout` (`negative`, `session`)

**TC-SESSION-004: Protected pages without login** (negative, P1, parametrized)
- Precondition: fresh context.
- Steps: 1. Go to each path.
- Data: `/inventory.html`, `/inventory-item.html?id=4`, `/cart.html`, `/checkout-step-one.html`, `/checkout-step-two.html`, `/checkout-complete.html`.
- Expected: final URL `https://www.saucedemo.com/`; PROTECTED with that pathname (no query string). (Observed)
- Note: the server returns HTTP 404 for the first request, then redirects to `/?/<page>` (200) and the app rewrites the URL. Assert on the final URL and message, not on the `page.goto` response status. Use auto-retrying `expect`.
- Function: `test_protected_pages_require_login` (`negative`, `session`, `security`)

**TC-SESSION-005: Session survives reload and direct navigation** (positive, P2)
- Steps: 1. Reload `/inventory.html`. 2. Go to `/` then to `/inventory.html`.
- Expected: inventory shown after step 2; `/` itself shows the login form (no auto-redirect). Direct navigation observed; `reload()` assumed.
- Function: `test_session_persists_across_navigation` (`session`)

**TC-SESSION-006: Removed or expired session cookie** (edge, P1)
- Steps: 1. `context.clear_cookies()`. 2. Click the cart link.
- Expected: URL `/`; PROTECTED with `/cart.html`. (Observed by expiring the cookie from JavaScript)
- Function: `test_cleared_session_redirects_to_login` (`edge`, `session`)

**TC-SESSION-007: Cookie attributes** (edge, P3)
- Steps: 1. Read `context.cookies()`.
- Expected: `session-username` with path `/`, `sameSite` `Lax`, `secure` False, expiry between 9 and 10 minutes ahead. (Observed: 9.97 min)
- Function: `test_session_cookie_attributes` (`edge`, `session`)

**TC-SESSION-008: Unknown user in forged cookie is rejected** (edge, P2)
- Precondition: fresh context.
- Steps: 1. Add cookie `session-username=nobody` for `www.saucedemo.com`. 2. Go to `/inventory.html`.
- Expected: URL `/`; PROTECTED. Repeat with the locked-out username: same result. (Observed)
- Function: `test_invalid_session_cookie_rejected` (`edge`, `security`)

**TC-SESSION-009: Forged cookie for a valid user bypasses login** (negative, P2, known defect)
- Precondition: fresh context.
- Steps: 1. Add cookie `session-username=<SAUCE_STANDARD_USER>`. 2. Go to `/inventory.html`.
- Expected (secure behaviour): blocked. **Actual (observed): inventory URL is served without a password.** Suggest `xfail(strict=True)` with this reason.
- Function: `test_forged_session_cookie_is_rejected` (`security`, `xfail`)

**TC-SESSION-010: No redirect back to the requested page** (edge, P3)
- Precondition: fresh context.
- Steps: 1. Go to `/cart.html`. 2. Log in.
- Expected: URL `/inventory.html`, not `/cart.html`. (Observed)
- Function: `test_login_after_redirect_lands_on_inventory` (`edge`, `session`)

**TC-SESSION-011: Cart persists across logout** (edge, P3)
- Steps: 1. Add the backpack. 2. Log out. 3. Log in again.
- Expected: cart badge `1`; localStorage `cart-contents` is `[4]`. (Observed; whether intended is an open question)
- Function: `test_cart_persists_after_relogin` (`edge`, `session`)

## 6. Observations

### Defects and risks
1. **Client-side-only authentication:** setting the `session-username` cookie to a valid username grants access without a password.
2. **Locked-out login still writes a session cookie** (`session-username=<locked user>`), and it remained through later failed attempts. Access is still blocked by the route guard.
3. **Stale error after navigation:** the PROTECTED message is kept in `history.state`, so revisiting `/` in the same tab shows it again, even on a later unrelated visit. A new tab is clean. Tests that expect a clean login page must use a fresh context.
4. **Protected URLs return HTTP 404** before the client-side redirect.
5. **Cookie lacks `Secure`** (and is readable by JavaScript).

### Console and network noise (do not fail tests on these)
- `POST https://events.backtrace.io/...` returns 401 on the login page (placeholder `universe`/`token` values), with matching console errors.
- Console error: `Permissions policy violation: unload is not allowed in this document`.

### Accessibility
- Inputs have no visible `<label>`; names come from `aria-label` and placeholders.
- Inputs have no `autocomplete` attributes (browser warning).
- The login page has no `h1`; the only headings are two `h4` credential headings.
- Invalid inputs are marked by CSS class and icon only; `aria-invalid` was not seen in the initial input markup (the error-state attributes were not fully inspected).
- The valid password is printed on the page (intentional for a demo site).

### Flakiness
- `performance_glitch_user` is slow (about 5 s).
- The third-party site can change; assets have hashed file names, so never assert on them.
- Session expiry is about 10 minutes, irrelevant for short tests but relevant if reusing `storage_state`.

### Not explored or not verified
- Waiting out the real 10-minute expiry.
- Rate limiting or account lockout after repeated failures (none noticed during about 20 attempts, not tested deliberately).
- Firefox, WebKit, mobile devices. At 375x667 only layout was checked: no horizontal overflow and the Login button was on screen.
- Multi-tab logout synchronisation.
- Screen reader behaviour and a full automated accessibility scan (`tests/test_aria.py` already scans this page; its results were not run).

### Open questions
- Should the forged-cookie and locked-user-cookie behaviours be reported as failures, or accepted as demo-site limitations (`xfail`)?
- Is cart persistence across logout intended?
