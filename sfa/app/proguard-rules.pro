# Add project specific ProGuard rules here.
# You can control the set of applied configuration files using the
# proguardFiles setting in build.gradle.
#
# For more details, see
#   http://developer.android.com/guide/developing/tools/proguard.html

# If your project uses WebView with JS, uncomment the following
# and specify the fully qualified class name to the JavaScript interface
# class:
#-keepclassmembers class fqcn.of.javascript.interface.for.webview {
#   public *;
#}

# Uncomment this to preserve the line number information for
# debugging stack traces.
#-keepattributes SourceFile,LineNumberTable

# If you keep the line number information, uncomment this to
# hide the original source file name.
#-renamesourcefileattribute SourceFile

-keep class com.itsaky.androidide.treesitter.** { *; }
-keep class io.nekohasekai.sfa.xposed.XposedInit* { *; }
-keep class io.nekohasekai.sfa.vendor.ShizukuPrivilegedService { public <init>(); }

# These compile-time stubs must retain their framework names so the boot
# classloader resolves Android's real hidden Binder interfaces at runtime.
-keep class android.content.IIntentReceiver { *; }
-keep class android.content.IIntentSender { *; }
-keep class android.content.IIntentSender$Stub { *; }

-dontwarn io.github.libxposed.annotation.**
-keep class io.nekohasekai.sfa.xposed.XposedInit { public *; }
-keep class io.nekohasekai.sfa.xposed.XposedLegacyInit { public *; }

# --- 内嵌 EasyTier 的绑定层（本仓维护说明，2026-12-27 改写）---
# 历史：2026-10-19 曾加 `-keep class go.** / libbox.**`，针对 gomobile 绑定层。
# 实测校正：加与不加产物 sha256 完全一致（342e0465…，两次不同 runner 同源码）
#       => aar 自带的 consumer 规则确实生效，绑定类本来就被 R8 保留。
# 现状：本基线 libbox 改由 `go tool sing-ffi` 出包，Java 包名已不是 `libbox.**`，
#       那两条 gomobile 专属 keep 属空转，故撤除；继续依赖 aar 的 consumer 规则。
# 若将来产物出现绑定类被改名的症状，再按 sing-ffi 实际生成的包名补 keep。
