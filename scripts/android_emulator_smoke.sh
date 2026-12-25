#!/usr/bin/env bash
set -euo pipefail

mkdir -p dist
APK=app/build/outputs/apk/release/app-release.apk

adb install -r "$APK"
adb shell pm clear com.qwazc.embeddedquiz >/dev/null
adb shell am start -W -n com.qwazc.embeddedquiz/.MainActivity
sleep 8
adb exec-out screencap -p > dist/android-gate.png

# Dismiss the launch copyright/about gate with "我知道了".
adb shell input tap 540 1968
sleep 2
adb exec-out screencap -p > dist/android-day.png

# Start on an option near the lower half of the card: left swipe -> next question.
adb shell input swipe 850 1300 180 1300 350
sleep 2
adb exec-out screencap -p > dist/android-q2.png

# Right swipe back to question 1. Any accidental option click would make this differ from the first frame.
adb shell input swipe 180 1300 850 1300 350
sleep 2
adb exec-out screencap -p > dist/android-back-q1.png

# Theme button in the top-right header.
adb shell input tap 950 145
sleep 2
adb exec-out screencap -p > dist/android-night.png

adb shell uiautomator dump /sdcard/window.xml || true
adb shell cat /sdcard/window.xml > dist/ui.xml || true
adb logcat -d -t 800 | grep -E "FATAL EXCEPTION| E AndroidRuntime:" > dist/crash.txt || true
test ! -s dist/crash.txt
