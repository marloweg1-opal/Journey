# Journey Portable Navigator

This source candidate runs one local, owner-approved metadata review on a fixed Windows NTFS folder. It starts without inherited scopes and supports metadata inspection only. File changes are unavailable in this portable version. It saves the review decision and derived metadata in a separate, account-protected SQLite store. Keep the local session URL private.

## Start

Use a standard Windows account and Python 3.13 or newer. Open PowerShell in this directory and run:

    py -3 -I -B .\navigator.py

If Windows has no Python launcher, run the same command with the path of your installed Python executable in place of `py -3`. No Python packages need to be installed. Open the full loopback address printed in the terminal. Leave the terminal open while using Navigator and press Ctrl+C to stop it. The default app state directory is `%LOCALAPPDATA%\JourneyPortable`. To start an isolated session, pass `--state` with a path ending in `JourneyPortable` whose parent already exists. Keep the dedicated control directory separate from the folder you want to inspect.

## Make and withdraw a decision

1. Enter an exact folder path and what you want to understand. Journey checks path eligibility and ownership to prepare the review.
2. Review the path and purpose. The Windows dialog is where the owner can authorize and start the check. It defaults to No. The approval expires after five minutes and applies once.
3. Read the result and its coverage. Journey checks at most 128 immediate entries and retains at most 24. It stops between entries when it reaches the time budget. An individual Windows metadata call can take longer. Journey skips held, protected, redirected, and inaccessible locations. Paths or names shown in a receipt stay in the local control directory.
4. Choose **Withdraw this review** to invalidate the pending or running check. It stops at the next check between entries and saves no results for a withdrawn review. Withdrawal does not erase a previously completed receipt. On restart a pending review requires a fresh decision.

## Participation and boundaries

The Guide captures the participant’s purpose, the Escort presents each next step, the Steward retains the observation and its receipt, and the Warden checks read scope, source holds, and protected paths. These responsibilities share one Navigator view and one review flow. The participant can navigate with ordinary form controls, read textual status and coverage, and refuse or withdraw. The candidate has no motion, audio, camera, or artwork. Independent assistive-technology evaluation is pending.

Only the Windows account that owns the target directory can authorize the inspection. The review binds the account, exact directory identity, purpose, bounds, and expiry before opening the native confirmation. The local web boundary and per-launch session link protect the service from ordinary unrelated web requests. The model assumes a trusted Windows account and computer. A program already running as the same account, and machine administrators, are outside that boundary.

The candidate transfers specific controls and workflows from Journey. Installed patrols, Council, apprenticeship, action application and recovery, and machine-specific features are outside this source package. Existing native Windows and Python installations have their own licenses. See [Source and notices](SOURCE_AND_NOTICES.md).

To stop or roll back this candidate, close the portable session and remove its dedicated source copy if desired. Its dedicated state directory contains only portable records and can be kept for recovery or removed by the account owner.
