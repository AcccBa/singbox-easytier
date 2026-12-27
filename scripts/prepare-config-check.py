#!/usr/bin/env python3
"""把真机配置脱敏副本转成 Linux 上可 check 的临时副本。

用途：CI 门用真二进制跑 `sing-box check`，但 Android 专有开关在 Linux 会在
initialize network manager 阶段被拒（实测 override_android_vpn is only
supported on Android）。那是平台运行期限制，不是配置写错，故只在校验副本剥掉，
仓库里的 phone_singbox.check.json 保持与真机一致。
"""
import json
import sys

ANDROID_ONLY = ('override_android_vpn',)


def main() -> int:
    src, dst = sys.argv[1], sys.argv[2]
    data = json.load(open(src, encoding='utf8'))
    stripped = []
    for key in ANDROID_ONLY:
        if key in data.get('route', {}):
            data['route'].pop(key)
            stripped.append('route.' + key)
    json.dump(data, open(dst, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
    print('剥掉 Android 专有字段:', ', '.join(stripped) if stripped else '无')
    return 0


if __name__ == '__main__':
    sys.exit(main())
