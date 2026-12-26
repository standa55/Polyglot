import vue from "@vitejs/plugin-vue";
import { configDefaults, defineConfig } from "vitest/config";
import { cannedAnswers, textsByKey, withoutPainters } from "./apps/web/test/screens/vite-plugins";

const shared = {
  globals: true,
  // Longer than a wait in test/patient-wait.ts, so a failed wait names what it waited for. Some game simulations also
  // take most of the default five seconds when every core is busy.
  testTimeout: 15_000,
};

export default defineConfig({
  test: {
    // Since Node 25 it has a `localStorage` of its own, empty without a file, which would hide the make-believe browser's.
    // Here and not in the project that needs it: a project's own flags do not reach the workers.
    poolOptions: { forks: { execArgv: ["--no-experimental-webstorage"] } },
    coverage: {
      provider: "v8",
    },
    projects: [
      {
        test: {
          ...shared,
          name: "unit",
          setupFiles: ["./packages/core/src/test-setup.ts", "./test/patient-wait.ts"],
          // Exclude agent-local worktrees/scratch (e.g. .claude/worktrees/*) from test collection,
          // and the real-DB integration lane (Task 71) so `pnpm test` stays fast and mock-only.
          exclude: [...configDefaults.exclude, "**/.claude/**", "**/*.integration.test.ts", "apps/web/test/screens/**"],
        },
      },
      {
        // Whole pages of the learner's site in a make-believe browser, worked from the outside.
        plugins: [cannedAnswers(), textsByKey(), withoutPainters(), vue()],
        // The Vue plugin looks for one `vue` from the root, and only the site has it.
        root: "apps/web",
        css: { postcss: { plugins: [] } },
        test: {
          ...shared,
          name: "screens",
          include: ["test/screens/**/*.test.ts"],
          environment: "happy-dom",
          // The first scenario of a file also compiles the whole site, which takes over 15 seconds beside the other tests.
          testTimeout: 60_000,
        },
      },
    ],
  },
});
