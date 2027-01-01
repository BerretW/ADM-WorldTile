# ADM-WorldTile

Terrain authoring and ADM terrain tile export.

Product source and guide: [appartus_world_tile/](appartus_world_tile/README.md).

The normative standard and reference SDK are maintained in [BerretW/ADM](https://github.com/BerretW/ADM). The immutable upstream commit is recorded in ADM_REVISION. The test workspace contains a disposable pinned upstream checkout overlaid with this product, not a second tracked contract.

## Work locally

Run `python tools/prepare_workspace.py` from this repository, then use the product guide and build commands inside `.workspace`. Re-run preparation after editing (it replaces the disposable workspace). Edit only the source in this product repository, never .workspace. Update ADM_REVISION through a separate reviewed PR when adopting a new contract.

Read AGENTS.md and CONTRIBUTING.md before changes.

