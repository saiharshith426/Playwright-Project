# AI-Assisted Locator Identification

## Tool Used
- Claude AI
- Playwright MCP
- Python Playwright

## Application
[Tricentis Demo Web Shop – Registration Page](https://demowebshop.tricentis.com/register)

## Objective
Use AI-assisted browser inspection to identify reliable Playwright locators for registration form elements.

## Process
1. Connected Claude Desktop to Playwright MCP.
2. Asked Claude to open and inspect the registration page.
3. Requested locators for all registration form elements.
4. Claude executed each locator in the browser.
5. Verified that all eight locators matched exactly one intended element.
6. Compared the suggested locators with the existing RegisterPage POM implementation.

## AI-Identified Locators

| Element | Suggested Locator |
|---|---|
| Male | `page.get_by_label("Male", exact=True)` |
| Female | `page.get_by_label("Female")` |
| First Name | `page.get_by_label("First name:")` |
| Last Name | `page.get_by_label("Last name:")` |
| Email | `page.get_by_label("Email:")` |
| Password | `page.get_by_label("Password:", exact=True)` |
| Confirm Password | `page.get_by_label("Confirm password:")` |
| Register | `page.get_by_role("button", name="Register")` |

## Important Finding
Using `exact=True` avoids ambiguous label matching.

For example:
- `Male` could partially match `Female`.
- `Password:` could partially match `Confirm password:`.

## Comparison with Existing Framework
The existing `RegisterPage` class uses ID-based locators.

Examples:
- `#FirstName`
- `#LastName`
- `#Email`
- `#Password`
- `#ConfirmPassword`

Both approaches were verified against the registration page. Existing ID-based locators were retained because they were already working correctly in the automation framework.

## Outcome
- Eight locators identified using AI.
- All eight matched exactly one intended element.
- Existing Page Object Model implementation reviewed.
- No unnecessary code changes made.

