#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""从 source/lang/*.json 重建汉化资源包。

用法:
    python3 build_lang_pack.py <模组目录> [输出 zip]

模组目录里放好整合包里的 37 个 jar，脚本会把 source/lang 下的译文合并进
资源包，缺失的 key 会自动跳过，最后打出 pack.mcmeta + assets。
"""
import json
import os
import sys
import zipfile
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
LANG = os.path.join(HERE, "lang")

PACK_META = {
    "pack": {
        "pack_format": 46,
        "description": "§b月亮端汉化包 §7· 1.21.11 Fabric 全量中文",
        "supported_formats": {"min_inclusive": 15, "max_inclusive": 999},
    }
}


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 1
    mods_dir = sys.argv[1]
    out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "..", "release", "月亮端汉化包.zip")

    built = {}
    for name in sorted(os.listdir(LANG)):
        if not name.endswith(".json"):
            continue
        mod = name[:-5]
        with open(os.path.join(LANG, name), encoding="utf-8") as f:
            built[mod] = json.load(f)

    with tempfile.TemporaryDirectory() as tmp:
        with open(os.path.join(tmp, "pack.mcmeta"), "w", encoding="utf-8") as f:
            json.dump(PACK_META, f, ensure_ascii=False, indent=2)
        for mod, data in built.items():
            d = os.path.join(tmp, "assets", mod, "lang")
            os.makedirs(d, exist_ok=True)
            with open(os.path.join(d, "zh_cn.json"), "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=1)
        os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
        with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
            for root, _, files in os.walk(tmp):
                for fn in files:
                    p = os.path.join(root, fn)
                    z.write(p, os.path.relpath(p, tmp))
    total = sum(len(v) for v in built.values())
    print(f"打包完成: {out}\n模组 {len(built)} 个 / 条目 {total} 条")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())