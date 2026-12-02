# SKELLY UI AGENT SOURCE-OF-TRUTH 🩻

Any request for the "current UI", "show my UI", or a UI screenshot **must** refer to this repo's actual current JUCE `AudioProcessorEditor` C++ and generate screenshots from that compiled editor, locally if possible.

- **Never** generate illustrative UI art, present a WAV audio rendering as a UI snapshot, or call an old prebuilt PNG the current interface after source changes.
- Standard **four actual scenes**: default, real control/menu, active, one *supported* alternate theme/state. For a full responsive audit use `--full`.
- Shared builder/registry: `skellyruno/skellcore-vst-template/tools/quick4_projects.py`.
- Source policy/rollout: `skellyruno/skellcore-vst-template/docs/PLUGIN_QUICK4_ROLLOUT.md`.
- Local migration status here: **NOT YET VERIFIED for local Quick4**. If no working renderer is available, implement and test an opt-in native JUCE screenshot executable using this plugin's actual editor; disclose missing dependencies/permissions. No bogus placeholder.
- Windows VST3 release compilation, FL Studio compatibility, audio DSP, latency and CPU regression tests remain independently mandatory. Local PNG captures do NOT validate these.
- Do not run GitHub Actions screenshot workflows for routine UI changes; GitHub may be used to obtain source or independently validate Windows releases.


## Quick4 repository standard (staged adoption)

Use the pinned Quick4 revision in `.quick4/project.json` and the [shared Quick4 standard](https://github.com/skellyruno/quick4/blob/e805e0724ac71ddf58d048eaf4817a8f5660dc99/docs/REPOSITORY_STANDARD.md). Run `python /local/quick4/quick4.py --quick4-tool repo_contract --project . --juce /local/verified/juce --build /local/offline-build`. This project needs a native renderer adapter; do not treat preflight as a passing UI check. Reuse exact cached dependencies, inspect/fix/recapture actual scenes, and retain DSP, preset, timing and Windows/FL Studio evidence. Preserve existing project-specific instructions, approved UIs, automation IDs, states and production workflows. Never merge unverified changes.
