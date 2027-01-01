#!/usr/bin/env node
/**
 * visual_capture.mjs — 通用多断点视觉截图与 100% 局部裁切采集脚本。
 *
 * 用法：
 *   node scripts/visual_capture.mjs --url http://127.0.0.1:5173 --out ./visual-evidence/before
 *   node scripts/visual_capture.mjs --file ./index.html --out ./visual-evidence/after
 *   node scripts/visual_capture.mjs --url http://127.0.0.1:5173 --out ./after --crops
 *
 * 特性：
 * - 自动按 1440x900（桌面）、768x1024（平板）、375x812（手机）三档固定视口截屏；
 * - 传入 --file 时自动起本地临时 127.0.0.1 HTTP 静态服务，避免 file:// 不透明源坑；
 * - 传入 --crops 时在桌面 1440x900 视口额外导出「中心 + 四角」480x270 原始像素裁切图；
 * - 无 Playwright 环境时退出码 2 并给出清晰降级指引，绝不假装通过。
 */

import fs from "node:fs";
import http from "node:http";
import path from "node:path";

const VIEWPORTS = [
  { name: "desktop-1440x900", width: 1440, height: 900 },
  { name: "tablet-768x1024", width: 768, height: 1024 },
  { name: "mobile-375x812", width: 375, height: 812 },
];

const MIME = {
  ".html": "text/html; charset=utf-8",
  ".htm": "text/html; charset=utf-8",
  ".css": "text/css; charset=utf-8",
  ".js": "application/javascript; charset=utf-8",
  ".mjs": "application/javascript; charset=utf-8",
  ".json": "application/json; charset=utf-8",
  ".svg": "image/svg+xml",
  ".png": "image/png",
  ".jpg": "image/jpeg",
  ".jpeg": "image/jpeg",
  ".webp": "image/webp",
  ".woff2": "font/woff2",
};

function parseArgs(argv) {
  const args = { url: "", file: "", out: "", crops: false, waitMs: 600 };
  for (let i = 0; i < argv.length; i++) {
    const k = argv[i];
    if (k === "--url") args.url = argv[++i] || "";
    else if (k === "--file") args.file = argv[++i] || "";
    else if (k === "--out") args.out = argv[++i] || "";
    else if (k === "--crops") args.crops = true;
    else if (k === "--wait") args.waitMs = Number(argv[++i] || 600);
    else if (k === "--help" || k === "-h") {
      console.log(
        "用法: node visual_capture.mjs (--url <URL> | --file <HTML>) --out <输出目录> [--crops] [--wait 600]"
      );
      process.exit(0);
    }
  }
  return args;
}

function startStaticServer(rootDir) {
  return new Promise((resolve, reject) => {
    const server = http.createServer((req, res) => {
      const cleanPath = decodeURIComponent((req.url || "/").split("?")[0]);
      const target = path.resolve(rootDir, "." + cleanPath);
      if (!target.startsWith(rootDir)) {
        res.writeHead(403);
        res.end("Forbidden");
        return;
      }
      fs.readFile(target, (err, data) => {
        if (err) {
          res.writeHead(404);
          res.end("Not Found");
          return;
        }
        const ext = path.extname(target).toLowerCase();
        res.writeHead(200, { "Content-Type": MIME[ext] || "application/octet-stream" });
        res.end(data);
      });
    });
    server.on("error", reject);
    server.listen(0, "127.0.0.1", () => {
      const addr = server.address();
      resolve({ server, port: addr.port });
    });
  });
}

async function main() {
  const args = parseArgs(process.argv.slice(2));
  if ((!args.url && !args.file) || !args.out) {
    console.error("参数错误：必须提供 (--url 或 --file) 以及 --out。");
    process.exit(2);
  }

  let playwright;
  try {
    playwright = await import("playwright");
  } catch {
    console.error(
      "[视觉采集降级] 当前 Node 环境未安装 playwright。\n" +
        "若无法运行浏览器采集，请在 ui-polish-report.md 中明写「前后对比：未采集（缺运行环境）→ 待实机视觉验收」，禁止编造已对比。"
    );
    process.exit(2);
  }

  fs.mkdirSync(args.out, { recursive: true });
  let server = null;
  let targetUrl = args.url;

  if (args.file) {
    const absFile = path.resolve(args.file);
    if (!fs.existsSync(absFile)) {
      console.error(`文件不存在：${absFile}`);
      process.exit(2);
    }
    const rootDir = path.dirname(absFile);
    const started = await startStaticServer(rootDir);
    server = started.server;
    targetUrl = `http://127.0.0.1:${started.port}/${encodeURIComponent(path.basename(absFile))}`;
  }

  const browser = await playwright.chromium.launch({
    headless: true,
    args: ["--disable-dev-shm-usage"],
  });

  const saved = [];
  try {
    for (const vp of VIEWPORTS) {
      const context = await browser.newContext({
        viewport: { width: vp.width, height: vp.height },
        deviceScaleFactor: 1,
      });
      const page = await context.newPage();
      await page.goto(targetUrl, { waitUntil: "networkidle", timeout: 20000 });
      if (args.waitMs > 0) await page.waitForTimeout(args.waitMs);

      const fullPath = path.join(args.out, `${vp.name}.png`);
      await page.screenshot({ path: fullPath, fullPage: false });
      saved.push(fullPath);

      if (args.crops && vp.name === "desktop-1440x900") {
        const cw = 480;
        const ch = 270;
        const regions = [
          { name: "crop-top-left", x: 0, y: 0 },
          { name: "crop-top-right", x: vp.width - cw, y: 0 },
          { name: "crop-bottom-left", x: 0, y: vp.height - ch },
          { name: "crop-bottom-right", x: vp.width - cw, y: vp.height - ch },
          { name: "crop-center", x: Math.floor((vp.width - cw) / 2), y: Math.floor((vp.height - ch) / 2) },
        ];
        for (const r of regions) {
          const cp = path.join(args.out, `${r.name}.png`);
          await page.screenshot({ path: cp, clip: { x: r.x, y: r.y, width: cw, height: ch } });
          saved.push(cp);
        }
      }
      await context.close();
    }
  } finally {
    await browser.close();
    if (server) server.close();
  }

  console.log(`已采集 ${saved.length} 张视觉证据图：`);
  for (const s of saved) console.log(`  - ${s}`);
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
