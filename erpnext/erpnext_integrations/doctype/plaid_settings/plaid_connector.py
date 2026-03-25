# Copyright (c) 2018, Frappe Technologies Pvt. Ltd. and contributors
# For license information, please see license.txt

import json

import frappe
import plaid
from frappe import _
from plaid.api import plaid_api
from plaid.model.country_code import CountryCode
from plaid.model.item_public_token_exchange_request import ItemPublicTokenExchangeRequest
from plaid.model.link_token_create_request import LinkTokenCreateRequest
from plaid.model.link_token_create_request_user import LinkTokenCreateRequestUser
from plaid.model.products import Products
from plaid.model.transactions_get_request import TransactionsGetRequest
from plaid.model.transactions_get_request_options import TransactionsGetRequestOptions

PLAID_ENVIRONMENTS = {
	"sandbox": plaid.Environment.Sandbox,
	"development": plaid.Environment.Development,
	"production": plaid.Environment.Production,
}


class PlaidConnector:
	def __init__(self, access_token=None):
		self.access_token = access_token
		self.settings = frappe.get_single("Plaid Settings")
		self.products = ["transactions"]
		self.client_name = frappe.local.site

		configuration = plaid.Configuration(
			host=PLAID_ENVIRONMENTS.get(self.settings.plaid_env, plaid.Environment.Sandbox),
			api_key={
				"clientId": self.settings.plaid_client_id,
				"secret": self.settings.get_password("plaid_secret"),
			},
		)
		api_client = plaid.ApiClient(configuration)
		self.client = plaid_api.PlaidApi(api_client)

	def get_access_token(self, public_token):
		if public_token is None:
			frappe.log_error("Plaid: Public token is missing")
		request = ItemPublicTokenExchangeRequest(public_token=public_token)
		response = self.client.item_public_token_exchange(request)
		access_token = response["access_token"]
		return access_token

	def get_link_token(self, update_mode=False):
		country_codes = (
			[
				CountryCode("US"),
				CountryCode("CA"),
				CountryCode("FR"),
				CountryCode("IE"),
				CountryCode("NL"),
				CountryCode("ES"),
				CountryCode("GB"),
			]
			if self.settings.enable_european_access
			else [CountryCode("US"), CountryCode("CA")]
		)
		language = frappe.local.lang if frappe.local.lang in ["en", "fr", "es", "nl"] else "en"

		request_kwargs = {
			"client_name": self.client_name,
			"language": language,
			"country_codes": country_codes,
			"user": LinkTokenCreateRequestUser(
				client_user_id=frappe.generate_hash(frappe.session.user, length=32),
			),
		}

		if update_mode:
			request_kwargs["access_token"] = self.access_token
		else:
			request_kwargs["products"] = [Products("transactions")]

		try:
			request = LinkTokenCreateRequest(**request_kwargs)
			response = self.client.link_token_create(request)
		except plaid.ApiException as e:
			error_response = json.loads(e.body)
			error_type = error_response.get("error_type", "")
			if error_type == "INVALID_REQUEST":
				frappe.log_error("Plaid: Invalid request error")
				frappe.msgprint(_("Please check your Plaid client ID and secret values"))
			else:
				frappe.log_error("Plaid: Authentication error")
				frappe.throw(
					_(str(error_response.get("error_message", "Unknown error"))),
					title=_("Authentication Failed"),
				)
		else:
			return response["link_token"]

	def get_transactions(self, start_date, end_date, account_id=None):
		options = TransactionsGetRequestOptions()
		if account_id:
			options = TransactionsGetRequestOptions(account_ids=[account_id])

		try:
			request = TransactionsGetRequest(
				access_token=self.access_token,
				start_date=start_date,
				end_date=end_date,
				options=options,
			)
			response = self.client.transactions_get(request)
			transactions = response["transactions"]

			while len(transactions) < response["total_transactions"]:
				request = TransactionsGetRequest(
					access_token=self.access_token,
					start_date=start_date,
					end_date=end_date,
					options=TransactionsGetRequestOptions(
						offset=len(transactions),
						account_ids=[account_id] if account_id else None,
					),
				)
				response = self.client.transactions_get(request)
				transactions.extend(response["transactions"])

			return transactions
		except plaid.ApiException as e:
			error_response = json.loads(e.body)
			if error_response.get("error_code") == "ITEM_LOGIN_REQUIRED":
				raise PlaidItemError(error_response)
			frappe.log_error("Plaid: Transactions sync error")


class PlaidItemError(Exception):
	"""Raised when a Plaid item requires user attention (e.g., re-authentication)."""

	def __init__(self, error_response):
		self.code = error_response.get("error_code")
		self.message = error_response.get("error_message", "")
		super().__init__(self.message)
