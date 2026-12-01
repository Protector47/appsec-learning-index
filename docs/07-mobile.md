# Mobile (Android and iOS)

Platform guidance and verification standards for mobile apps, plus the Android component and WebView risks that come up in most reviews.

[Back to the index](../README.md)

## Research write ups

### Android, access to app protected components

Oversecured, 2021. <https://oversecured.com/blog/android-access-to-app-protected-components>

- **Summary:** Research showing how intent forwarding and URI permission grants let other apps reach non exported activities and content providers, with examples from real apps.
- **Root cause:** Exported entry points that pass attacker supplied intents or URIs to internal components.
- **Defensive takeaway:** Keep components unexported by default, review every exported one, and never pass URI permission grant flags through on untrusted data.

## Guides and cheat sheets

### Android Keystore system

Android Developers, 2024. <https://developer.android.com/privacy-and-security/keystore>

- **Summary:** Hardware backed key storage on Android, with options for user authentication binding and key use restrictions.
- **Root cause:** Keys and tokens stored in shared preferences or files in plaintext.
- **Defensive takeaway:** Generate keys inside the Keystore, keep them non exportable, and bind sensitive keys to user authentication.

### Apple Platform Security

Apple Support, 2024. <https://support.apple.com/guide/security/welcome/web>

- **Summary:** Apple's description of hardware security, data protection classes, app sandboxing, and platform services across its devices.
- **Root cause:** Not applicable. Reference material.
- **Defensive takeaway:** Read the data protection sections before choosing how an iOS app stores sensitive data.

### Insecure WebView native bridges

Android Developers, 2024. <https://developer.android.com/privacy-and-security/risks/insecure-webview-native-bridges>

- **Summary:** Risks of exposing native methods to JavaScript in a WebView, and how to restrict which origins can call them.
- **Root cause:** JavaScript interfaces available to any page the WebView loads.
- **Defensive takeaway:** Only load trusted content in WebViews with bridges, and prefer web message listeners with an explicit origin allowlist.

### Intent redirection

Android Developers, 2024. <https://developer.android.com/privacy-and-security/risks/intent-redirection>

- **Summary:** Explains how an exported component that forwards an intent taken from its input lets other apps reach the app's private components.
- **Root cause:** Launching nested intents received from untrusted callers.
- **Defensive takeaway:** Do not forward untrusted intents. If you must, validate the target component and strip grant flags.

### Keychain services

Apple Developer Documentation, 2024. <https://developer.apple.com/documentation/security/keychain-services>

- **Summary:** API reference for storing secrets on iOS, including accessibility classes that control when an item can be read.
- **Root cause:** Tokens in UserDefaults or with overly permissive accessibility classes.
- **Defensive takeaway:** Store tokens in the Keychain with a ThisDeviceOnly accessibility class appropriate to the data.

### Network security configuration

Android Developers, 2024. <https://developer.android.com/privacy-and-security/security-config>

- **Summary:** Declarative control over trusted CAs, cleartext traffic, and certificate pinning for Android apps.
- **Root cause:** Debug trust settings or cleartext allowances shipped to production.
- **Defensive takeaway:** Disable cleartext, keep debug overrides in debug builds only, and pin with a backup key if you pin at all.

### OWASP MASTG

OWASP Mobile Application Security, 2024. <https://mas.owasp.org/MASTG/>

- **Summary:** The testing guide that goes with MASVS, with test cases and tooling notes for Android and iOS.
- **Root cause:** Not applicable. Reference material.
- **Defensive takeaway:** Pair each MASVS control you adopt with the matching MASTG test.

### OWASP MASWE

OWASP Mobile Application Security, 2024. <https://mas.owasp.org/MASWE/>

- **Summary:** Mobile Application Security Weakness Enumeration. A catalog of mobile specific weaknesses that links MASVS controls to MASTG tests.
- **Root cause:** Not applicable. Reference material.
- **Defensive takeaway:** Useful for tagging mobile findings consistently.

### Play Integrity API

Android Developers, 2024. <https://developer.android.com/google/play/integrity>

- **Summary:** Lets your server check that requests come from a genuine, unmodified build of your app on a genuine device.
- **Root cause:** Backends that trust any client that knows the API format.
- **Defensive takeaway:** Verify integrity verdicts on the server for high value actions. Treat it as a risk signal, not as authentication.

### Security guidelines

Android Developers, 2024. <https://developer.android.com/privacy-and-security/security-tips>

- **Summary:** Google's baseline guidance for Android apps, covering data storage, permissions, IPC, networking, WebView, and credentials.
- **Root cause:** Exported components, world readable files, and secrets in the APK.
- **Defensive takeaway:** Start every Android review from this page and the MASVS.

### Supporting associated domains

Apple Developer Documentation, 2024. <https://developer.apple.com/documentation/xcode/supporting-associated-domains>

- **Summary:** The iOS equivalent of verified links, covering universal links, shared web credentials, and the apple-app-site-association file.
- **Root cause:** Same as on Android. Unverified custom schemes can be claimed by other apps.
- **Defensive takeaway:** Use universal links for login and payment flows and keep the association file tightly scoped.

### Verify Android App Links

Android Developers, 2024. <https://developer.android.com/training/app-links/verify-applinks>

- **Summary:** How to verify that your app owns the domains it handles links for, so other apps cannot register for the same links.
- **Root cause:** Custom schemes and unverified links that any app can claim, which matters when links carry OAuth codes or magic login tokens.
- **Defensive takeaway:** Use verified App Links for anything that carries a credential, and never rely on custom URL schemes for OAuth redirects.

## Standards and specifications

### OWASP MASVS

OWASP Mobile Application Security, 2024. <https://mas.owasp.org/MASVS/>

- **Summary:** The verification standard for mobile apps, grouped into storage, crypto, auth, network, platform, code, resilience, and privacy controls.
- **Root cause:** Mobile apps reviewed with web checklists that miss platform specific risks.
- **Defensive takeaway:** Use MASVS as the requirement set for mobile security reviews.

---

Generated from `catalog/entries.yml` by `scripts/build_index.py`. Edit the catalog, not this file.
