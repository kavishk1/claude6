import { defineConfig } from "vitest/config";

export default defineConfig({
	test: {
		globals: true,
		environment: "jsdom",
		include: ["erpnext/**/*.test.{js,mjs}"],
		exclude: ["**/node_modules/**", "**/dist/**"],
		coverage: {
			provider: "v8",
			reporter: ["text", "json-summary"],
			include: ["erpnext/**/*.{js,mjs,ts,mts}"],
			exclude: ["**/node_modules/**", "**/dist/**", "**/*.test.*"],
		},
	},
});
