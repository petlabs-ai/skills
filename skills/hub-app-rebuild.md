# Hub App Rebuild and Verify

Use when a Python desktop app (PySide6 style) has to be fixed, polished and made sellable.

## 1. Audit before touching code
- Find the newest source archive and keep its SHA-256. Unpack into a clean folder.
- Read the dev log and README. List what the app claims to do, then check each claim against a real file.
- Write a gap list: missing files, dead imports, broken routes, missing tests, docs that do not match code.

## 2. Rebuild in a Code chat, in pieces
- One goal per message: structure and imports first, then each subsystem, then docs.
- The brief must stand alone: what the app is, the stack, the folder, what done looks like, what not to touch.
- Ask for a single entry point and a RUN-LOCALLY.md with exact steps.

## 3. Never trust a reported test number
- The commonest failure is a chat that says "67 tests pass" while running zero commands. Judge by the step list.
- Demand real command steps whose stdout shows the runner output, plus the exit code.
- If output looks invented (round numbers, no timings), send it back once: run the command and show the output.
- A pass needs: exact command, real runner summary, exit code 0.

## 4. Say what is verified and what is not
Verified: tests that really ran. Not verified until tested: a real desktop launch, third-party sign-ins, other operating systems, packaging, code signing, licence.

## 5. Before it can be sold
- Launch it on a real desktop and click every screen.
- Package with PyInstaller and test the built artifact.
- Add a licence, a plain install guide and an honest feature list.
- Only then write the listing copy and set the price.

## 6. Reporting
One or two lines: what now works, what a real run proves, what still needs the owner's machine or money.
