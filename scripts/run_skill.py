#!/usr/bin/env python3
"""Python CLI runner for ai-tiktok-shop."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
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
}""")


def build_template() -> Dict[str, str]:
    return {field: "" for field in SKILL_SPEC["requiredFields"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    missing: List[str] = []
    present: List[str] = []
    for field in SKILL_SPEC["requiredFields"]:
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    return {"slug": SKILL_SPEC["slug"], "ready": len(missing) == 0, "present": present, "missing": missing}


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    args = parser.parse_args()
    if args.template:
        Path(args.template).write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        return 0
    if args.validate:
        report = validate_payload(json.loads(Path(args.validate).read_text(encoding="utf-8")))
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    print(json.dumps({"slug": SKILL_SPEC["slug"], "title": SKILL_SPEC["title"], "fields": SKILL_SPEC["requiredFields"]}, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
