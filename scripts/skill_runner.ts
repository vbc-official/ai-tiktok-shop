import fs from "node:fs";
import path from "node:path";

export interface AiSkillSpec {
  slug: string;
  title: string;
  description: string;
  prompts: string[];
  requiredFields: string[];
}

export const SKILL_SPEC: AiSkillSpec = {
  "slug": "ai-tiktok-shop",
  "title": "AI TikTok Shop - Write TikTok Shop sales and livestream scripts | Viết kịch bản bán hàng và livestream",
  "description": "Write TikTok Shop sales and livestream scripts. Viết kịch bản bán hàng và livestream. Target: TikTok Sellers / Người bán trên TikTok.",
  "prompts": [
    "Người dùng cần viết kịch bản video ngắn 30-45 giây gắn giỏ hàng góc trái để chạy chuyển đổi tự nhiên hoặc chạy quảng cáo GMV Max",
    "Người dùng cần lên lịch trình phiên Livestream (1-3 tiếng) gồm khung giờ vàng, mini-game giữ chân, thứ tự tung deal mồi/flash deal và lời thoại chốt đơn liên tục",
    "Người dùng muốn rà soát (audit) và viết lại lời thoại cũ đang bị TikTok cảnh báo lỗi từ cấm, cam kết quá đà hoặc dính lỗi điều hướng nền tảng khác"
  ],
  "requiredFields": [
    "goal",
    "context",
    "audience",
    "outputFormat"
  ]
};

export function createTemplate(): Record<string, string> {
  const out: Record<string, string> = {};
  for (const f of SKILL_SPEC.requiredFields) out[f] = "";
  return out;
}

export function validateInput(payload: Record<string, unknown>): { slug: string; ready: boolean; missing: string[] } {
  const missing = SKILL_SPEC.requiredFields.filter((f) => {
    const v = payload[f];
    return v === undefined || v === null || String(v).trim() === "";
  });
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, missing };
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  const args = process.argv.slice(2);
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    console.log(JSON.stringify(validateInput(parsed), null, 2));
  } else {
    console.log(JSON.stringify({ slug: SKILL_SPEC.slug, title: SKILL_SPEC.title, fields: SKILL_SPEC.requiredFields }, null, 2));
  }
}
