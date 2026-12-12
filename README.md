# SIMO downloads

Installers for SIMO, the meeting assistant by Streamline Studio.

- **Windows:** [SIMO-Setup.exe](https://github.com/eslam-sa3d/simo-releases/releases/latest/download/SIMO-Setup.exe) (Windows 10/11, 64-bit)
- **Mac:** [SIMO.dmg](https://github.com/eslam-sa3d/simo-releases/releases/latest/download/SIMO.dmg) (Apple silicon, macOS 14+)

See [Releases](https://github.com/eslam-sa3d/simo-releases/releases) for all versions.

## Mac: Developer ID signing and notarization

The Mac build signs with your Apple Developer ID and has Apple notarize the DMG when these repository secrets are set (Settings › Secrets and variables › Actions). Without them it falls back to the self-made "SIMO Build Signing" certificate, and users open SIMO once with "Open Anyway".

| Secret | What it is |
| --- | --- |
| `DEVELOPER_ID_P12` | Your **Developer ID Application** certificate and its private key, exported from Keychain Access as a .p12, then `base64 -i cert.p12 \| pbcopy` |
| `DEVELOPER_ID_PASSWORD` | The password you chose when exporting the .p12 |
| `NOTARY_KEY_P8` | An App Store Connect API key (Users and Access › Integrations › Team Keys, role Developer): `base64 -i AuthKey_XXXX.p8 \| pbcopy` |
| `NOTARY_KEY_ID` | That key's Key ID |
| `NOTARY_ISSUER_ID` | The Issuer ID shown above the keys list |

Make the certificate once in Xcode › Settings › Accounts › team KB82LV4HG6 › Manage Certificates › + › Developer ID Application, then export it from Keychain Access (My Certificates › right-click › Export).

The first Developer ID build has a new signature, so macOS asks existing Mac users once more for Microphone and Screen & System Audio Recording.
