# App Store Listing — Flipping Seven Calculator

This is a draft listing template. See the [published App Store page](https://apps.apple.com/us/app/flipping-seven-calculator/id6756905042) for current features and availability.

---

## App Identity

| Field | Value |
|-------|-------|
| **App Name** (30 chars max) | `Flipping Seven Calculator` |
| **Subtitle** (30 chars max) | `Score tracker for card game` |
| **Bundle ID** | `com.tcraig.flip7calculator.ios` |
| **SKU** | `flip7calculator` |
| **Primary Language** | English (U.S.) |

---

## Category

| Field | Recommendation |
|-------|----------------|
| **Primary Category** | Utilities |
| **Secondary Category** | Games → Card |

> Tip: "Utilities" often has less competition than "Games" and fits a score-tracker app well.

---

## Keywords (100 characters max, comma-separated)

```
card game,score tracker,score keeper,card score,game calculator,round history,board game scorer
```

*(98 characters — adjust as needed)*

---

## Description

### Short Promotional Text (170 chars max, can be updated without review)

```
Track scores for card games quickly and accurately. Supports multiple players, undo, and automatic bonus calculation.
```

### Full Description (4000 chars max)

```
Flipping Seven Calculator keeps score for your whole table on one iPhone or iPad.

FEATURES
• Multi-player support — add as many players as you need
• Quick card entry — tap to log each card drawn
• Automatic scoring — calculates bonuses (×2 multipliers, +5/+10 modifiers, seven-card bonus) instantly
• Round-by-round history — review past rounds at a glance
• Undo support — made a mistake? Roll it back
• Customizable themes — light, dark, or system preference
• Haptic feedback — satisfying taps as you play
• Offline-first — no internet required, your data stays on your device

HOW IT WORKS
1. Add player names before you start.
2. As cards are drawn, tap the corresponding number or modifier.
3. When a player busts or stops, end their turn.
4. View cumulative scores and crown the winner!

PRIVACY
This app collects no personal data. All game data is stored locally on your device and is never uploaded anywhere.

---
Flipping Seven Calculator is an independent scorekeeping app.
```

---

## What's New (Release Notes)

Use for each new version submitted.

### Version 1.0

```
Initial release — track scores with ease!
```

---

## Privacy Policy

[Published privacy policy](https://btuckerc.dev/privacy/flipping-seven-calculator)

---

## Support Information

| Field | Your Value |
|-------|------------|
| **Support URL** | `https://___________` (can be GitHub Issues, personal site, etc.) |
| **Marketing URL** (optional) | |
| **Contact Email** | `___________@_____` |

---

## App Review Information

| Field | Value |
|-------|-------|
| **Demo Account Required?** | No |
| **Notes for Reviewer** | This is a simple score-tracking utility for card games. Launch the app, add player names, and tap cards to track scores. No login or network access required. |

---

## Age Rating Questionnaire

Answer **No** to all content questions (violence, gambling, etc.) unless you've added something beyond basic score tracking.

| Content Type | Answer |
|--------------|--------|
| Cartoon or Fantasy Violence | No |
| Realistic Violence | No |
| Gambling | No |
| Contests | No |
| Alcohol, Tobacco, Drugs | No |
| Sexual Content | No |
| Profanity | No |
| Horror/Fear | No |
| Medical/Treatment Info | No |
| Mature/Suggestive Themes | No |
| Simulated Gambling | No |
| Unrestricted Web Access | No |

**Expected Rating:** 4+ (suitable for all ages)

---

## App Privacy (App Store Connect Data Collection)

When asked "Does this app collect any user data?", select:

**☑ No, we do not collect data from this app**

This sets the App Privacy label to "Data Not Collected".

---

## Screenshots Checklist

App Store Connect requires screenshots for each device class you support. Since `TARGETED_DEVICE_FAMILY = "1,2"` (iPhone + iPad), you need both.

### iPhone (required sizes — provide at least one)

| Size | Device Examples | Resolution |
|------|-----------------|------------|
| 6.7" | iPhone 15 Pro Max, 14 Pro Max | 1290 × 2796 |
| 6.5" | iPhone 14 Plus, 11 Pro Max | 1284 × 2778 |
| 5.5" | iPhone 8 Plus, 7 Plus | 1242 × 2208 |

### iPad (required if supporting iPad)

| Size | Device Examples | Resolution |
|------|-----------------|------------|
| 12.9" (6th gen) | iPad Pro 12.9" | 2048 × 2732 |
| 12.9" (2nd gen) | iPad Pro 12.9" (older) | 2048 × 2732 |

### Screenshot Suggestions

1. **Game Setup** — show the player entry screen with a few names
2. **Active Round** — mid-game with cards selected and scores visible
3. **Score Summary** — end-of-round or multi-round leaderboard
4. **Settings** — show theme options
5. **Seven-card bonus** — highlight the 7-card bonus indicator

> Tip: Use Xcode Simulator or a real device to capture. Consider adding device frames via tools like Screenshots.pro or Rotato.

---

## App Icon Checklist

Your asset catalog already includes:
- [x] `AppIcon-1024.png` (standard)
- [x] `AppIcon-1024-dark.png` (dark mode variant)
- [x] `AppIcon-1024-tinted.png` (tinted variant)

Ensure:
- [ ] No alpha channel / transparency
- [ ] No rounded corners (iOS applies them automatically)
- [ ] sRGB color space recommended

---

## Pre-Submission Checklist

- [ ] Bundle ID matches App Store Connect app record
- [ ] Version number (`MARKETING_VERSION`) is correct (currently `1.0`)
- [ ] Build number (`CURRENT_PROJECT_VERSION`) increments with each upload
- [ ] Archive built with **Release** configuration
- [ ] Tested on real device (not just Simulator)
- [ ] Privacy Policy URL is live and accessible
- [ ] Support URL is live and accessible
- [ ] All required screenshots uploaded
- [ ] App Review notes filled in
- [ ] Export compliance answered (set to NO in build settings)

---

## Notes

- **Localization**: Currently English only. Add more languages in Xcode's String Catalogs if desired.

---

*Document generated for flip7calculator — good luck with your submission!*



