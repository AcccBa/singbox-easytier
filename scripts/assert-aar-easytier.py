#!/usr/bin/env python3
"""断言 libbox.aar 里的 libbox.so 真的把 EasyTier 出站编进去了。

为什么需要：libbox 的构建 tag 来自 experimental/libbox/ffi.json 的 build.tags，
不是 release/DEFAULT_BUILD_TAGS_*。上游 Makefile 的 BUILD_LIBBOX 不传 $(TAGS)。
所以只要 ffi.json 漏了 with_easytier，AAR 里编进去的就是 include/easytier_stub.go，
产物照样能构建成功、能签名、能装，直到手机上创建服务才报
「EasyTier is not included in this build」。这一步在 CI 里用二进制内容当场判掉。
"""
import sys
import zipfile

STUB = b'EasyTier is not included in this build'
REAL = b'easytier instance started: '


def main() -> int:
    if len(sys.argv) != 2:
        print('用法: assert-aar-easytier.py <libbox.aar>')
        return 2
    path = sys.argv[1]
    with zipfile.ZipFile(path) as z:
        sos = [n for n in z.namelist() if n.endswith('libbox.so')]
        if not sos:
            print(f'FATAL: {path} 里找不到 libbox.so（AAR 结构变了？）')
            return 1
        failed = False
        for name in sos:
            data = z.read(name)
            has_stub = STUB in data
            has_real = REAL in data
            verdict = 'OK' if (has_real and not has_stub) else 'BAD'
            print(f'  {name}: {len(data)} B  stub={has_stub}  real={has_real}  -> {verdict}')
            if verdict == 'BAD':
                failed = True
        if failed:
            print('FATAL: 有 libbox.so 没把 EasyTier 编进去（ffi.json build.tags 缺 with_easytier）')
            return 1
    print(f'PASS: {path} 内 {len(sos)} 个 libbox.so 均含真实 EasyTier 出站')
    return 0


if __name__ == '__main__':
    sys.exit(main())
