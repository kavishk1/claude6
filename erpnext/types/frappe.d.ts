/**
 * Type declarations for Frappe Framework globals.
 *
 * These provide basic TypeScript type information for new .ts files.
 * This is a starting point — add more specific types as needed.
 */

declare const frappe: {
	call: (args: Record<string, unknown>) => Promise<unknown>;
	xcall: (method: string, args?: Record<string, unknown>) => Promise<unknown>;
	get_doc: (doctype: string, name?: string) => Promise<Record<string, unknown>>;
	get_list: (
		doctype: string,
		args?: Record<string, unknown>
	) => Promise<Record<string, unknown>[]>;
	db: {
		get_value: (
			doctype: string,
			filters: string | Record<string, unknown>,
			fieldname: string | string[]
		) => Promise<unknown>;
		get_list: (args: Record<string, unknown>) => Promise<Record<string, unknown>[]>;
		exists: (doctype: string, name: string) => Promise<boolean>;
	};
	model: {
		with_doc: (doctype: string, name: string, callback?: () => void) => Promise<unknown>;
	};
	ui: {
		form: {
			on: (doctype: string, events: Record<string, unknown>) => void;
		};
	};
	msgprint: (msg: string | Record<string, unknown>) => void;
	throw: (msg: string) => never;
	show_alert: (args: Record<string, unknown>) => void;
	confirm: (msg: string, onyes: () => void, onno?: () => void) => void;
	prompt: (...args: unknown[]) => void;
	provide: (namespace: string) => void;
	route_options: Record<string, unknown>;
	boot: Record<string, unknown>;
	session: { user: string };
	local: { lang: string; site: string };
	utils: Record<string, (...args: unknown[]) => unknown>;
	[key: string]: unknown;
};

declare const __: (msg: string, args?: unknown[], context?: string) => string;
declare const cur_frm: Record<string, unknown> | null;
declare const cur_dialog: Record<string, unknown> | null;
declare const cur_page: Record<string, unknown> | null;
declare const cur_list: Record<string, unknown> | null;
declare const locals: Record<string, Record<string, Record<string, unknown>>>;

declare const cint: (val: unknown) => number;
declare const cstr: (val: unknown) => string;
declare const flt: (val: unknown, precision?: number) => number;
declare const is_null: (val: unknown) => boolean;
declare const in_list: (list: unknown[], val: unknown) => boolean;

declare const $: JQueryStatic;
declare const jQuery: JQueryStatic;
declare const moment: typeof import("moment");

declare const erpnext: Record<string, unknown>;
declare const Vue: unknown;
