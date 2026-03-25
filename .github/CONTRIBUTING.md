### Introduction (first timers)

Thank you for your interest in raising an Issue with ERPNext. An Issue could mean a bug report or a request for a missing feature. By raising a bug report, you are contributing to the development of ERPNext and this is the first step of participating in the community. Bug reports are very helpful for developers as they quickly fix the issue before other users start facing it.

Feature requests are also a great way to take the product forward. New ideas can come in any user scenario and the issue list also acts a roadmap of future features.

When you are raising an Issue, you should keep a few things in mind. Remember that the developer does not have access to your machine so you must give all the information you can while raising an Issue. If you are suggesting a feature, you should be very clear about what you want.

The Issue list is not the right place to ask a question or start a general discussion. If you want to do that , then the right place is the forum [https://discuss.frappe.io](https://discuss.frappe.io/c/erpnext/6).

### Reply and Closing Policy

If your issue is not clear or does not meet the guidelines, then it will be closed. If it is closed, please supply the information asked and re-open it.

### General Issue Guidelines

1. **Search existing Issues:** Before raising a Issue, search if it has been raised before. Maybe add a 👍 or give additional help by creating a mockup if it is not already created.
1. **Report each issue separately:** Don't club multiple, unreleated issues in one note.
1. **Brief:** Please don't include long explanations. Use screenshots and bullet points instead of descriptive paragraphs.

### Bug Report Guidelines

1. **Steps to Reproduce:** The bug report must have a list of steps needed to reproduce a bug. If we cannot reproduce it, then we cannot solve it.
1. **Version Number:** Please add the version number in your report. Often a bug is fixed in the latest version
1. **Clear Title:** Add a clear subject to your bug report like "Unable to submit Purchase Order without Basic Rate" instead of just "Cannot Submit"
1. **Screenshots:** Screenshots are a great way of communicating issues. Try adding annotations or using LiceCAP to take a screencast in `gif`.

### Feature Request Guidelines

1. **Clarity:** Clearly specify how do you want the feature to behave. Don't just say "I would like multiple PDF formats", say that "Ability to add multiple print formats for customers with different languages".
1. **Solution:** Try and identify how the feature should look like.
1. **Mockups:** Mockups are a great way to explain your requirement.

### What if my Issue is closed

Don't worry, take the feedback, supply the correct information and re-open it!

---

## Developer Guidelines

### Error Handling Patterns

ERPNext uses a consistent set of error handling patterns. When contributing code, follow these conventions:

#### 1. Validation Errors (use `frappe.throw`)

For user-facing validation errors that should stop execution, always use `frappe.throw()` with a translated message and, where appropriate, a custom exception class:

```python
# Standard validation error
frappe.throw(_("Posting Date is required"), title=_("Missing Field"))

# With a custom exception class (preferred for programmatic handling)
frappe.throw(
    _("Row #{0}: {1} is not a valid account").format(row.idx, row.account),
    exc=InvalidAccountError,
)
```

**Do not** use `raise frappe.ValidationError(...)` directly — always go through `frappe.throw()`.

#### 2. Non-blocking Warnings (use `frappe.msgprint`)

For warnings that should inform the user but not stop execution:

```python
frappe.msgprint(
    _("No items found matching the given criteria"),
    indicator="orange",
    alert=True,
)
```

#### 3. Silent Failures (avoid)

Do not silently return `None` or an empty value when an error condition is met. Either throw an error or log a warning:

```python
# Bad - silent failure
if not account:
    return

# Good - explicit error
if not account:
    frappe.throw(_("Account is required to proceed"))

# Good - log if non-critical
if not account:
    frappe.log_error("Expected account was not found", title="Missing Account")
```

#### 4. Exception Logging

For unexpected exceptions in background jobs or integrations, use `frappe.log_error()`:

```python
try:
    sync_external_service()
except Exception:
    frappe.log_error("External service sync failed")
```

#### SQL Query Patterns

Always use parameterized queries. Never use f-strings or `.format()` to interpolate **values** into SQL:

```python
# Good - parameterized values
frappe.db.sql("SELECT name FROM `tabItem` WHERE item_code = %s", item_code)

# Good - QueryBuilder (preferred for complex queries)
Item = frappe.qb.DocType("Item")
query = frappe.qb.from_(Item).select(Item.name).where(Item.item_code == item_code)

# Acceptable - .format() for trusted internal table/field names only
frappe.db.sql("DELETE FROM `tab{doctype}` WHERE company = %s".format(doctype=doctype), company)

# Bad - f-string SQL (never use)
frappe.db.sql(f"SELECT * FROM `tabItem` WHERE name = '{name}'")
```
