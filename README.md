# Yrell Spin 0.1.0 – Dual SDK

First source candidate for BMC Helix Innovation Studio. A generic read-only selection wheel with a separate demo application. The wheel does not reserve, assign or update records. No Git operations are performed by any supplied script.

## Bundles

- `com.yrell.spin.lib` – `Yrell Spin Wheel`, independent reusable view component.
- `com.yrell.spin` – demo application, depends on library. Four application-owned record definitions, 172 native import rows, eight preconfigured views and a native shell.
- SDK 26.2.01: build and ZIP only. SDK 26.3.01: build and deploy. Native SDK project trees are generated locally from the corresponding official archetype. The reusable TypeScript/Angular source is shared across SDKs; no generated trees or compiled ZIPs are copied between them.

**Status:** source candidate, offline TypeScript tests with SDK shape stubs and native seed structure validation. No actual BMC SDK installation, Angular template compiler, runtime, or Helix server is accessible in the packaging environment. A genuine SDK build is required before using this package. The build rejects a library deployment ZIP whose SDK-generated frontend manifest does not declare `com-yrell-spin-wheel`.

## Install

Save the source ZIP and `install-yrell-spin-0.1.0.sh` into `~/Downloads`. Run:

```bash
bash ~/Downloads/install-yrell-spin-0.1.0.sh
cd /mnt/storage_disk/projects/git/yrell-spin
```

Installer verifies ZIP integrity, SHA256 manifest and paths, preserves `.git`, existing releases and local files. If a supplied file conflicts with an existing regular file, the installer backs up the old file outside the repository before replacing it. Re-running with identical files is safe. It refuses symbolic links and unsafe paths. To use a different destination, supply ZIP and repo path as positional arguments. No build/deploy occurs during install.

## Prerequisites

Java 17, Maven 3.9.8 recommended, Node 22.23.2, Yarn 1.22.22, Python 3, ZIP tools. Default SDK path `~/bmc/sdk/com.bmc.arsys.rx.sdk-<version>`. Matching archetype must be installed. For 26.2.01 the default local Maven repo is `~/.m2/yrell-kanban-26.2.01` (same isolated SDK dependency repo as previous Kanban projects); for 26.3.01 `~/.m2/repository`. Override with `YSP_SDK_HOME` and `YSP_MAVEN_REPO`. SDK dependency resolution uses local archetype, not a bundled SDK. If required, install the matching SDK from its `lib` directory with `mvn clean install` and correct `-Dmaven.repo.local`. There is no bundled Yarn lockfile; dependency resolution is subject to the SDK and registry.

## 26.3.01 – first deploy both bundles and seeds

```bash
(
 cd /mnt/storage_disk/projects/git/yrell-spin/26.3.01 || exit 1
 unset YSP_SDK_TARGET YSP_UPGRADE
 export HELIX_URL=http://ars.sandbox:8008 HELIX_USERNAME=dice
 bash doctor.sh && bash deploy.sh --all --first-deploy --reactor
)
```

Type `YES` when prompted, then enter password (not echoed). Deploy library first, then app. Only first deployment into a sandbox where both bundle IDs are absent. If the library is deployed but the app failed, inspect Workspace and use `--app --first-deploy` only once the cause is resolved; do not blindly rerun both. Release output at `release/26.3.01/0.1.0/first-deploy/`.

To build without deploying, `bash build.sh --all` in SDK folder. To deploy those already built packages, `bash deploy.sh --all --first-deploy --built` (direct package deploy; not reactor). Upgrades omit the seed `.data` and `.options` files: `YSP_UPGRADE=1 bash build.sh --all` or `bash deploy.sh --all --upgrade --reactor` in 26.3.01 only. Upgrade procedure is unverified for this first version.

## 26.2.01 – ZIP only

```bash
(
 cd /mnt/storage_disk/projects/git/yrell-spin/26.2.01 || exit 1
 unset YSP_SDK_TARGET YSP_UPGRADE
 bash doctor.sh && YSP_UPGRADE=0 bash build.sh --all
)
```

Results in `release/26.2.01/0.1.0/first-deploy/`. Deploy manually through Workspace (library ZIP before application ZIP). Do not use packages from a different SDK.

## Test directly in Helix

After first deployment, in Innovation Studio verify both bundles exist. Open Yrell Spin via application launcher or preview `com.yrell.spin:Spin Demo 01` from View Designer. The native shell exposes all eight demo views. For first tests use an administrator account. Click **Öppna urvalshjulet**, then **SNURRA**, then **Bekräfta val**. ID and Record ID are visible in the result. Demo is read-only and allows another draw. See [TESTING.md](documentation/TESTING.md) for expected results and [CONFIGURATION.md](documentation/CONFIGURATION.md) for field mappings and native popup output binding.

## Offline checks

`bash 26.3.01/test.sh` (or `bash 26.2.01/test.sh`) uses local `tsc` or SDK local `tsc` if available. Checks both SDK seed sets, native definition references, strict TypeScript against structural stubs, core selection and stop angle logic. This is not a substitute for native build. No credentials or server needed.

## Project layout

```text
yrell-spin/
  26.2.01/       # SDK-specific tools and app definitions
  26.3.01/       # SDK-specific tools and app definitions
  shared/core/   # pure selection engine
  shared/ui/     # Angular component, Inspector and runtime
  shared/tests/  # offline tests
  shared/demo-data.json
  documentation/
  release/       # real SDK output, intended for Git
  .gitignore
  .gitattributes
  README.md
```

## Limits in 0.1.0

The Inspector uses numeric field ID text boxes rather than a metadata field picker. Native data pages use the same SDK service for IS records and native AR forms; DS forms and joins are not integration-tested. For a regular DS form set `recordIdField=1` if that is the AR Request ID; IS records generally use 379. The demo uses IS records. Native modal output binding is documented but not prewired into a separate calling view; the demo uses an internal popup, with an inline view also available. Set `presentation=inline` inside an Innovation Studio native modal, bind the outputs and close using a native action. Component publishes lower-camel-case output names on confirmation. `selectionStatus=Selected` is the final signal; application must still validate/reserve in its own server-side process. Static selections have synthetic record IDs. No persisted history, no application writes, no external resources. See configuration documentation for caps, weights, duplicate policy and accessibility limits.
