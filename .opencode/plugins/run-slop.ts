import { spawn } from "node:child_process";
import { isAbsolute, resolve } from "node:path";

import { Plugin } from "@opencode/plugin";

interface RunSlopResult {
  stdout: string;
  stderr: string;
  exitCode: number | null;
}

function runSlop(projectRoot: string, file: string, signal: AbortSignal): Promise<RunSlopResult> {
  return new Promise((resolvePromise, reject) => {
    const child = spawn("uv", ["run", "--no-active", "sloperator.py", file], {
      cwd: projectRoot,
      signal,
      stdio: ["ignore", "pipe", "pipe"],
    });

    let stdout = "";
    let stderr = "";

    child.stdout.setEncoding("utf8");
    child.stderr.setEncoding("utf8");
    child.stdout.on("data", (chunk: string) => {
      stdout += chunk;
    });
    child.stderr.on("data", (chunk: string) => {
      stderr += chunk;
    });

    child.on("error", reject);
    child.on("close", (exitCode) => {
      resolvePromise({ stdout, stderr, exitCode });
    });
  });
}

export default Plugin.define({
  id: "sloperator.run-slop",
  setup: async (ctx) => {
    const projectRoot = ctx.location.directory;

    await ctx.tool.transform((tools) => {
      tools.add({
        name: "run_slop",
        description:
          "Run a SlopLang program with the Sloperator interpreter and return its stdout, stderr, and exit code as JSON.",
        input: {
          type: "object",
          properties: {
            path: {
              type: "string",
              description: "Path to the .slop file, relative to the project root or absolute.",
            },
          },
          required: ["path"],
          additionalProperties: false,
        },
        options: { codemode: false },
        execute: async (input, context) => {
          const { path } = input as { path: string };
          const file = isAbsolute(path) ? path : resolve(projectRoot, path);
          const result = await runSlop(projectRoot, file, context.signal);

          return {
            content: JSON.stringify(result),
            metadata: { path: file, exitCode: result.exitCode },
          };
        },
      });
    });
  },
});
