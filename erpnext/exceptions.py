import frappe


# accounts
class PartyFrozen(frappe.ValidationError):
	pass


class InvalidAccountCurrency(frappe.ValidationError):
	pass


class InvalidCurrency(frappe.ValidationError):
	pass


class PartyDisabled(frappe.ValidationError):
	pass


class InvalidAccountDimensionError(frappe.ValidationError):
	pass


class MandatoryAccountDimensionError(frappe.ValidationError):
	pass


class ReportingCurrencyExchangeNotFoundError(frappe.ValidationError):
	pass


# controllers - accounts
class AccountMissingError(frappe.ValidationError):
	pass


class InvalidQtyError(frappe.ValidationError):
	pass


class OverBillingError(frappe.ValidationError):
	pass


class OverAllowanceError(frappe.ValidationError):
	pass


# controllers - stock
class BatchExpiredError(frappe.ValidationError):
	pass


class StockOverReturnError(frappe.ValidationError):
	pass


# controllers - quality inspection
class QualityInspectionRequiredError(frappe.ValidationError):
	pass


class QualityInspectionRejectedError(frappe.ValidationError):
	pass


class QualityInspectionNotSubmittedError(frappe.ValidationError):
	pass


# controllers - items
class ItemVariantExistsError(frappe.ValidationError):
	pass


class InvalidItemAttributeValueError(frappe.ValidationError):
	pass
